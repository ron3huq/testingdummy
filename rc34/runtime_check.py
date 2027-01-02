"""Exercise the packaged gateway in a disposable V19.1 overlay with no user saves."""
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import types
import zipfile

CPK = 'dt870_mobile_and.cpk'
LEGEND = 'custom-resources/legends-v10/'+CPK
V327 = '38a69fc0c015beb2d6a0930a088e38058bad92de15b7acf0feb9fe8605389ebb'


def verify(root):
    meta = json.loads((root/'work/tools/kits_bundle.json').read_text())['files'][CPK]
    tools = root/'work/tools'
    appearance = (tools/'noodle_bundle.json').read_text()
    kit_hash = hashlib.sha256((tools/'kits_bundle.json').read_bytes()).hexdigest()
    assert kit_hash in appearance, 'stale kits_bundle.json in noodle_bundle.json'
    paths = [LEGEND,'livedata/'+CPK,'livedata/dt870_ui74_mobile_and.cpk']
    for p in paths:
        data = (root/p).read_bytes()
        assert len(data)==meta['size'] and hashlib.sha256(data).hexdigest()==meta['sha256'],p
    for m in ['release-manifest.json','ui6-runtime-manifest.json']:
        pins = {row['path']:row for row in json.loads((root/m).read_text())['files']}
        for p in paths:
            assert pins[p]['sha256']==meta['sha256'] and pins[p]['bytes']==meta['size'],(m,p)
    return meta


def start(app,root):
    # Only the Android Java surface is stubbed. Both initialization and the
    # two bridge calls are the shipping app.imy and the overlay's Python tools.
    class Panel:
        def __getattr__(self,key):
            return lambda *a,**kw:None
    java=types.ModuleType('java')
    java.jclass=lambda name:Panel()
    java.cast=lambda *a:None
    java.dynamic_proxy=lambda *a:object
    sys.modules['java']=java
    sys.path[:0]=[str(app),str(root/'work/tools')]
    import _protected_runtime
    _protected_runtime.install_root(str(root))
    import embedded_gateway as gateway
    status=json.loads(gateway.initialize(str(root),311010201))
    assert status['ready'] and status['responses']>0
    meta=verify(root)
    cached=root.parent/'Download'/CPK
    assert hashlib.sha256(cached.read_bytes()).hexdigest()==meta['sha256']
    for op,key in [('get','groups'),('all','tables')]:
        data=json.loads(gateway.manage('editor_celebrations',json.dumps({'rc30tune':op})))
        assert key in data and data[key] and 'error' not in data,op
        print('Gateway ready, tuning',op,len(data[key]),key,flush=True)


def test(apk,payload,baseline):
    with tempfile.TemporaryDirectory() as tmp:
        home=Path(tmp)
        root=home/'embedded-gateway'
        shutil.copytree(payload/'assets/gateway-release',root)
        # FULL8 is a patch. Provide the unmodified login corpus and resources from V19.1.
        with zipfile.ZipFile(apk) as z:
            prefix='assets/gateway-release/'
            for item in z.infolist():
                if item.is_dir() or not item.filename.startswith(prefix):
                    continue
                dest=root/item.filename[len(prefix):]
                assert dest.resolve().is_relative_to(root)
                if not dest.exists():
                    dest.parent.mkdir(exist_ok=True,parents=True)
                    with z.open(item) as src,dest.open('wb') as dst:
                        shutil.copyfileobj(src,dst)
        cache=home/'Download'/CPK
        cache.parent.mkdir()
        with zipfile.ZipFile(baseline) as z:
            old=z.read('assets/gateway-release/'+LEGEND)
            assert hashlib.sha256(old).hexdigest()==V327
            cache.write_bytes(old)
        for case in ('RC32.7 cache','reopen','missing cache'):
            if case=='missing cache':
                cache.unlink()
            print('Testing',case,flush=True)
            subprocess.run([sys.executable,'-IB',Path(__file__).resolve(),'--host',
                            payload/'assets/chaquopy/app.imy',root],cwd=home,timeout=240,check=True)


if __name__=='__main__':
    if sys.argv[1]=='--host':
        start(*map(Path,sys.argv[2:]))
    else:
        test(*(Path(x).resolve() for x in sys.argv[1:]))
