// Run with the assembled launcher. No network, device or user state required.
const assert=require("node:assert/strict"),fs=require("node:fs"),path=require("node:path");
global.window=global;
const raw=fs.readFileSync(path.join(process.argv[2],"rc35-model.js"),"utf8");
const data=JSON.parse(raw.split("window.RC35Data=").at(-1).trim().replace(/;$/,""));
require("../rc35/runout.js");
const seq=RC35Runout,bind=data.bind.slice(0,54).concat(data.facebind),mesh=seq.geometry();
const {abs,hypot,min,max,acos,PI}=Math;
function dist(a,b){return hypot(...a.map((x,i)=>x-b[i]));}
const buf=new Float32Array(804);
let previous,peak=0,nearest=Infinity,closestDigit=Infinity;
for(let n=0;n<=4*seq.last;n++){
  const f=n/4,s=seq.pose(f,bind,data.parent);
  seq.pack(s,bind,buf);
  assert(buf.every(Number.isFinite));
  s.M.forEach((m,i)=>{
    for(const axis of m)assert(abs(hypot(...axis)-1)<1e-5,"invalid basis "+f+" "+i);
    if(i>=24&&i<54){
      const k=data.parent[i];
      assert(abs(dist(s.P[i],s.P[k])-dist(bind[i],bind[k]))<1e-5);
    }
    if(!previous)return;
    const v=previous.M[i].flat();
    const trace=m.flat().reduce((z,x,j)=>z+x*v[j],0);
    peak=max(peak,acos(min(1,max(-1,(trace-1)*.5)))*180/PI);
  });
  for(let i=24;i<39;i++)for(let j=39;j<54;j++)nearest=min(nearest,dist(s.P[i],s.P[j]));
  for(const offset of [24,39]){
    for(let i=0;i<15;i++)for(let j=i+1;j<15;j++){
      if(Math.floor(i/3)===Math.floor(j/3))continue;
      closestDigit=min(closestDigit,dist(s.P[i+offset],s.P[j+offset]));
    }
    if(f===230||f===260)assert(dist(s.P[offset+14],s.P[offset+5])<3,"thumb outside fist "+f);
  }
  if(f>=51&&f<114)for(const i of [26,41])assert(dist(s.P[i],s.P[i+12])<3,"grip "+f);
  if(f>=155&&f<197)assert(s.P[11][0]>50&&s.P[15][0]<-50,"spread "+f);
  if(n%4===0){
    const v=mesh(f,s);
    assert(v.length%27===0&&v.every(Number.isFinite));
  }
  previous=s;
}
assert(peak<18&&nearest>2.2&&closestDigit>1.6,JSON.stringify({peak,nearest,closestDigit}));
console.log("CR7 scene",4*seq.last+1,"samples, peak degrees per quarter frame",peak,"min opposite hand joint distance",nearest,"min different digit joint distance",closestDigit);
