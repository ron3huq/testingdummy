// Replay backdrop: trajectory in pitch coordinates, camera pans with the run.
// Only retained by the open player editor. Rebuild from the playhead on seek.
window.RC35Pitch=function(){
  const {PI,cos,sin,max,min,sqrt}=Math;
  const sheet=(width,height)=>{
    const c=document.createElement("canvas");c.width=width;c.height=height;
    return c.getContext('2d');
  };
  let seed=4522;
  const random=()=>((seed=Math.imul(seed,1664525)+1013904223>>>0)/4294967296);
  const fans=sheet(1920,520);
  const grad=fans.createLinearGradient(0,0,0,520);
  grad.addColorStop(0,"#0a1224");grad.addColorStop(1,"#353d50");
  fans.fillStyle=grad;fans.fillRect(0,0,1920,520);
  const clothes=["#dee5ed","#38405a","#aabbd7","#f7eff0","#2e3e51","#9b3e37","#193965","#191e2b","#767580","#d3d3c3"];
  for(let r=0;r<29;r++){
    const y=r*17+10;
    for(let x=0;x<1920;x+=13){
      if((x+r*1.4)%480<29)continue;
      const xx=x+random()*5,yy=y+random()*9;
      fans.globalAlpha=.45+.53*random();
      fans.fillStyle=random()>.55?"#e8bda4":"#876c64";
      fans.beginPath();fans.arc(xx,yy,3+random()*1.8,0,PI*2);fans.fill();
      fans.fillStyle="#282630";fans.fillRect(xx-4,yy-4,8,3);
      fans.fillStyle=clothes[Math.floor(random()*clothes.length)];
      if(fans.roundRect){fans.beginPath();fans.roundRect(xx-6,yy+4,13,17,4);fans.fill();}
      else fans.fillRect(xx-6,yy+4,13,17);
      if(random()<.32){
        fans.lineWidth=3;fans.strokeStyle=fans.fillStyle;
        for(const side of [-1,1]){
          fans.beginPath();fans.moveTo(xx,yy+10);fans.lineTo(xx+side*(7+9*random()),yy-9);fans.stroke();
        }
      }
    }
    if(r===9||r===21){
      fans.globalAlpha=.9;fans.fillStyle="#161d2e";fans.fillRect(0,y,1920,26);
      fans.fillStyle="#98a2b5";fans.fillRect(0,y,1920,2);
      for(let x=0;x<1920;x+=16)fans.fillRect(x,y,1,17);
    }
  }
  const flag=sheet(1440,68);
  flag.fillStyle="#152d4e";flag.fillRect(0,0,1440,68);
  for(let i=0;i<6;i++){
    flag.fillStyle=i%2?"#1c4874":"#132444";flag.fillRect(i*240,0,240,68);
    flag.font="bold italic 29px sans-serif";flag.fillStyle="#dfebff";flag.textAlign="center";
    flag.fillText(i%2?"NIGHT CUP":"★   07   ★",120+i*240,45);
  }
  const tex=sheet(512,256),noise=tex.createImageData(512,256);
  for(let j=0;j<noise.data.length;j+=4){
    noise.data[j]=120;noise.data[j+1]=150;noise.data[j+2]=80;noise.data[j+3]=random()*68;
  }
  tex.putImageData(noise,0,0);
  const surface=sheet(720,580);
  function render(view,f,orbit=0,zoom=1,peer=null){
    const cam=window.RC35Runout.camera(f,orbit,zoom),[yaw,s,center]=cam;
    const c=surface;
    c.setTransform(2,0,0,2,0,0);
    const ground=145+center,horizon=ground-100*s,co=cos(yaw),sn=sin(yaw);
    const start=max(0,f-186),advance=(f-21)*20.8-(start<=22?10.4*start*start/22:20.8*(start-11));
    const project=(x,y,z=0)=>{
      const d=y*co-x*sn,k=1000/max(350,1000-d);
      return [180+s*k*(x*co+y*sn),horizon+(100-z)*k*s,k*s];
    };
    function tiled(im,top,h,dx){
      const w=im.width/im.height*h;
      for(let x=dx%w-w;x<360;x+=w)c.drawImage(im,x,top,w+.25,h);
    }
    const offset=-(advance*.063+620*yaw);
    c.fillStyle="#1b2736";c.fillRect(0,0,360,290);
    const pitch=horizon+21*s;
    c.save();
    c.filter='blur(2.5px)';
    tiled(fans.canvas,pitch-236*s,231*s,offset);
    c.filter='none';
    tiled(flag.canvas,pitch-21*s,22*s,offset*1.25);
    c.restore();
    const g=c.createLinearGradient(0,pitch,0,290);
    g.addColorStop(0,"#456f35");g.addColorStop(.52,"#4f813a");g.addColorStop(1,"#284920");
    c.fillStyle=g;c.fillRect(0,pitch,360,290);
    c.save();c.beginPath();c.rect(0,pitch,360,290);c.clip();
    c.fillStyle="#d4f76410";
    for(let j=-2;j<10;j++){
      const y=j*940-advance;
      const p=[project(-2100,y),project(2100,y),project(2100,y+470),project(-2100,y+470)];
      c.beginPath();p.forEach(a=>c.lineTo(a[0],a[1]));c.fill();
    }
    tiled(tex.canvas,pitch,185,-advance*sn*s);
    const line=(a,b,col,width)=>{
      c.strokeStyle=col;c.lineWidth=width;c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);c.stroke();
    };
    for(const y of [-560,565,1100,3750])line(project(-2600,y-advance),project(2600,y-advance),"#f4f6dfb0",2.2*s);
    c.restore();
    // Goal moves behind the scorer as he curves away from the net.
    if(f>66&&f<205){
      const fade=min(1,(f-66)/16,(205-f)/16);
      c.save();c.globalAlpha=fade;
      const x=530-(f-85)*4.88-230*orbit,y=horizon+55*s,scale=.53*s,W=732*scale,H=244*scale;
      const net="#edf2ed88";
      for(let k=0;k<=60;k++)line([x+k*W/60,y],[x+k*W/60+24,y-H],net,.38);
      for(let k=0;k<=21;k++)line([x+24*k/21,y-k*H/21],[x+24*k/21+W,y-k*H/21],net,.38);
      for(const l of [x,x+W])line([l,y+6],[l,y-H],"#f2f5ed",4*s);
      line([x,y-H],[x+W,y-H],"#edf1ef",4*s);
      c.restore();
    }
    if(f>158){
      const a=project(112,3850-advance),x=a[0],y=a[1],k=a[2];
      if(k<2.8){
        line([x,y],[x,y-136*k],"#e6f2f5",1.75*k);
        c.fillStyle="#eb493d";c.beginPath();c.moveTo(x,y-136*k);
        c.lineTo(x+(30+3*sin(f*.4))*k,y-(132+3*cos(f*.46))*k);c.lineTo(x+28*k,y-109*k);c.lineTo(x,y-115*k);c.fill();
      }
    }
    function shade(x,y,w,h,a){
      c.save();c.translate(x,y);c.scale(w,h);
      const g=c.createRadialGradient(0,0,0,0,0,1);g.addColorStop(0,"rgba(5,11,15,"+a+")");g.addColorStop(1,"rgba(5,11,15,0)");
      c.fillStyle=g;c.fillRect(-1,-1,2,2);c.restore();
    }
    if(f<30){
      const u=max(0,f-21),b=project(-18+u*11,33-advance+u*92,11+u*8-u*u*.27);
      if(b[0]<400){
        const a=project(-18+u*11,33-advance+u*92);
        shade(a[0],a[1],17*s,3*s,.6);
        c.save();c.translate(b[0],b[1]);c.scale(b[2],b[2]);
        const g=c.createRadialGradient(-4,-5,1,0,0,11);g.addColorStop(0,"white");g.addColorStop(.65,"#ededee");g.addColorStop(1,"#8c96a1");
        c.fillStyle=g;c.beginPath();c.arc(0,0,11,0,PI*2);c.fill();c.clip();c.rotate(.58*u);
        c.fillStyle="#101c35";
        for(let i=0;i<6;i++){
          c.beginPath();for(let j=0;j<5;j++)c.lineTo((i?10:0)+3.9*cos(j*PI*.4),3.9*sin(j*PI*.4));c.fill();c.rotate(PI*.4);
        }
        c.restore();
      }
    }
    if(peer&&f>161){
      // Two runners approach from deeper on the field. Offset their strides,
      // deceleration and shoulder reach instead of mirroring a single pose.
      for(const kind of [2,1]){
        const sign=kind===1?-1:1;
        const t=f-(kind===1?165:179);
        if(t<=0)continue;
        const u=min(1,t/51),w=1-(1-u)**2;
        const distance=1250*(1-w)+42+max(0,t-61)*5.6;
        const size=1000/(1000+distance),k=s*size*(kind===1?.978:1.014);
        const y=100*s*(1-size);
        const offset=sign*(55+96*(1-w)+max(0,t-60)*1.9);
        const px=180+k*(offset*cos(orbit)-distance*sin(orbit));
        if(px<-95||px>455)continue;
        const body=peer.runout(f,[yaw+sign*.29,k,center-y],kind);
        shade(px,ground-y,46*k,7*k,.38);
        c.save();c.globalAlpha=min(1,t/10)*max(0,1-.7*Math.abs(orbit));
        c.filter="blur("+Math.min(3,1+distance*.002)+"px)";
        c.drawImage(body,px-180,0,360,290);c.restore();
      }
    }
    const frame=view.runout(f,cam),p=view.joints();
    shade(180,ground,80*s,8*s,.42);
    for(const j of [20,23]){
      const [x,y,z]=p[j];
      shade(180+(x*co+y*sn)*s,ground+.1*s*(y*co-x*sn),24*s,4*s,.72*min(1,11/z));
    }
    c.drawImage(frame,0,0,360,290);
    const vignette=c.createRadialGradient(180,145,76,180,145,230);
    vignette.addColorStop(0,"#06121900");vignette.addColorStop(1,"#06122573");
    c.fillStyle=vignette;c.fillRect(0,0,360,290);
    return c.canvas;
  }
  return render;
};
