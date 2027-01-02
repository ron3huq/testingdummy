from playwright.sync_api import sync_playwright
from pathlib import Path
import os
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=os.getenv("CHROMIUM"),args=['--enable-unsafe-swiftshader'])
    p=b.new_page()
    p.on("console",lambda m: print(m.text[:160]))
    p.add_script_tag(path=str(Path(__file__).resolve().parents[1]/'rc35/view.js'))
    print(p.evaluate("""async()=>{
    const enc=a=>btoa(String.fromCharCode(...new Uint8Array(a.buffer)));
    const pixel=document.createElement('canvas');pixel.width=pixel.height=8;const image=pixel.toDataURL().split(',')[1];
    const part={n:3,tri:enc(new Uint16Array([0,1,2]))};
    for(const [k,n] of Object.entries({pos:6,normal:3,uv:4,bones:4,weights:4,slot:1}))part[k]=enc(new Uint8Array(3*n));
    const bind=Array.from({length:67},(_,i)=>[i%2,0,i]);
    const parent=bind.map((_,i)=>i-1);
    for(const i of [9,13]){parent[i]=1;for(let k=0;k<3;k++)bind[i+k]=[i===9?-19:19,0,55-k*30];}
    const v=await RC35View({parts:[part],textures:Array(7).fill(image),bind,parent,
    uniforms:{6:{home:{image,collar:'#ffffff'},shirts:{}}},letters:{6:{home:{FontBack:[image],FontName:[image]}}}},false,{});
    const raw=new Uint8Array(291);for(let i=0;i<67;i++)raw[4*i+3]=127;
    raw[268]=132;raw[269]=3;
    let samples=[];
    for(const t of [0,.25,.5,.75,1,.5,null]){
      const canvas=v.draw(enc(raw),t??0,0,.99,113,false,t===null?'':'Raise');
      const gl=canvas.getContext('webgl'),pixels=new Uint8Array(720*580*4);
      gl.readPixels(0,0,720,580,gl.RGBA,gl.UNSIGNED_BYTE,pixels);
      const error=gl.getError();if(error)throw Error('WebGL '+error+' at '+t);
      let area=0;for(let i=3;i<pixels.length;i+=4)if(pixels[i])area++;
      samples.push(area);
    }
    if(samples[2]<1000||samples[2]!==samples[5]||samples[6])throw Error(samples.join(','));
    v.dispose();return samples;
    }"""))
    b.close()
