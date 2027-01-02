import json,hashlib,tempfile,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'rc35'))
from integrity import verify_kit_chain
with tempfile.TemporaryDirectory() as d:
    root=Path(d)
    tools=root/'work/tools'
    tools.mkdir(parents=True)
    kits=tools/'kits_bundle.json'
    kits.write_text('{"files":{}}')
    noodle=tools/'noodle_bundle.json'
    sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
    def fixture(bad):
        noodle.write_text(json.dumps({'runtime':{kits.name:'0'*64 if bad else sha(kits)},'other':sha(kits)}))
        rows=[dict(path=p.relative_to(root).as_posix(),sha256=sha(p),bytes=p.stat().st_size) for p in (kits,noodle)]
        for name in ['release-manifest.json','ui6-runtime-manifest.json']:
            (root/name).write_text(json.dumps(dict(files=rows)))
    def reject():
        try:verify_kit_chain(root)
        except ValueError:return
        raise AssertionError('Accepted stale chain')
    fixture(True)
    reject()
    fixture(False)
    assert len(verify_kit_chain(root))==4
    noodle.write_text(noodle.read_text()+' ')
    reject()
    fixture(False)
    kits.write_text('{}')
    reject()
    print('Matched kit, misleading digest, stale manifest and stale kit tested')
