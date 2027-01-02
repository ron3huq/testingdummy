"""Render the same actor and fabric as the card editor. No installable files."""
import os,base64,subprocess,json,sys
from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path("assets/launcher")
sys.path.insert(0,str(Path("assets/gateway-release/work/tools").resolve()))
import player_model
with sync_playwright() as w:
    b=w.chromium.launch(executable_path=os.getenv('CHROMIUM'),args=['--enable-unsafe-swiftshader'])
    p=b.new_page()
    p.on('pageerror',lambda e: print(str(e)[:100]))
    p.on('console',lambda m: print(m.text[:180]) if m.type=='error' else None)
    for path in [root/'rc35-model.js','rc35/runout.js','rc35/view.js']:p.add_script_tag(path=path)
    p.evaluate("""async values=>{
     const view=await RC35View(RC35Data,true,values),seq=RC35Runout;
     const c=document.createElement('canvas');c.width=720;c.height=580;
     const ctx=c.getContext('2d');
     window.paint=([f,orbit])=>{
        ctx.fillStyle='#273749';ctx.fillRect(0,0,c.width,c.height);
        const cam=seq.camera(f,orbit,1),im=view.runout(f,cam);
        ctx.drawImage(im,0,0);
        if(im.getContext("webgl").getError())throw Error("WebGL at "+f);
        return c.toDataURL('image/jpeg',.96).split(',')[1]
     };
    }""",player_model.baseline("4522"))
    for f in [4,14,21,25,32,43,49,53,57,63,71,79,86,90,92,94,96,98,101,106,112,118,124,131,138,143,148,153,164,180,196,203,212,225,230,246,254,264,280]:
        Path(f'f{f:03}.jpg').write_bytes(base64.b64decode(p.evaluate('args=>paint(args)',[f,0])))
    b.close()
