"""Build in a fresh output folder using the pinned RC32.7 ZIP V19.1 APK and V9 resources."""
from pathlib import Path
import hashlib, json, subprocess, sys, zipfile
from kits import designs

HERE = Path(__file__).resolve().parent
SOURCE = Path(sys.argv[1]).resolve()
OUT = Path(sys.argv[2]).resolve()
APK = Path(sys.argv[3]).resolve()
STUDIO = HERE.parent/'rc34'
MOBILE = HERE.parent/'rc35'
RESOURCES = Path(sys.argv[4]).resolve()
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

if digest(APK) != '9c0b249557eeab1543ce143af4d08269b6e9a5a965472242815dba5712c76469':
    raise ValueError('Expected the project V19.1 APK')
if digest(SOURCE) != PIN:
    raise ValueError('Expected FULL8-RC32.7-Gameplay.zip')
ROOT.mkdir(parents=True)
with zipfile.ZipFile(SOURCE) as z:
    original = {}
    for item in z.infolist():
        if not item.is_dir() and (item.filename.startswith('assets/') or item.filename=='classes5.dex'):
            file = Path(z.extract(item,ROOT))
            original[file] = digest(file)

changed = set()
for patch in [HERE/'changes.patch', STUDIO/'changes.patch']:
    changed.update(ROOT / l[6:] for l in patch.read_text().splitlines() if l.startswith('--- a/assets/'))
    subprocess.run(['patch','-p1','--batch','--forward','--fuzz=0','-i',patch], cwd=ROOT, check=True)
changes=sorted(changed)
launcher=ROOT/'assets/launcher'
def insert(path,marker,body):
    text=path.read_text()
    assert text.count(marker)==1 and path in changed,marker
    path.write_text(text.replace(marker,body))

league=TOOLS/'myleague_73.py'
league.write_text(league.read_text()+'\n'+(MOBILE/'season.py').read_text())
insert(league,'    def custom_season(s):','    def custom_season(s):\n        if selected_season(s,cfg,fixtures):return None')
insert(TOOLS/'rc30_tactics.py','    if op in ("results","credit"):',"""    if op=='season_picker':
        from myleague_73 import season_picker
        with _lock:return season_picker(req)
    if op in ("results","credit"):""")
teams_js=launcher/'rc30-tactics.js'
insert(teams_js,'  async function results(req={}) {',(MOBILE/'season.js').read_text()+'  async function results(req={}) {')
insert(teams_js,'    body.append(history,chips,',"""    const leagues=el("button",{type:"button",class:"t-btn",textContent:"My League · New season"});
    leagues.onclick=()=>seasonPicker();
    body.append(leagues,history,chips,""")
squad=launcher/'rc30-squad.js'
source=squad.read_text()
for token,fragment in [('STAGE','studio.js'),('CELEBRATE','celebrate.js')]:
    marker='    /* RC34_'+token+' */'
    assert source.count(marker)==1
    snippet=(STUDIO/fragment).read_text()
    if token=="STAGE":snippet=(MOBILE/"loader.js").read_text()+snippet
    source=source.replace(marker,snippet)
squad.write_text(source)
tuning=launcher/'rc30-tune.js'
source=tuning.read_text()
begin=source.index("    const rows=[",source.index('  function strike('))
end=source.index('    body.append(text("Quy trình A/B',begin)
assert 'nonSpinRate' in source[begin:end] and tuning in changed
tuning.write_text(source[:begin]+(MOBILE/'flight.js').read_text()+source[end:])
poses=launcher/'rc34-poses.js'
sys.path.insert(0,str(TOOLS))
sys.path.insert(0,str(STUDIO))
from motion import generate
from runtime_check import verify
sys.path.insert(0,str(MOBILE))
from mesh import Rig
import national
rig=Rig(RESOURCES,launcher)
generate(APK,poses,rig)
subprocess.run(['node','--check',poses],check=True)
records = json.loads((HERE/'squads.json').read_text())
assert set(map(int, records)) == set(designs)
for slot, (tid, (code, *_)) in enumerate(designs.items(), 5151):
    assert records[str(tid)]['kit'] == slot
    records[str(tid)]['short'] = code
worlds = TOOLS/'myleague_worlds.py'
assert worlds.read_text().count('__RC33_SQUADS__') == 1
worlds.write_text(worlds.read_text().replace('__RC33_SQUADS__', repr(national.routes(records))))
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
national.prepare(APK,rig.blobs,records,textures)
extra=rig.finish(textures/'5160/home.png',records)
run('uniforms.py',ROOT/'assets',textures)
(GW/'livedata/kitbuilder-original').rename(OUT/'kitbuilder-original')
(TOOLS/'kitbuilder-report.json').rename(OUT/'kitbuilder-report.json')
verify(GW)
run('../rc31/check.py',TOOLS)
run('check.py',TOOLS)
run('tune_check.py',TOOLS)
run('ui_check.py',ROOT/'assets/launcher')
run('../rc34/ui_check.py',launcher)
run('../rc34/runtime_check.py',APK,ROOT,SOURCE)
files = {p for p in ROOT.rglob('*') if p.is_file()}
assert files == original.keys() | {poses} | extra, sorted(files ^ original.keys())
updated = {p:digest(p) for p in files}
for name in ['release-manifest.json','ui6-runtime-manifest.json']:
    rows = json.loads((GW/name).read_text())['files']
    for row in rows:
        p = GW/row['path']
        if name=='release-manifest.json' and p not in original:continue
        assert updated[p]==row['sha256'] and p.stat().st_size==row['bytes'], p
delta = {p for p in files if original.get(p)!=updated[p]}
from integrity import verify_kit_chain
delta.update(verify_kit_chain(GW))
assert delta.issuperset(changes)
(ROOT/'README-RC35.5-VI.md').write_bytes((MOBILE/'README.md').read_bytes())
files.add(ROOT/'README-RC35.5-VI.md')
sums = archive('FULL8-RC35.5',files,ROOT)
sums += archive('RC35.5-over-RC35.4-RC35.3-RC35.2-RC35.1-RC35-RC34-RC33-or-RC32.7',delta,ROOT)
from gallery import publish
run('../rc35/qa.py',launcher,textures)
for case in ('controls','preview','flight'):
    run('../test/rc35_'+case+'.py',launcher)
run('../test/rc35_gateway.py',APK,ROOT,SOURCE)
run('../test/rc35_overlay.py',OUT/'FULL8-RC35.5.zip',next(OUT.glob('RC35.5-over-*.zip')),SOURCE)
publish(textures,records)
sums += archive('RC35.5-Kit-Templates',textures.rglob('*'),textures)
(OUT/'SHA256SUMS').write_text(sums)
