"""Exercise the local CMD_LOGIN handler and the actual RC35.2 kit hand-off.

Use disposable files from the project's release. No account, device request
or user save is needed. Never log a request body or a login response.
"""
from pathlib import Path
import copy
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
from zipfile import ZipFile

repo=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(repo/"rc34"),str(repo/"rc35")]
import runtime_check
from integrity import verify_kit_chain

def host(app,root):
    runtime_check.start(app,root)
    import embedded_gateway as gateway
    verify_kit_chain(root)
    template=json.loads((root/"work/templates/CMD_LOGIN_LIVEDATA.json").read_text())
    mapped=gateway._local_urls(copy.deepcopy(template))
    assert mapped
    print("CMD_LOGIN_LIVEDATA returned a local manifest",flush=True)
    login=gateway._logic.handle("CMD_LOGIN",dict(rqid=5))
    assert isinstance(login,dict) and login.get("result")=="NOERR", "Local CMD_LOGIN did not succeed"
    print("CMD_LOGIN handled successfully in disposable V19.1 gateway",flush=True)

def test(apk,payload,prior):
    with tempfile.TemporaryDirectory() as tmp:
        home=Path(tmp)
        root=home/"embedded-gateway"
        shutil.copytree(payload/"assets/gateway-release",root)
        with ZipFile(apk) as z:
            prefix="assets/gateway-release/"
            for item in z.infolist():
                if item.is_dir() or not item.filename.startswith(prefix):continue
                dest=root/item.filename[len(prefix):]
                assert dest.resolve().is_relative_to(root)
                if not dest.exists():
                    dest.parent.mkdir(parents=True,exist_ok=True)
                    with z.open(item) as src,dest.open("wb") as dst:
                        shutil.copyfileobj(src,dst)
        cache=home/"Download"/runtime_check.CPK
        cache.parent.mkdir()
        with ZipFile(prior) as z:
            old=z.read("assets/gateway-release/"+runtime_check.LEGEND)
        print("RC35.2 cache",len(old),hashlib.sha256(old).hexdigest(),flush=True)
        cache.write_bytes(old)
        for attempt in ("first launch","reopen"):
            print(attempt,flush=True)
            subprocess.run([sys.executable,"-IB",Path(__file__).resolve(),"--host",
                            payload/"assets/chaquopy/app.imy",root],cwd=home,timeout=180,check=True)

if __name__=="__main__":
    if sys.argv[1]=="--host":host(*map(Path,sys.argv[2:]))
    else:test(*(Path(x).resolve() for x in sys.argv[1:]))
