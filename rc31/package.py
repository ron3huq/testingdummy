"""Run against a fresh, checksum-verified RC30 staging directory, before drop.txt."""
from pathlib import Path
import hashlib, json, subprocess, sys, zipfile

HERE = Path(__file__).resolve().parent
ROOT = Path(sys.argv[1]).resolve()
gateway = ROOT / 'assets/gateway-release'
tools = gateway / 'work/tools'
designer = ROOT / 'assets/card-designer'

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def write(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n')

sources = {}
for line in (HERE/'changes.patch').read_text().splitlines():
    if line.startswith('--- a/assets/'):
        path = ROOT/line[6:].split('\t')[0]
        sources[path] = digest(path)
subprocess.run(['patch','-p1','--batch','--forward','--fuzz=0','-i',str(HERE/'changes.patch')],cwd=ROOT,check=True)
for path in sources:
    if path.suffix == '.js':
        subprocess.run(['node','--check',path],check=True)
    elif path.suffix == '.py':
        compile(path.read_bytes(),str(path),'exec')
bundle = tools/'noodle_bundle.json'
data = bundle.read_text()
for path, old in sources.items():
    data = data.replace(old,digest(path))
bundle.write_text(data)
sources[bundle] = None
card = designer/'MANIFEST.json'
data = json.loads(card.read_text())
js = designer/'rc30-glb.js'
data[js.name].update(sha256=digest(js),bytes=js.stat().st_size)
write(card,data)
sources[card] = None
for name in ['release-manifest.json','ui6-runtime-manifest.json']:
    path = gateway/name
    data = json.loads(path.read_text())
    rows = {r['path']:r for r in data['files']}
    for file in sources:
        if file.parent == tools:
            rows[str(file.relative_to(gateway))].update(sha256=digest(file),bytes=file.stat().st_size)
    write(path,data)
    sources[path] = None
subprocess.run([sys.executable,'-B',HERE/'check.py',tools],check=True)
subprocess.run([sys.executable,'-B',HERE/'tune_check.py',tools],check=True)
with zipfile.ZipFile(ROOT.parent/'RC32-preview-over-RC30.zip','w',zipfile.ZIP_DEFLATED) as out:
    for path in sorted(sources):
        out.write(path,path.relative_to(ROOT))
