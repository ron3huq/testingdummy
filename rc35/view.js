// The display rig uses 67 V19.1 joints. Transforms are stored column-major.
// Decoding only the selected clip keeps CPU and GPU work independent of library size.
window.RC35View=async function(data,ronaldo,values,initialTeam="6",playerId=ronaldo?"4522":""){
  const canvas=document.createElement("canvas");
  canvas.width=720;canvas.height=580;
  const gl=canvas.getContext("webgl",{alpha:true,antialias:true,preserveDrawingBuffer:false});
  if(!gl)throw Error("WebGL unavailable");
// A separate depth-tested surface, pinned between each index finger and thumb. Evaluate from the
// absolute playhead so seek, pause and replay produce identical folds.
function raiseShirt(gl,program,upload,buffers,textures,restore){
  const cloth=document.createElement("canvas");cloth.width=cloth.height=512;
  const ink=cloth.getContext("2d");
  ink.fillStyle="#0b667b";
  ink.beginPath();
  const outline=[[0,0],[.33,0],[.43,.05],[.57,.05],[.67,0],[1,0],[1,.28],[.82,.28],[.82,1],[.18,1],[.18,.28],[0,.28]];
  for(const [x,y] of outline)ink.lineTo(x*512,y*512);
  ink.closePath();ink.fill();
  ink.fillStyle="#f2fcff";ink.textAlign="center";
  ink.font="bold 48px sans-serif";ink.fillText("RONALDO",256,123,290);
  ink.font="bold 324px sans-serif";ink.fillText("7",256,405);
  const image=gl.createTexture();textures.push(image);upload(cloth,7,"jersey",image);
  const mode=gl.getUniformLocation(program,"shirtMode");
  const vbo=gl.createBuffer();buffers.push(vbo);
  const nx=24,ny=16,verts=new Float32Array((nx+1)*ny*2*5);
  const pos=gl.getAttribLocation(program,"pos"),uv=gl.getAttribLocation(program,"uv");
  return (joints,t)=>{
    const grip=i=>joints[i].map((x,k)=>.6*x+.4*joints[i+13][k]);
    let [a,b]=[grip(25),grip(40)];
    if(a[0]>b[0])[a,b]=[b,a];
    let cursor=0;
    for(let j=0;j<ny;j++)for(let i=0;i<=nx;i++)for(let k=0;k<2;k++){
      const u=i/nx,v=(j+k)/ny,mid=4*u*(1-u);
      const shift=Math.sin(6.28*t-1.9*v);
      const fold=2.4*Math.sin(23*u+shift+v)*(.3+v);
      const lerp=d=>a[d]+u*(b[d]-a[d]);
      verts[cursor++]=lerp(0)+v*(shift*3+(u-.5)*(64-(b[0]-a[0])));
      verts[cursor++]=lerp(1)+v*(fold+shift*3)+mid*(2+7*Math.sin(Math.PI*v));
      verts[cursor++]=lerp(2)-v*64-mid*(4+v*shift)+v*fold*.38;
      verts[cursor++]=u;verts[cursor++]=v;
    }
    gl.uniform1f(mode,1);
    for(const name of ["bones","normal","slot","weights"])gl.disableVertexAttribArray(gl.getAttribLocation(program,name));
    try{
      gl.bindBuffer(gl.ARRAY_BUFFER,vbo);
      gl.bufferData(gl.ARRAY_BUFFER,verts,gl.DYNAMIC_DRAW);
      gl.vertexAttribPointer(pos,3,gl.FLOAT,false,20,0);
      gl.vertexAttribPointer(uv,2,gl.FLOAT,false,20,12);
      for(let j=0;j<ny;j++)gl.drawArrays(gl.TRIANGLE_STRIP,j*(nx+1)*2,(nx+1)*2);
    }finally{gl.uniform1f(mode,0);restore();}
  };
}
  const program=gl.createProgram();
  function shader(type,source){
    const s=gl.createShader(type);
    gl.shaderSource(s,source);gl.compileShader(s);
    if(!gl.getShaderParameter(s,gl.COMPILE_STATUS))throw Error(gl.getShaderInfoLog(s));
    gl.attachShader(program,s);gl.deleteShader(s);
  }
  shader(gl.VERTEX_SHADER,`
    attribute vec3 pos,normal;
    attribute vec2 uv;
    attribute vec4 bones,weights;
    attribute float slot;
    uniform vec4 rig[201];
    uniform vec4 camera;
    uniform float shirtMode;
    varying vec2 tex,printUV;
    varying float surface;
    varying vec3 lightNormal;
    mat4 joint(float bone){
      int j=int(bone)*3;
      vec4 a=rig[j],b=rig[j+1],c=rig[j+2];
      return mat4(a.x,b.x,c.x,0.,a.y,b.y,c.y,0.,a.z,b.z,c.z,0.,a.w,b.w,c.w,1.);
    }
    void main(){
      mat4 skin=joint(bones.x)*weights.x+joint(bones.y)*weights.y
               +joint(bones.z)*weights.z+joint(bones.w)*weights.w;
      vec3 p=(skin*vec4(pos*.01,1.)).xyz;
      vec2 depth=vec2(-camera.y,camera.x);
      if(shirtMode>.5)p=pos;
      float d=dot(p.xy,depth);
      vec3 n=mat3(skin)*normal;
      lightNormal=vec3(dot(n.xy,camera.xy),dot(n.xy,depth),n.z);
      tex=uv;surface=shirtMode>.5?99.:slot;
      // Project once in the bind pose. The mobile atlas stretches over the
      // shoulders. Skinning the print with the same triangles preserves height.
      printUV=vec2(.5-pos.x/4800.,(152.-pos.z*.01)/48.);
      gl_Position=vec4(dot(p.xy,camera.xy)*camera.z/180.,
        ((p.z-.10*d)*camera.z-camera.w)/145.,-d/340.,1.);
    }`);
  shader(gl.FRAGMENT_SHADER,`
    precision mediump float;
    varying vec2 tex,printUV;
    varying float surface;
    varying vec3 lightNormal;
    uniform sampler2D kit,boot,face,hair,lashes,rightBoot,backPrint,jersey;
    uniform vec3 collar;

    void main(){
      vec3 n=normalize(lightNormal);
      vec3 base;
      if(surface>98.){
        vec4 cotton=texture2D(jersey,tex);
        if(cotton.a<.38)discard;
        gl_FragColor=vec4(cotton.rgb*(.93+.07*cos(tex.x*23.+tex.y)),1.);
        return;
      }
      if(surface>10.5)discard;
      else if(surface>9.5)base=collar*.78;
      else if(surface<.5){
        base=texture2D(kit,tex).rgb;
        if(tex.y<.45){
          vec4 ink=texture2D(backPrint,printUV);
          base=mix(base,ink.rgb,ink.a);
        }
      }
      else if(surface<1.5)base=vec3(.69,.46,.34);
      else if(surface<4.5)base=texture2D(kit,tex).rgb;
      else if(surface<5.5)base=texture2D(boot,tex).rgb;
      else if(surface<6.5)base=texture2D(face,tex).rgb;
      else if(surface<7.5){
        vec4 strand=texture2D(hair,tex);
        if(strand.a<.38)discard;
        base=strand.rgb;
      }else if(surface<8.5){
        vec4 strand=texture2D(lashes,tex);
        if(strand.a<.33)discard;
        base=strand.rgb*.45;
      }else base=texture2D(rightBoot,tex).rgb;
      vec3 key=normalize(vec3(-.45,.72,.68));
      float sun=max(0.,dot(n,key));
      float rim=pow(max(0.,dot(n,normalize(vec3(.75,-.50,.65)))),3.);
      float spec=pow(max(0.,dot(n,normalize(key+vec3(0.,1.,.1)))),25.);
      vec3 color=base*(.58+.52*sun+.11*n.z)+vec3(.23,.26,.32)*rim+spec*.054;
      gl_FragColor=vec4(color,1.);
    }`);
  gl.linkProgram(program);
  if(!gl.getProgramParameter(program,gl.LINK_STATUS))throw Error(gl.getProgramInfoLog(program));
  gl.useProgram(program);
  const uniform=name=>gl.getUniformLocation(program,name);
  const camera=uniform("camera"),rig=uniform("rig[0]");
  gl.enable(gl.DEPTH_TEST);
  function bytes(encoded){
    const raw=atob(encoded),out=new Uint8Array(raw.length);
    for(let i=0;i<raw.length;i++)out[i]=raw.charCodeAt(i);
    return out;
  }
  const parts=data.parts.filter(p=>p.name!==(ronaldo?"base":"face"));
  const buffers=[],textures=[];
  function buffer(target,raw){
    const b=gl.createBuffer();buffers.push(b);gl.bindBuffer(target,b);
    gl.bufferData(target,raw,gl.STATIC_DRAW);return b;
  }
  function join(name){
    const chunks=parts.map(p=>bytes(p[name]));
    const all=new Uint8Array(chunks.reduce((n,s)=>n+s.length,0));
    let offset=0,count=0;
    for(const [i,s] of chunks.entries()){
      if(name==="tri"){
        const tris=new Uint16Array(s.buffer);
        for(let j=0;j<tris.length;j++)tris[j]+=count;
        count+=parts[i].n;
      }
      all.set(s,offset);offset+=s.length;
    }
    return all;
  }
  const bindings=[];
  for(const [name,size,type,unit] of [
    ["pos",3,gl.SHORT,false],["normal",3,gl.BYTE,true],["uv",2,gl.UNSIGNED_SHORT,true],
    ["bones",4,gl.UNSIGNED_BYTE,false],["weights",4,gl.UNSIGNED_BYTE,true],["slot",1,gl.UNSIGNED_BYTE,false]]){
    const buf=buffer(gl.ARRAY_BUFFER,join(name));
    const loc=gl.getAttribLocation(program,name);
    bindings.push(()=>{gl.bindBuffer(gl.ARRAY_BUFFER,buf);gl.enableVertexAttribArray(loc);gl.vertexAttribPointer(loc,size,type,unit,0,0);});
    gl.enableVertexAttribArray(loc);gl.vertexAttribPointer(loc,size,type,unit,0,0);
  }
  const triangles=join("tri");
  buffer(gl.ELEMENT_ARRAY_BUFFER,triangles);
  let outfitId=0,kitTexture;
  const backTexture=gl.createTexture();textures.push(backTexture);
  function upload(source,i,name,tex){
    gl.activeTexture(gl.TEXTURE0+i);gl.bindTexture(gl.TEXTURE_2D,tex);
    gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,source);
    gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR);
    gl.generateMipmap(gl.TEXTURE_2D);
    for(const edge of [gl.TEXTURE_WRAP_S,gl.TEXTURE_WRAP_T])gl.texParameteri(gl.TEXTURE_2D,edge,gl.CLAMP_TO_EDGE);
    gl.uniform1i(uniform(name),i);
  }
  function readImage(url){
    return new Promise((resolve,reject)=>{
      const img=new Image();img.onload=()=>resolve(img);img.onerror=()=>reject(Error("Image unavailable"));img.src=url;
    });
  }
  async function dress(id,side="home",number=null){
    const revision=++outfitId,team=data.uniforms[id],strip=team[side];
    const glyphs=data.letters[id][side];
    const [img,digits,letters]=await Promise.all([
      readImage("data:image/webp;base64,"+strip.image),
      readImage("data:image/png;base64,"+glyphs.FontBack[0]),
      readImage("data:image/png;base64,"+glyphs.FontName[0])
    ]);
    if(revision!==outfitId)return;
    const source=document.createElement("canvas");source.width=source.height=1024;
    const ink=source.getContext("2d");ink.drawImage(img,0,0);
    const back=document.createElement("canvas");back.width=back.height=512;
    const reverse=back.getContext("2d");
    const label=String(number??team.shirts[String(playerId)]??(ronaldo?7:""));
    function stamp(text,x,y,height,maxWidth,angle,color,name=false,dest=ink){
      const glyph=name?letters:digits;
      const boxes=(name?glyphs.FontName:glyphs.FontBack)[1];
      const parts=[...text].map(c=>boxes[name?c.charCodeAt(0)-65:Number(c)]);
      const gap=height*(name?.17:.075);
      const widths=parts.map(([l,t,r,b])=>height*(r-l)/(b-t)*(name?1.24:dest===reverse?1.02:.94));
      const width=widths.reduce((a,b)=>a+b,0)+gap*(parts.length-1);
      const tile=document.createElement("canvas");
      tile.width=Math.ceil(width*2);tile.height=height*2;
      const ctx=tile.getContext("2d");ctx.scale(2,2);
      let dx=0;
      parts.forEach(([l,t,r,b],i)=>{
        ctx.drawImage(glyph,l,t,r-l,b-t,dx,0,widths[i],height);dx+=widths[i]+gap;
      });
      ctx.globalCompositeOperation="source-in";ctx.fillStyle=color;
      ctx.fillRect(0,0,tile.width,tile.height);
      const w=Math.min(width,maxWidth);
      dest.save();dest.translate(x,y);dest.rotate(angle);
      dest.drawImage(tile,-w/2,-height/2,w,height);dest.restore();
    }
    if(label){
      stamp(label,512,id==="9"?727:["52","14"].includes(id)?706:665,70,79,0,strip.numbers);
      const idOnBack=number!=null?team.captain:String(playerId);
      const surname=(ronaldo?"RONALDO":team.surnames?.[idOnBack]||"").toUpperCase()
          .replace(/Æ/g,"AE").replace(/Ø/g,"O").normalize("NFD").replace(/[^A-Z]/g,"");
      // Positions are in centimetres on SK_001a01, before card proportions.
      const printY=z=>(152-z)*512/48;
      if(surname)stamp(surname,256,printY(143.75),52,268,0,strip.numbers,true,reverse);
      stamp(label,256,printY(125.4),268,248,0,strip.numbers,false,reverse);
      stamp(label,897,895,65,74,-Math.PI/2,strip.leg);
    }
    const rgb=strip.collar.slice(1).match(/../g).map(k=>parseInt(k,16)/255);
    gl.uniform3fv(uniform("collar"),rgb);
    upload(source,0,"kit",kitTexture);
    upload(back,6,"backPrint",backTexture);
  }
  await Promise.all(["kit","boot","face","hair","lashes","rightBoot"].map(async(name,i)=>{
    const tex=gl.createTexture();textures.push(tex);
    if(i===0){kitTexture=tex;await dress(initialTeam);return;}
    const img=await readImage("data:image/png;base64,"+data.textures[i===2&&!ronaldo?4:i>=4?i+1:i]);
    upload(img,i,name,tex);
  }));
  const shirt=raiseShirt(gl,program,upload,buffers,textures,()=>bindings.forEach(bind=>bind()));
  const joints=ronaldo?data.bind.slice(0,54).concat(data.facebind):data.bind;
  const parent=data.parent,mats=new Float32Array(67*16),packed=new Float32Array(67*12);
  // 67 signed quaternion samples, hip height in millimetres, 7 face offsets.
  const stride=291,expression=[54,55,62,63,64,65,66];
  let track=null,encoded;
  function quat(i,x,y,z,w){
    const r=2/(x*x+y*y+z*z+w*w),j=i*16;
    mats[j]=1-r*(y*y+z*z);mats[j+1]=r*(x*y+w*z);mats[j+2]=r*(x*z-w*y);
    mats[j+4]=r*(x*y-w*z);mats[j+5]=1-r*(x*x+z*z);mats[j+6]=r*(y*z+w*x);
    mats[j+8]=r*(x*z+w*y);mats[j+9]=r*(y*z-w*x);mats[j+10]=1-r*(x*x+y*y);
    mats[j+15]=1;
  }
  function rotate(index,v){
    const j=index*16;
    return [0,1,2].map(k=>mats[j+k]*v[0]+mats[j+4+k]*v[1]+mats[j+8+k]*v[2]);
  }
  function animate(raw,u){
    if(encoded!==raw){
      const array=bytes(raw);
      if(!array.length||array.length%stride)throw Error("Invalid animation");
      for(let j=stride;j<array.length;j++)array[j]+=array[j-stride];
      track=new Int8Array(array.buffer);encoded=raw;
    }
    const t=u*(track.length/stride-1),f=t-Math.floor(t);
    for(let i=0;i<67;i++){
      const a=Math.floor(t)*stride+i*4,b=Math.ceil(t)*stride+i*4;
      let dot=0;
      for(let k=0;k<4;k++)dot+=track[a+k]*track[b+k];
      const get=k=>(1-f)*track[a+k]+(dot<0?-f:f)*track[b+k];
      quat(i,get(0),get(1),get(2),get(3));
    }
    const a=Math.floor(t)*stride,b=Math.ceil(t)*stride;
    const h=j=>((track[j+268]&255)+256*track[j+269])*.1;
    const face=k=>((1-f)*track[a+270+k]+f*track[b+270+k])/32;
    return {hip:(1-f)*h(a)+f*h(b),face};
  }
  function proportion(key,factor){
    return 1+(Math.min(14,Math.max(0,values[key]??7))-7)*factor;
  }
  let last;
  // Preview-only shoulder and elbow rotations on the breathing idle.
  function gesturePose(kind,t){
    const ease=(a,b)=>{
      const x=Math.max(0,Math.min(1,(t-a)/(b-a)));
      return x*x*x*(10+x*(-15+6*x));
    };
    const beat=(a,b,c,d)=>ease(a,b)-ease(c,d);
    const lift=beat(.04,.32,.73,.98);
    const pulse=beat(.24,.32,.34,.45)+beat(.48,.56,.58,.69);
    function spin(i,a,b,angle){
      const c=Math.cos(angle),s=Math.sin(angle);
      for(let j=i*16;j<i*16+12;j+=4){
        const x=mats[j+a],y=mats[j+b];
        mats[j+a]=c*x-s*y;mats[j+b]=s*x+c*y;
      }
    }
    for(const root of [9,13]){
      const side=Math.sign(joints[root][0]);
      for(let i=root;i<67;i++){
        let ancestor=i;
        while(ancestor>root)ancestor=parent[ancestor];
        if(ancestor!==root)continue;
        const lower=i!==root;
        let out,forward;
        if(kind==="Raise"){
          out=lower?-.18:.32;
          forward=(lower?2.38:2.23)*lift+(lower?.42:0)*beat(.15,.38,.72,.88);
        }else if(kind==="Calm"){
          out=.34;
          forward=(lower?1.48:1.05)*lift-(lower?.56:.27)*pulse;
        }else{
          out=1.09;
          forward=(lower?.64:.26)*lift;
        }
        spin(i,2,0,-side*out*lift);
        spin(i,1,2,forward);
      }
    }
  }
  function draw(raw,u,yaw,scale,center,focus,gesture){
    if(gl.isContextLost())throw Error("WebGL context lost");
    const {hip,face}=animate(raw,Math.min(1,Math.max(0,u)));
    if(gesture)gesturePose(gesture,u);
    const leg=proportion("leg_length",.009),arm=proportion("arm_length",.009);
    const shoulder=proportion("shoulder_width",.022),rise=proportion("shoulder_height",.005);
    const neck=proportion("neck_length",.023);
    const widths={2:proportion("waist_size",.023),3:proportion("waist_size",.018),
      4:proportion("chest",.022),5:proportion("neck_size",.022),6:proportion("neck_size",.022),
      9:proportion("arm_size",.026),10:proportion("arm_size",.021),
      18:proportion("thigh_size",.025),19:proportion("calf_size",.027)};
    for(const i of [9,10])widths[i+4]=widths[i];
    for(const i of [18,19])widths[i+3]=widths[i];
    // Lengthen along each rest bone and adjust thickness across it. Use the
    // same transform for children and for the skin to keep seams connected.
    for(let i=2;i<23;i++){
      if(!widths[i])continue;
      const axis=joints[i+1].map((v,k)=>v-joints[i][k]),length=Math.hypot(...axis);
      const stretch=i<=4?rise:i<=6?neck:i<16?arm:leg;
      const unit=axis.map(v=>v/length),dir=rotate(i,unit);
      for(let col=0;col<3;col++)for(let row=0;row<3;row++){
        const j=16*i+4*col+row;
        mats[j]=mats[j]*widths[i]+(stretch-widths[i])*dir[row]*unit[col];
      }
    }
    const target=[[0,0,0],[0,0,hip+(leg-1)*Math.min(87,Math.max(0,hip))]];
    for(let i=2;i<67;i++){
      const p=parent[i],delta=joints[i].map((v,k)=>v-joints[p][k]);
      if(i===9||i===13)delta[0]+=(shoulder-1)*joints[i][0];
      const idx=expression.indexOf(i);
      if(idx>=0)for(let k=0;k<3;k++)delta[k]+=face(idx*3+k);
      target[i]=rotate(p,delta).map((v,k)=>v+target[p][k]);
    }
    for(let i=0;i<67;i++){
      const pivot=rotate(i,joints[i]);
      for(let k=0;k<3;k++){
        const row=i*12+k*4;
        for(let j=0;j<3;j++)packed[row+j]=mats[i*16+4*j+k];
        packed[row+3]=target[i][k]-pivot[k];
      }
    }
    last=target;
    if(focus){
      const eye=target[7];scale=4.35;
      center=scale*(eye[2]-5);
      for(let i=0;i<67;i++){
        packed[12*i+3]-=eye[0];packed[12*i+7]-=eye[1];
      }
    }
    gl.uniform4fv(rig,packed);
    gl.uniform4f(camera,Math.cos(yaw),Math.sin(yaw),scale,center);
    gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);
    gl.drawElements(gl.TRIANGLES,triangles.length/2,gl.UNSIGNED_SHORT,0);
    if(gesture==="Raise")shirt(target,u);
    return canvas;
  }
  function dispose(){
    outfitId++;buffers.forEach(b=>gl.deleteBuffer(b));textures.forEach(t=>gl.deleteTexture(t));
    gl.deleteProgram(program);gl.getExtension("WEBGL_lose_context")?.loseContext();
  }
  return {draw,dispose,dress,joints:()=>last};
};
