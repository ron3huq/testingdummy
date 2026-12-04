"""RC30.63: free phone storage without touching anything the game reads.

1. Face containers removed from the build (rc30_slim.json 'drop'): their old copies in embedded-gateway/livedata are deleted at
   once (they are no longer advertised); the game's own copies under Download/ are deleted only after the game's cached
   version.bin no longer lists that container (i.e. after a login with the new list).
2. Resource library duplicates: .resource-bootstrap/library/<plan>/... is only a staging copy.  The game reads the active copies
   (assetpacks/<pad>/<appVersion>/..., Download/...); the 'ready' check only reads the install receipt.  A library file is deleted
   when its active copy exists with the same size and is a different file (not a hard link).  If the app is ever re-prepared, the
   installer copies the active file back into the library by itself (PersistentResources.existing()).
3. Live data stored twice (gateway copy served to the game + the game's downloaded copy in Download/): when both are byte-identical
   (same size and sha256), the gateway copy becomes a symlink to the game's copy.  Files the in-app tools rewrite (dt870, kits,
   photos, GLB faces) are never linked.  If the gateway ever rewrites a file, it simply becomes a normal file again.
Runs in a background thread after start-up, never during a resource install; results in work/rc30_slim.json.
"""
import json, os, threading, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]                       # .../files/embedded-gateway
FILES = ROOT.parent                          # .../files
REPORT = ROOT / 'work' / 'rc30_slim.json'
STATE = {'state': 'idle', 'freed': 0, 'gateway': 0, 'download': 0, 'library': 0, 'linked': 0, 'pending_download': 0, 'error': None}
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


NO_LINK = ('dt87', 'pc9311', 'pc9303', 'pc9300', 'pc95', 'pc9457')


def _sha(p):
    import hashlib
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.digest()


def _link_dupes():
    base = FILES / 'Download'
    if not base.is_dir():
        return
    index = {}
    for dp, dn, fn in os.walk(base):
        for f in fn:
            q = Path(dp) / f
            if not q.is_symlink():
                index.setdefault(f, []).append(q)
    for top in (ROOT / 'livedata', ROOT / 'custom-resources'):
        if not top.is_dir():
            continue
        for dp, dn, fn in os.walk(top):
            for f in fn:
                p = Path(dp) / f
                if f.startswith(NO_LINK) or p.is_symlink() or f not in index:
                    continue
                try:
                    size = p.stat().st_size
                    if size < (1 << 20):
                        continue
                    for q in index[f]:
                        if q.stat().st_size == size and _sha(q) == _sha(p):
                            tmp = p.with_name(f + '.rc30lnk')
                            if tmp.is_symlink() or tmp.exists():
                                tmp.unlink()
                            os.symlink(str(q), str(tmp))
                            os.replace(str(tmp), str(p))
                            STATE['linked'] += size
                            STATE['freed'] += size
                            break
                except OSError:
                    continue


import re
_CONT = re.compile(r'^pc\d+_mobile_and\.(pak|utoc|ucas)$')


def _stale():
    """Leftovers of older RC builds: containers no longer shipped (gateway copy not in release-manifest) and game downloads that
    are neither in the game's current list nor served by the gateway any more."""
    live = ROOT / 'livedata'
    try:
        shipped = {r['path'].split('/', 1)[1] for r in json.loads((ROOT / 'release-manifest.json').read_text())['files']
                   if r['path'].startswith('livedata/')}
    except Exception:
        return
    if len(shipped) < 50:
        return
    if live.is_dir():
        for p in live.iterdir():
            f = p.name
            if _CONT.match(f) and f not in shipped and not f.startswith(NO_LINK) and p.is_file() and not p.is_symlink():
                STATE['stale'] = STATE.get('stale', 0) + _rm(p)
    listed = _cached_names()
    base = FILES / 'Download'
    if listed is None or not base.is_dir():
        return
    for dp, dn, fn in os.walk(base):
        for f in fn:
            if _CONT.match(f) and f.split('_', 1)[0] not in listed and not (live / f).exists():
                STATE['stale'] = STATE.get('stale', 0) + _rm(Path(dp) / f)


def _usage():
    """Where the app's storage goes (top folders), so the next build can target the biggest parts."""
    out = {}
    for top in [FILES, ROOT, FILES / 'Download'] + ([FILES / 'assetpacks'] if (FILES / 'assetpacks').is_dir() else []):
        try:
            for c in top.iterdir():
                n = 0
                if c.is_symlink():
                    continue
                if c.is_file():
                    n = c.stat().st_size
                else:
                    for dp, dn, fn in os.walk(c):
                        for f in fn:
                            try:
                                st = os.lstat(os.path.join(dp, f))
                                n += st.st_size
                            except OSError:
                                pass
                out[str(c.relative_to(FILES.parent))] = round(n / 1e6, 1)
        except OSError:
            pass
    STATE['usage_mb'] = dict(sorted(out.items(), key=lambda x: -x[1])[:40])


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
        _stale()
        _usage()
        _save()
        for _ in range(24):                  # up to ~2 h: Download copies go once the new list has been fetched
            pending = _download(drop)
            STATE['pending_download'] = max(pending, 0)
            _save()
            if pending == 0:
                break
            time.sleep(300)
        _stale()
        _usage()
        STATE['state'] = 'done'
    except Exception as e:
        STATE['state'] = 'error'
        STATE['error'] = repr(e)[:300]
    _save()


def _unlink_repair():
    """RC30.68: the login check refuses symlinked live files (RC30.64-67 linked identical copies).  Turn every symlink back into a
    real file before login; a dangling link is removed so the gateway copies the file again."""
    import shutil
    for top in (ROOT / 'livedata', ROOT / 'custom-resources'):
        if not top.is_dir():
            continue
        for dp, dn, fn in os.walk(top):
            for f in fn:
                p = Path(dp) / f
                if not p.is_symlink():
                    continue
                try:
                    tgt = p.resolve()
                    if tgt.is_file():
                        tmp = p.with_name(f + '.rc30fix')
                        shutil.copyfile(str(tgt), str(tmp))
                        os.replace(str(tmp), str(p))
                    else:
                        p.unlink()
                except OSError:
                    try:
                        p.unlink()
                    except OSError:
                        pass


def install():
    global _started
    if _started:
        return
    _started = True
    try:
        _unlink_repair()
    except Exception:
        pass
    threading.Thread(target=_run, name='rc30-slim', daemon=True).start()


def status():
    return dict(STATE)
