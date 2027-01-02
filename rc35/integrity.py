"""Check kit references by filename, including updates over a stale kit export."""
import hashlib
import json
from pathlib import Path

def verify_kit_chain(gateway):
    tools=gateway/'work/tools'
    kits=tools/'kits_bundle.json'
    noodle=tools/'noodle_bundle.json'
    expected=hashlib.sha256(kits.read_bytes()).hexdigest()
    refs=[]
    def visit(value):
        if isinstance(value,list):
            for item in value:visit(item)
        if isinstance(value,dict):
            for key,item in value.items():
                if Path(key).name==kits.name:
                    refs.append(item.get('sha256') if isinstance(item,dict) else item)
                elif isinstance(item,str) and Path(item).name==kits.name and 'sha256' in value:
                    refs.append(value['sha256'])
                else:visit(item)
    visit(json.loads(noodle.read_bytes()))
    if not refs or any(ref!=expected for ref in refs):
        raise ValueError('Incorrect or missing kits_bundle.json digest in noodle_bundle.json')
    required={kits,noodle}
    for filename in ['release-manifest.json','ui6-runtime-manifest.json']:
        path=gateway/filename
        rows=json.loads(path.read_bytes())['files']
        for target in (kits,noodle):
            matches=[r for r in rows if r['path']==target.relative_to(gateway).as_posix()]
            if len(matches)!=1:raise ValueError(f'{filename}: expected one {target.name}')
            raw=target.read_bytes()
            if matches[0]['sha256']!=hashlib.sha256(raw).hexdigest() or matches[0]['bytes']!=len(raw):
                raise ValueError(f'{filename}: stale {target.name}')
        required.add(path)
    return required
