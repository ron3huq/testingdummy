    // Camera coordinates are in centimetres. Left/right refer to the athlete.
    function stage(mode,values){
      const gallery=mode==="celebrations";
      const panel=el("div",{class:"r-card",style:"padding:7px;background:#11181f;overflow:hidden"});
      const canvas=el("canvas",{width:720,height:580,style:"display:block;width:100%;max-height:36vh;object-fit:contain;touch-action:pan-y"});
      canvas.setAttribute("aria-label","Player preview · drag sideways to turn");
      const c=canvas.getContext("2d"),nav=el("div",{style:"display:flex;gap:5px;flex-wrap:wrap;justify-content:center;margin-top:6px"});
      const range=el("input",{type:"range",min:0,max:1000,step:1,value:0,style:"width:100%;margin:0;accent-color:#e8c980"});
      range.setAttribute("aria-label","Scene timeline");
      const button=(label,onclick)=>{
        const b=el("button",{type:"button",class:"r-chip",textContent:label,onclick});
        nav.append(b);return b;
      };
      let pose=mode==="motion"?"Run":"Stand",time=0,last=0,yaw=mode==="motion"?1.16:.18,speed=1;
      let paused=false,clip=null,span=0,code="",pan=null,dirty=true,zoom=1,baseYaw=0,ceiling=215;
      const setPause=v=>{paused=v;pause.textContent=v?"Play":"Pause";dirty=true;};
      if(!gallery)for(const name of ["Stand","Run","Dribble"]){
        button(name,()=>{pose=name;time=0;setPause(false);});
      }
      button("Rotate",()=>{yaw+=Math.PI/2;dirty=true;});
      button("Front",()=>{yaw=baseYaw;dirty=true;});
      const pause=button("Pause",()=>setPause(!paused));
      const slow=button("1×",()=>{speed=speed===1?.5:speed===.5?.25:1;slow.textContent=speed+"×";});
      button("Zoom",()=>{zoom=zoom===1?1.26:zoom>1?.82:1;dirty=true;});
      canvas.onpointerdown=e=>{pan=[e.clientX,yaw];canvas.setPointerCapture(e.pointerId);};
      canvas.onpointermove=e=>{if(pan){yaw=pan[1]+(e.clientX-pan[0])*.016;dirty=true;}};
      canvas.onpointerup=canvas.onpointercancel=()=>pan=null;
      range.oninput=()=>{time=span*Number(range.value)/1000;setPause(true);};
      const add=(p,x,y,z)=>[p[0]+x,p[1]+y,p[2]+z];
      const towards=(a,b,f)=>a.map((v,i)=>v+(b[i]-v)*f);
      const size=k=>(values[k]??7)-7;
      // Decode just one track. No full pose arrays retained across switches.
      const chain=[0,0,1,2,2,4,5,2,7,8,0,10,11,0,13,14,12,15,6,9];
      function sample(sec){
        const x=Math.min(clip.length/58-1,sec/span*(clip.length/58-1)),i=Math.floor(x),k=x-i;
        const a=i*58,b=Math.min(a+58,clip.length-58);
        const get=o=>(1-k)*clip[a+o]+k*clip[b+o];
        const point=[[0,0,get(0)-40]];
        for(let j=1;j<20;j++){
          const prop=[null,"shoulder_height","shoulder_height","neck_length","shoulder_width",
            "arm_length","arm_length","shoulder_width","arm_length","arm_length",null,
            "leg_length","leg_length",null,"leg_length","leg_length"][j];
          const length=prop?1+size(prop)*(prop==="shoulder_width"?.036:.017):1;
          point.push(point[chain[j]].map((v,d)=>v+length*get(3*j-2+d)/2));
        }
        const lift=point[0][2]>.1?size("leg_length")*1.45:0;
        for(const joint of point)joint[2]+=lift;
        return point;
      }
      function load(id,row){
        time=0;code=id||"";clip=null;ceiling=215;span=0;
        range.disabled=!row;range.value=0;
        if(row){
          const raw=atob(row[1]);
          if(!row[0]||!raw.length||raw.length%58)throw Error("Invalid preview data.");
          span=row[0]/30;clip=new Int16Array(raw.length);
          for(let i=0;i<raw.length;i++){
            const n=raw.charCodeAt(i);clip[i]=(i%58&&n>=128)?n-256:n;
          }
          // Face the first clear shoulder line. Leave the athlete's turns intact.
          const p=sample(0);
          baseYaw=Math.atan2(p[4][1]-p[7][1],p[4][0]-p[7][0]);
          yaw=baseYaw;
          for(let i=0;i<clip.length;i+=58)ceiling=Math.max(ceiling,clip[i]-40+115);
        }
        setPause(false);dirty=true;
      }
      // Procedural locomotion. A support foot travels along the ground, the
      // recovery foot swings up behind it. Knee position uses a two-link leg.
      function locomotion(t){
        const run=pose!=="Stand",dribble=pose==="Dribble",style=values[51]??1;
        const phase=t*(dribble?10.6+style*.46:9.4);
        const leg=43.5+size("leg_length")*.78,arm=28+size("arm_length")*.67;
        const stride=run?(dribble?21+style*3:39):0;
        const lean=run?.16+(values[dribble?52:54]??3)*.043:.025;
        const z=2*leg+9-(run?8+3*Math.cos(2*phase):1);
        const width=19+size("shoulder_width")*.86,torso=46+size("shoulder_height")*.63;
        const turn=run?Math.sin(phase)*.25:0;
        const p=[[0,0,z]];
        p[1]=add(p[0],0,17*Math.sin(lean),17*Math.cos(lean));
        p[2]=add(p[0],0,torso*Math.sin(lean),torso*Math.cos(lean));
        p[3]=add(p[2],0,3,13+size("neck_length")*.55);
        for(let side=0;side<2;side++){
          const sign=side?-1:1,j=10+side*3,l=4+side*3;
          const q=phase+side*Math.PI,swing=Math.sin(q),lift=run?Math.max(0,Math.cos(q)):0;
          const hip=p[j]=add(p[0],sign*11,0,0);
          const dy=stride*swing,dh=9+lift*lift*(dribble?29:43)-z;
          const length=Math.min(leg*2-.05,Math.hypot(dh,dy)),bend=Math.sqrt(leg*leg-length*length/4);
          const uy=dy/Math.hypot(dh,dy),uz=dh/Math.hypot(dh,dy);
          p[j+1]=add(hip,sign*1.5,uy*length/2-uz*bend,uz*length/2+uy*bend);
          p[j+2]=add(hip,0,uy*length,uz*length);
          p[16+side]=add(p[j+2],sign*2,14-6*lift,-5-7*lift);
          const a=run?-.38-swing*(dribble?.52:.88):-.11;
          const fore=a+(run?1.62:.18);
          p[l]=add(p[2],sign*width,-sign*turn*width,-3);
          p[l+1]=add(p[l],sign*(run?6:3),arm*Math.sin(a),-arm*Math.cos(a));
          p[l+2]=add(p[l+1],sign*(run?-6:0),arm*.94*Math.sin(fore),-arm*.94*Math.cos(fore));
          p[18+side]=add(p[l+2],0,10*Math.sin(fore),-10*Math.cos(fore));
        }
        if(dribble)p[20]=[10+style*Math.sin(phase),41+9*Math.cos(phase),11+.8*Math.abs(Math.sin(phase))];
        return p;
      }
      const jersey=["#812337","#e7464c","#9b1b32","#57172a"],shorts=["#101322","#364263","#202a46","#101626"];
      const skin=["#70403b","#e2aa81","#be7958","#744036"],sock=["#9faec4","#f1f6ff","#c2cada","#7c8da8"];
      const shoe=["#735423","#ffdf74","#edac37","#985c21"],hair=["#171623","#443936","#272434","#15121c"];
      function draw(p){
        c.setTransform(2,0,0,2,0,0);
        const ground=258,factor=230/ceiling*zoom;
        const co=Math.cos(yaw),sn=Math.sin(yaw);
        function project(v){
          const x=v[0]*co+v[1]*sn,d=v[1]*co-v[0]*sn;
          return [180+x*factor,ground+(.10*d-v[2])*factor,d];
        }
        const bg=c.createLinearGradient(0,0,0,290);
        bg.addColorStop(0,"#101820");bg.addColorStop(.69,"#283c49");bg.addColorStop(1,"#101821");
        c.fillStyle=bg;c.fillRect(0,0,360,290);
        function ellipse(x,y,w,h,color){
          c.fillStyle=color;c.beginPath();c.ellipse(x,y,w,h,0,0,Math.PI*2);c.fill();
        }
        for(let i=0;i<4;i++){
          c.strokeStyle="rgba(190,227,251,.14)";c.lineWidth=1;
          c.beginPath();c.ellipse(180,ground,60+i*48,6+i*5,0,0,2*Math.PI);c.stroke();
        }
        const q=p.map(project),order=[];
        for(const i of [12,15]){
          const v=project([p[i][0],p[i][1],0]);
          ellipse(v[0],v[1],21*factor,4*factor,"rgba(0,0,0,.34)");
        }
        // Tapered, shaded segments. Sort in camera space so the rear limbs
        // change sides correctly when the viewer rotates or a player spins.
        function limb(a,b,r1,r2,palette,bias=0){
          order.push([(a[2]+b[2])*.5+bias,()=>{
            const x=b[0]-a[0],y=b[1]-a[1],len=Math.max(.1,Math.hypot(x,y));
            const u=r1*factor,v=r2*factor,m=Math.max(u,v);
            c.save();c.translate(a[0],a[1]);c.rotate(Math.atan2(y,x));
            const gradient=c.createLinearGradient(0,-m,0,m);
            palette.forEach((col,i)=>gradient.addColorStop(i/3,col));c.fillStyle=gradient;
            c.beginPath();c.moveTo(0,-u);c.lineTo(len,-v);
            c.bezierCurveTo(len+v,-v,len+v,v,len,v);c.lineTo(0,u);
            c.bezierCurveTo(-u,u,-u,-u,0,-u);c.closePath();c.fill();c.restore();
          }]);
        }
        const belt=17+size("waist_size")*.57,chest=19+size("chest")*.61;
        const mid=towards(q[1],q[2],.57);
        limb(q[0],q[1],belt,belt*.88,jersey);
        limb(q[1],mid,belt*.88,chest,jersey);
        limb(mid,q[2],chest,chest*.77,jersey);
        limb(q[4],q[7],7.4,7.4,jersey,-1);
        limb(q[10],q[13],9,9,shorts,1);
        limb(q[2],q[3],6.6+size("neck_size")*.35,5+size("neck_size")*.35,skin,1);
        const chin=towards(q[2],q[3],.9),crown=towards(q[2],q[3],1.58);
        limb(chin,crown,7.7,9.2,skin,2);
        limb(towards(chin,crown,.78),crown,9.4,9.1,hair,4);
        for(let i=0;i<2;i++){
          const a=4+i*3,l=10+i*3,ar=5.3+size("arm_size")*.26,th=9+size("thigh_size")*.32;
          const sleeve=towards(q[a],q[a+1],.46),hem=towards(q[l],q[l+1],.55);
          const calf=5.8+size("calf_size")*.29;
          limb(q[a],sleeve,ar+2,ar+.95,jersey,1);
          limb(sleeve,q[a+1],ar,ar*.79,skin);
          limb(q[a+1],q[a+2],ar*.87,ar*.58,skin);
          limb(q[a+2],q[i+18],3.3,3.5,skin);
          limb(q[l],hem,th+1.7,th+.5,shorts,1);
          limb(hem,q[l+1],th,6.1,skin);
          limb(q[l+1],q[l+2],calf,3.8,sock);
          limb(towards(q[l+1],q[l+2],.09),towards(q[l+1],q[l+2],.14),calf,calf,jersey,1);
          limb(q[l+2],q[i+16],5.4,4.4,shoe,1);
        }
        if(q[20])limb(q[20],add(q[20],3,0,0),10.6,10.6,sock);
        order.sort((a,b)=>a[0]-b[0]);for(const [,paint] of order)paint();
        c.font="bold 13px sans-serif";c.fillStyle="#f2deae";
        c.fillText(clip?"SCENE  "+code:pose.toUpperCase(),13,20);
        c.font="12px sans-serif";c.fillStyle="#c6d4df";
        c.fillText(clip?time.toFixed(1)+" / "+span.toFixed(1)+" s":"Drag to rotate",13,279);
        c.textAlign="right";c.fillText(Math.round(((yaw-baseYaw)*180/Math.PI%360+360)%360)+"°",346,279);
        c.textAlign="left";
      }
      function frame(now){
        if(!canvas.isConnected||s.root.hidden)return;
        requestAnimationFrame(frame);
        if(document.hidden||now-last<33)return;
        const dt=Math.min(.06,(now-last)*.001);last=now;
        if(!dirty&&(paused||(!clip&&pose==="Stand")))return;
        if(!paused)time=clip?(time+dt*speed)%span:time+dt*speed;
        if(clip)range.value=Math.round(1000*time/span);
        draw(clip?sample(time):locomotion(time));dirty=false;
      }
      panel.append(canvas);if(gallery)panel.append(range);panel.append(nav);
      requestAnimationFrame(frame);
      return {panel,load,update:()=>{dirty=true;}};
    }
