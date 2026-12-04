"""RC30.63: free phone storage without touching anything the game reads.

1. Face containers removed from the build (rc30_slim.json 'drop'): their old copies in embedded-gateway/livedata are deleted at
   once (they are no longer advertised); the game's own copies under Download/ are deleted only after the game's cached
   version.bin no longer lists that container (i.e. after a login with the new list).
2. Resource library duplicates: .resource-bootstrap/library/<plan>/... is only a staging copy.  The game reads the active copies
   (assetpacks/<pad>/<appVersion>/..., Download/...); the 'ready' check only reads the install receipt.  A library file is deleted
   when its active copy exists with the same size and is a different file (not a hard link).  If the app is ever re-prepared, the
   installer copies the active file back into the library by itself (PersistentResources.existing()).
Runs in a background thread after start-up, never during a resource install; results in work/rc30_slim.json.
"""
import json, os, threading, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]                       # .../files/embedded-gateway
FILES = ROOT.parent                          # .../files
REPORT = ROOT / 'work' / 'rc30_slim.json'
STATE = {'state': 'idle', 'freed': 0, 'gateway': 0, 'download': 0, 'library': 0, 'pending_download': 0, 'error': None}
_started = False


def _drop():
    try:
        return set(json.loads((HERE / 'rc30_slim.json').read_text())['drop'])
    except Exception:
        return set()


def _rm(p):
    try:
        n = p.stat().st_size
        p.unlink()
        STATE['freed'] += n
        return n
    except OSError:
        return 0


def _gateway(drop):
    live = ROOT / 'livedata'
    for name in drop:
        p = live / name
        if p.is_file():
            STATE['gateway'] += _rm(p)


def _cached_names():
    """Containers in the game's cached live-data list, or None when it cannot be read (then nothing in Download is touched)."""
    vb = FILES / 'Download' / 'version.bin'
    if not vb.is_file():
        return None
    try:
        import live_manifest_upgrade as upgrade
        ver = upgrade.decode_native_version(vb.read_bytes())
        return {r.get('name') for r in ver.get('dt880', []) if isinstance(r, dict)}
    except Exception:
        return None


def _download(drop):
    base = FILES / 'Download'
    if not base.is_dir():
        return 0
    listed = _cached_names()
    if listed is None:
        return -1
    pending = 0
    for dp, dn, fn in os.walk(base):
        for f in fn:
            if f in drop:
                if f.split('_', 1)[0] in listed:
                    pending += 1          # still in the cached list: wait for the next login
                else:
                    STATE['download'] += _rm(Path(dp) / f)
    return pending


def _installing():
    rb = FILES / '.resource-bootstrap'
    return (rb / 'installed-v2.part').exists() or (rb / 'ready.part').exists()


def _library():
    rb = FILES / '.resource-bootstrap'
    lib = rb / 'library'
    if not (rb / 'ready').is_file() or not (rb / 'installed-v2').is_file() or not lib.is_dir():
        return
    for plan in lib.iterdir():
        if not plan.is_dir():
            continue
        for dp, dn, fn in os.walk(plan):
            for f in fn:
                if _installing():
                    return
                src = Path(dp) / f
                rel = src.relative_to(plan).as_posix()
                cands = []
                parts = rel.split('/', 4)
                if rel.startswith('assetpacks/') and len(parts) == 5 and parts[2].isdigit() and parts[3].isdigit():
                    padd = FILES / 'assetpacks' / parts[1]
                    if padd.is_dir():
                        for v in padd.iterdir():
                            if v.name.isdigit():
                                cands.append(v / parts[3] / parts[4])
                else:
                    cands.append(FILES / rel)
                try:
                    s = src.stat()
                except OSError:
                    continue
                for c in cands:
                    try:
                        t = c.stat()
                    except OSError:
                        continue
                    if c.is_file() and t.st_size == s.st_size and (t.st_ino, t.st_dev) != (s.st_ino, s.st_dev):
                        STATE['library'] += _rm(src)
                        break


def _save():
    try:
        tmp = REPORT.with_suffix('.tmp')
        tmp.write_text(json.dumps(dict(STATE, at=int(time.time()))))
        tmp.replace(REPORT)
    except Exception:
        pass


def _run():
    drop = _drop()
    try:
        time.sleep(40)
        STATE['state'] = 'running'
        _gateway(drop)
        _library()
        for _ in range(24):                  # up to ~2 h: Download copies go once the new list has been fetched
            pending = _download(drop)
            STATE['pending_download'] = max(pending, 0)
            _save()
            if pending == 0:
                break
            time.sleep(300)
        STATE['state'] = 'done'
    except Exception as e:
        STATE['state'] = 'error'
        STATE['error'] = repr(e)[:300]
    _save()


def install():
    global _started
    if _started:
        return
    _started = True
    threading.Thread(target=_run, name='rc30-slim', daemon=True).start()


def status():
    return dict(STATE)
