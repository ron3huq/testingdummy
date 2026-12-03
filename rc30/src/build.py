"""RC30 delta builder: RC26 (pinned zip) + files under mod/ -> RC30-DELTA.zip.

Every file in mod/ replaces (or adds) the RC26 file at the same path.  Old sha256 values of replaced files are swapped for the new
ones in every JSON registry that pins them (release-manifest.json, ui6-runtime-manifest.json, work/tools/*.json such as
noodle_bundle.json), together with the byte size in manifest rows.  New files get manifest rows.  Repeats until stable (a registry
that changes is itself pinned elsewhere).
usage: build.py VERSION
"""
import hashlib, json, os, sys, zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
BASE, MOD = HERE / 'base', HERE / 'mod'
OUT = Path(os.environ.get('RC30_OUT', HERE / 'out'))
OVERLAY = os.environ.get('RC30_OVERLAY')   # RC30.56: build 2 (trajectory) = mod/ + this folder on top
GW = 'assets/gateway-release/'
MANIFESTS = [GW + 'release-manifest.json', GW + 'ui6-runtime-manifest.json']


def sha(b):
    return hashlib.sha256(b).hexdigest()


def main(version):
    files = {}
    for p in MOD.rglob('*'):
        if p.is_file() and '__pycache__' not in p.parts:
            files[p.relative_to(MOD).as_posix()] = p.read_bytes()
    if OVERLAY:
        for p in Path(OVERLAY).rglob('*'):
            if p.is_file() and '__pycache__' not in p.parts and not p.name.endswith('.tmp'):
                files[p.relative_to(OVERLAY).as_posix()] = p.read_bytes()
    regs = {}
    for f in MANIFESTS + [GW + 'work/tools/noodle_bundle.json']:
        if f not in files:
            files[f] = (BASE / f).read_bytes()
    for _ in range(6):
        changed = False
        swaps = {}
        for rel, data in files.items():
            old = BASE / rel
            if old.exists():
                ob = old.read_bytes()
                if ob != data:
                    swaps[sha(ob)] = (sha(data), len(data), rel)
        for f in list(files):
            if not f.endswith('.json'):
                continue
            text = files[f].decode('utf-8')
            new = text
            for o, (n, size, rel) in swaps.items():
                if o in new and f != rel:
                    new = new.replace(o, n)
            if f in MANIFESTS:
                d = json.loads(new)
                rows = {r['path']: r for r in d['files']}
                for rel, data in files.items():
                    if not rel.startswith(GW) or rel in MANIFESTS:
                        continue
                    p = rel[len(GW):]
                    if p in rows:
                        rows[p]['sha256'] = sha(data)
                        rows[p]['bytes'] = len(data)
                    elif True:   # new gateway files are listed in both manifests (ui6 = files extracted on the phone)
                        d['files'].append({'path': p, 'bytes': len(data), 'sha256': sha(data)})
                        rows[p] = d['files'][-1]
                new = json.dumps(d, ensure_ascii=False, indent=2) + ('\n' if text.endswith('\n') else '')
            if new != text:
                files[f] = new.encode('utf-8')
                changed = True
        if not changed:
            break
    OUT.mkdir(exist_ok=True)
    z = OUT / 'RC30-DELTA.zip'
    with zipfile.ZipFile(z, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as zo:
        for rel in sorted(files):
            if (BASE / rel).exists() and (BASE / rel).read_bytes() == files[rel]:
                continue
            zo.writestr(rel, files[rel])
    sums = '\n'.join('%s  %s' % (sha(files[r]), r) for r in sorted(files) if not ((BASE / r).exists() and (BASE / r).read_bytes() == files[r])) + '\n'
    (OUT / 'delta.sha256').write_text(sums)
    print(version, 'delta files:', len(sums.splitlines()), 'zip', z.stat().st_size)


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'RC30')
