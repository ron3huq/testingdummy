import os,base64,subprocess,json,sys
from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path("assets/launcher")
sys.path.insert(0,str(Path("assets/gateway-release/work/tools").resolve()))
import player_model
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.getenv('CHROMIUM'),args=['--enable-unsafe-swiftshader'])
 p=b.new_page()
 p.add_script_tag(path=root/'rc35-model.js')
 p.add_script_tag(path='rc35/view.js')
 idx=p.evaluate('()=>{window.RC35Load=(i,d)=>window.track=d;return RC35Data.index[RC35Data.moves.Stand[0][0]]}')
 p.add_script_tag(path=root/f'rc35-rig-{idx}.js')
 p.evaluate("""async values=>{
 const view=await RC35View(RC35Data,true,values),raw=track[RC35Data.moves.Stand[0][0]];
 const c=document.createElement('canvas');c.width=600;c.height=720;
 const ctx=c.getContext('2d');
 window.paint=([name,t,i])=>{
 const g=ctx.createRadialGradient(300,350,30,300,340,490);
 g.addColorStop(0,'#354d5c');g.addColorStop(1,'#09131f');ctx.fillStyle=g;ctx.fillRect(0,0,600,720);
 ctx.fillStyle='#ffda85';ctx.font='bold 17px sans-serif';ctx.fillText('CR7    /    0'+i+'   OF   03',30,40);
 ctx.fillStyle='#ffffff';ctx.font='bold 28px sans-serif';ctx.fillText(['','Calm','Spread','Raise'][i],30,78);
 ctx.fillStyle='#0005';ctx.beginPath();ctx.ellipse(300,626,103,14,0,0,7);ctx.fill();
 let scale=i===3?1.05:1.29;
 const surface=view.draw(raw,t,.36*Math.cos(t*Math.PI),scale,119,false,name);
 ctx.drawImage(surface,-60,98);
 ctx.fillStyle='#ffffff25';ctx.fillRect(30,677,540,3);ctx.fillStyle='#ffda85';ctx.fillRect(30,677,540*t,3);
 return c.toDataURL('image/jpeg',.95).split(',')[1]
 };
 }""",player_model.baseline("4522"))
 with subprocess.Popen(['ffmpeg','-loglevel','error','-f','image2pipe','-framerate','30','-i','-','-c:v','libx264','-crf','16','-pix_fmt','yuv420p','-movflags','+faststart','CR7-Celebrations.mp4'],stdin=subprocess.PIPE) as proc:
  for i,name in enumerate(['Calm','Spread','Raise'],1):
   for f in range(120):
    data=p.evaluate('args=>paint(args)',[name,f/119,i])
    proc.stdin.write(base64.b64decode(data))
  proc.stdin.close()
 assert proc.returncode==0
 b.close()
