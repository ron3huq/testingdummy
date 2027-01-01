"""Build in a fresh output folder using only the pinned full RC32.7 zip."""
from pathlib import Path
import hashlib, json, subprocess, sys, zipfile
from kits import designs

HERE = Path(__file__).resolve().parent
SOURCE = Path(sys.argv[1]).resolve()
OUT = Path(sys.argv[2]).resolve()
ROOT = OUT / 'payload'
GW = ROOT / 'assets/gateway-release'
TOOLS = GW / 'work/tools'
PIN = '2ef8255d649985062827728d8e85980a282e2e841dd0a1b2bef77ba2028847d7'

def digest(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()

def run(script, *args):
    subprocess.run([sys.executable, '-B', HERE / script, *args], check=True)

def archive(name, paths, base):
    dst = OUT / (name + '.zip')
    with zipfile.ZipFile(dst, 'w', zipfile.ZIP_DEFLATED, compresslevel=4) as z:
        for file in sorted(paths):
            if file.is_file():
                z.write(file, file.relative_to(base))
    with zipfile.ZipFile(dst) as z:
        assert z.testzip() is None
        print(name, len(z.namelist()), 'files', dst.stat().st_size, 'bytes')
    return digest(dst) + '  ' + dst.name + '\n'

if digest(SOURCE) != PIN:
    raise ValueError('Expected FULL8-RC32.7-Gameplay.zip')
ROOT.mkdir(parents=True)
with zipfile.ZipFile(SOURCE) as z:
    original = {}
    for item in z.infolist():
        if not item.is_dir() and (item.filename.startswith('assets/') or item.filename=='classes5.dex'):
            file = Path(z.extract(item,ROOT))
            original[file] = digest(file)

patch = HERE / 'changes.patch'
changes = [ROOT / l[6:] for l in patch.read_text().splitlines() if l.startswith('--- a/assets/')]
subprocess.run(['patch','-p1','--batch','--forward','--fuzz=0','-i',patch], cwd=ROOT, check=True)
records = json.loads((HERE/'squads.json').read_text())
assert set(map(int, records)) == set(designs)
for slot, (tid, (code, *_)) in enumerate(designs.items(), 5151):
    assert records[str(tid)]['kit'] == slot
    records[str(tid)]['short'] = code
worlds = TOOLS/'myleague_worlds.py'
assert worlds.read_text().count('__RC33_SQUADS__') == 1
worlds.write_text(worlds.read_text().replace('__RC33_SQUADS__', repr(records)))
for path in changes:
    if path.suffix == '.js':
        subprocess.run(['node','--check',path],check=True)
    else:
        compile(path.read_bytes(),str(path),'exec')
bundle = TOOLS/'noodle_bundle.json'
data = bundle.read_text()
for path in changes:
    data = data.replace(original[path],digest(path))
bundle.write_text(data)
for name in ['release-manifest.json','ui6-runtime-manifest.json']:
    path = GW/name
    data = json.loads(path.read_text())
    rows = {r['path']:r for r in data['files']}
    for file in changes+[bundle]:
        if file.parent == TOOLS:
            rows[str(file.relative_to(GW))].update(sha256=digest(file),bytes=file.stat().st_size)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2)+'\n')

textures = OUT/'textures'
run('kits.py',textures,ROOT/'assets')
run('uniforms.py',ROOT/'assets',textures)
(GW/'livedata/kitbuilder-original').rename(OUT/'kitbuilder-original')
(TOOLS/'kitbuilder-report.json').rename(OUT/'kitbuilder-report.json')
run('../rc31/check.py',TOOLS)
run('check.py',TOOLS)
run('tune_check.py',TOOLS)
run('ui_check.py',ROOT/'assets/launcher')
files = {p for p in ROOT.rglob('*') if p.is_file()}
assert files == original.keys(), sorted(files ^ original.keys())
updated = {p:digest(p) for p in files}
for name in ['release-manifest.json','ui6-runtime-manifest.json']:
    rows = json.loads((GW/name).read_text())['files']
    for row in rows:
        p = GW/row['path']
        if name=='release-manifest.json' and p not in original:continue
        assert updated[p]==row['sha256'] and p.stat().st_size==row['bytes'], p
delta = {p for p in files if original[p]!=updated[p]}
assert delta.issuperset(changes)
(ROOT/'README-RC33-VI.md').write_bytes((HERE/'README.md').read_bytes())
files.add(ROOT/'README-RC33-VI.md')
sums = archive('FULL8-RC33-Preview',files,ROOT)
sums += archive('RC33-over-RC32.7',delta,ROOT)
from gallery import publish
publish(textures,records)
sums += archive('RC33-Kit-Templates',textures.rglob('*'),textures)
(OUT/'SHA256SUMS').write_text(sums)
