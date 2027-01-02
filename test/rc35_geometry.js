const assert=require('node:assert/strict');
const noop=()=>{};
global.window=global;
let points,draws=0;
const gl=new Proxy({
  getProgramParameter:()=>true,getShaderParameter:()=>true,
  getAttribLocation:(_,n)=>n,createBuffer:()=>({}),
  bufferData:(_,arr)=>{if(arr instanceof Float32Array)points=arr.slice()},
  drawArrays:()=>draws++,getExtension:()=>null
},{get:(obj,k)=>obj[k]??noop});
global.Image=class{set src(s){this.onload()}};
global.document={createElement:()=>({getContext:k=>k==='webgl'?gl:new Proxy({},{get:()=>noop})})};
require('../rc35/view.js');
(async()=>{
 const bind=Array.from({length:67},(_,i)=>[i%2,0,i]);
 const parent=bind.map((_,i)=>i-1);
 for(const i of [9,13]){parent[i]=1;for(let k=0;k<3;k++)bind[i+k]=[i===9?-19:19,0,55-k*30];}
 for(const [i,h] of [[25,11],[40,15]])for(const j of [i,i+13]){parent[j]=h;bind[j]=[bind[h][0],0,-15];}
 const v=await RC35View({parts:[],textures:Array(7).fill(''),bind,parent,
 uniforms:{6:{home:{image:'',collar:'#ffffff'},shirts:{}}},letters:{6:{home:{FontBack:[''],FontName:['']}}}},false,{});
 const raw=new Uint8Array(291);for(let i=0;i<67;i++)raw[4*i+3]=127;
 raw[268]=132;raw[269]=3;
 const track=Buffer.from(raw).toString('base64');
 function frame(t,style='Raise'){
   draws=0;points=null;
   v.draw(track,t,t*Math.PI,.99,113,false,style);
   if(style!=='Raise'){assert.equal(draws,0);return;}
   assert.equal(draws,16);assert(points.every(Number.isFinite));
   const wrists=[25,40].map(i=>v.joints()[i].map((x,k)=>.6*x+.4*v.joints()[i+13][k])).sort((a,b)=>a[0]-b[0]);
   for(let i=0;i<2;i++)for(let k=0;k<3;k++)assert(Math.abs(points[240*i+k]-wrists[i][k])<.0001);
   return points;
 }
 const middle=frame(.5);
 let last=frame(0),max=0;
 for(let i=1;i<=240;i++){
   let a=frame(i/240);
   for(let j=0;j<a.length;j++)max=Math.max(max,Math.abs(a[j]-last[j]));
   last=a;
 }
 assert(max<6);assert.deepEqual(middle,frame(.5));
 for(const name of ['Calm','Spread',''])frame(.5,name);
 console.log('241 samples, pinned grips, seek and teardown OK. Max component delta',max);
})();
