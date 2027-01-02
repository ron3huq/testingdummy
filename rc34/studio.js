    // Camera coordinates are in centimetres. Left/right refer to the athlete.
    function stage(mode,values){
      const gallery=mode==="celebrations";
      const panel=el("div",{class:"r-card",style:"padding:7px;background:#11181f;overflow:hidden"});
      const canvas=el("canvas",{width:560,height:580,style:`display:block;width:100%;max-height:${gallery?"42":"36"}vh;object-fit:contain;touch-action:pan-y`});
      canvas.setAttribute("aria-label","Player preview · drag sideways to turn");
      const c=canvas.getContext("2d"),nav=el("div",{style:"display:flex;gap:5px;flex-wrap:wrap;justify-content:center;margin-top:6px"});
      const range=el("input",{type:"range",min:0,max:1000,step:1,value:0,style:"width:100%;margin:0;accent-color:#e8c980"});
      range.setAttribute("aria-label","Scene timeline");
      const button=(label,onclick)=>{
        const b=el("button",{type:"button",class:"r-chip",textContent:label,onclick});
        nav.append(b);return b;
      };
      let duration=0,follow=gallery;
      const full=button("Full scene",()=>{
        span=span===duration?97/30:duration;
        full.textContent=span===duration?"Highlight":"Full scene";
        time=0;range.value=0;setPause(false);
      });
      full.hidden=true;
      let pose=mode==="motion"?"Run":"Stand",time=0,last=0,yaw=mode==="motion"?1.16:.18,speed=1;
      let paused=false,clip=null,span=0,code="",pan=null,dirty=true,zoom=1,baseYaw=0,ceiling=215;
      const setPause=v=>{paused=v;pause.textContent=v?"Play":"Pause";dirty=true;};
      const isRonaldo=(Number(ctx.id)%262144)===4522||String(ctx.id)==="89136418985302";
      const caption=el("div",{style:"color:#e8d6af;font-size:12px;margin:5px;text-align:center",textContent:"Loading mobile model…"});
      const extra=el("div",{style:"display:flex;gap:6px;justify-content:center;align-items:center"});
      const select=el("select",{style:"max-width:48%;min-height:34px"});
      select.setAttribute("aria-label","Reference action");
      const prev=el("button",{class:"r-chip",type:"button",textContent:"‹ Prev"});
      const variant=el("button",{class:"r-chip",type:"button"});
      let viewer=null,model=null,raw=null,version=0,variantIndex=0,closed=false,failed=false,focus=false;
      let inspect=null,wait=0,teamKey="6",side="home";
      const current=()=>gallery?code:inspect?.[0]||model?.moves[pose]?.[variantIndex]?.[0];
      function updateCaption(){
        if(failed){caption.textContent="3D unavailable · approximate joint diagram";return;}
        if(!viewer)return;
        const identity=isRonaldo?"Ronaldo · 4522":"Base face";
        if(inspect){caption.textContent=identity+" · "+inspect[2].replaceAll("_"," ");return;}
        const field={"Dribble":[51,52,53],"Run":[54,55],"Free kick":[56],"Penalty":[57],"Corner":[58]}[pose];
        const note=field?" · Card "+field.map(k=>values[k]??"–").join("/"):"";
        caption.textContent=identity+" · "+(raw?"3D":"Loading…")+(gallery?" · "+model.uniforms[teamKey].team+" · "+side:note+" · Reference only");
      }
      function queueTrack(){
        version++;raw=null;dirty=true;canvas.dataset.track="";
        canvas.setAttribute("aria-busy","true");
        const revision=version;
        if(!model||!viewer)return;
        if(!gallery){
          const items=inspect?[inspect]:model.moves[pose];
          if(inspect)variantIndex=0;
          variant.hidden=prev.hidden=!!inspect;
          variant.textContent="Clip "+(variantIndex+1)+" / "+items.length+" ›";
          span=items[variantIndex][1]/30;
          range.value=0;
        }
        let key=current();
        if(!key){key=model.moves.Stand[0][0];span=model.moves.Stand[0][1]/30;}
        updateCaption();
        clearTimeout(wait);
        wait=setTimeout(()=>motionBlock(model.index[key]).then(group=>{
          if(revision!==version||closed)return;
          raw=group?.[key];
          if(!raw)throw Error("Missing scene");
          // A cold load can take longer than the first gesture.
          if(!paused){time=0;last=performance.now();range.value=0;}
          failed=false;dirty=true;canvas.setAttribute("aria-busy","false");updateCaption();
        }).catch(()=>{if(!closed&&revision===version){canvas.setAttribute("aria-busy","false");failed=true;dirty=true;updateCaption();}}),55);
      }
      function choose(name,index){
        inspect=null;pose=name;variantIndex=index;select.value=name;time=0;setPause(false);queueTrack();
      }
      if(!gallery){
        
        for(const name of ["Stand","Walk","Run","Dribble","Free kick","Penalty","Corner","Keeper","Turn"])
          select.append(el("option",{value:name,textContent:name}));
        select.value=pose;select.onchange=()=>{choose(select.value,0);panel.dispatchEvent(new Event("browse"));};
        variant.onclick=()=>{if(model)choose(pose,(variantIndex+1)%model.moves[pose].length);};
        prev.onclick=()=>{if(model){const n=model.moves[pose].length;choose(pose,(variantIndex+n-1)%n);}};
        extra.append(select,prev,variant);
      }
      function dispose(){
        if(closed)return;
        closed=true;clearTimeout(wait);version++;raw=null;viewer?.dispose();viewer=null;
      }
      if(location.protocol==="about:"){failed=true;updateCaption();}
      else modelLibrary().then(async data=>{
        if(closed)return;
        model=data;
        if(!gallery){
          for(const name of Object.keys(data.moves)){
            if(!Array.from(select.options).some(o=>o.value===name))
              select.append(el("option",{value:name,textContent:name}));
          }
          select.value=pose;setupBrowser();
        }
        const id=String(ctx.team?.id);
        teamKey=data.uniforms[id]?id:isRonaldo?"6":"8";
        const kitTeam=el("select",{"aria-label":"Reference kit",style:"max-width:56%;height:36px"});
        for(const [id,item] of Object.entries(data.uniforms).sort((a,b)=>a[1].team.localeCompare(b[1].team)))
          kitTeam.append(el("option",{textContent:item.team+(item.home.proxy?" · Approx.":""),value:id}));
        kitTeam.value=teamKey;
        const flip=el("button",{type:"button",textContent:"Home",class:"r-chip"});
        const changeKit=async()=>{
          if(!viewer)return;
          teamKey=kitTeam.value;
          try{await viewer.dress(teamKey,side);dirty=true;updateCaption();}
          catch(e){caption.textContent="Kit unavailable.";}
        };
        kitTeam.onchange=changeKit;
        flip.onclick=()=>{side=side==="home"?"away":"home";flip.textContent=side==="home"?"Home":"Away";changeKit();};
        more.append(el("div",{style:nav.style.cssText},kitTeam,flip));
        const v=await window.RC35View(data,isRonaldo,values,teamKey,ctx.id);
        if(closed){v.dispose();return;}
        viewer=v;queueTrack();
      }).catch(()=>{failed=true;dirty=true;updateCaption();});
      const followButton=button("Follow",()=>{follow=!follow;followButton.textContent=follow?"Follow":"Fixed";dirty=true;});
      followButton.hidden=!gallery;
      function manual(){follow=false;followButton.textContent="Fixed";}
      button("Rotate",()=>{manual();yaw+=Math.PI/2;dirty=true;});
      button("Front",()=>{manual();yaw=baseYaw;dirty=true;});
      button("Back view",()=>{manual();yaw=baseYaw+Math.PI;dirty=true;});
      const pause=button("Pause",()=>{if(paused&&time>=span)time=0;setPause(!paused);});
      const slow=button("1×",()=>{speed=speed===1?.5:speed===.5?.25:1;slow.textContent=speed+"×";});
      button("Zoom",()=>{focus=false;zoom=zoom===1?1.18:zoom>1?.84:1;dirty=true;});
      const closeup=button("Face",()=>{focus=!focus;closeup.textContent=focus?"Full body":"Face";zoom=1;dirty=true;});
      const step=d=>{if(!span)return;setPause(true);time=Math.min(span,Math.max(0,time+d/30));range.value=Math.round(1000*time/span);};
      button("−1f",()=>step(-1));button("+1f",()=>step(1));
      canvas.onpointerdown=e=>{pan=[e.clientX,yaw];canvas.setPointerCapture(e.pointerId);};
      canvas.onpointermove=e=>{if(pan){manual();yaw=pan[1]+(e.clientX-pan[0])*.016;dirty=true;}};
      canvas.onpointerup=canvas.onpointercancel=()=>pan=null;
      range.oninput=()=>{time=span*Number(range.value)/1000;setPause(true);};
      const add=(p,x,y,z)=>[p[0]+x,p[1]+y,p[2]+z];
      const towards=(a,b,f)=>a.map((v,i)=>v+(b[i]-v)*f);
      const size=k=>(values[k]??7)-7;
      // Decode just one track. No full pose arrays retained across switches.
      const chain=[0,0,1,2,2,4,5,2,7,8,0,10,11,0,13,14,12,15,6,9];
      function sample(sec){
        const x=Math.min(clip.length/58-1,sec/duration*(clip.length/58-1)),i=Math.floor(x),k=x-i;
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
        full.hidden=true;duration=0;time=0;code=id||"";clip=null;ceiling=215;span=0;
        range.disabled=!row;range.value=0;
        if(row){
          const raw=atob(row[1]);
          if(!row[0]||!raw.length||raw.length%58)throw Error("Invalid preview data.");
          duration=span=row[0]/30;
          if(code==="0077"&&row[0]>97){full.hidden=false;full.textContent="Highlight";}
          clip=new Int16Array(raw.length);
          for(let i=0;i<raw.length;i++){
            const n=raw.charCodeAt(i);clip[i]=(i%58&&n>=128)?n-256:n;
          }
          // Face the first clear shoulder line. Leave the athlete's turns intact.
          const p=sample(0);
          baseYaw=Math.atan2(p[4][1]-p[7][1],p[4][0]-p[7][0]);
          yaw=baseYaw;
          follow=true;followButton.textContent="Follow";
          ceiling=200;
          for(let i=0;i<clip.length;i+=58)ceiling=Math.max(ceiling,clip[i]-40+106);
        }
        queueTrack();setPause(false);dirty=true;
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
        c.setTransform(2,0,0,2,-80,0);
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
        let rendered=false;
        if(raw&&viewer){
          try{
            const surface=viewer.draw(raw,time/(duration||span),yaw,factor,ground-145,focus);
            const foot=viewer.joints();
            if(!focus)for(const i of [20,23]){
              const v=project([foot[i][0],foot[i][1],0]);
              ellipse(v[0],v[1],17*factor,3*factor,"rgba(0,0,0,.32)");
            }
            c.drawImage(surface,0,0,360,290);
            rendered=true;canvas.dataset.model=isRonaldo?"4522":"base";canvas.dataset.track=current()||"Stand";
          }catch(e){viewer.dispose();viewer=null;failed=true;updateCaption();}
        }
        if(!rendered){
        canvas.dataset.model="diagram";canvas.dataset.track="";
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
        }
        c.font="bold 13px sans-serif";c.fillStyle="#f2deae";
        c.fillText(clip?"SCENE  "+code:pose.toUpperCase(),48,20);
        c.font="12px sans-serif";c.fillStyle="#c6d4df";
        c.fillText(span?time.toFixed(2)+" / "+span.toFixed(2)+" s   ·   "+Math.round(time*30)+"f":"Drag to rotate",48,279);
        c.textAlign="right";c.fillText(Math.round(((yaw-baseYaw)*180/Math.PI%360+360)%360)+"°",312,279);
        c.textAlign="left";
      }
      const observer=new MutationObserver(()=>{
        if(s.root.hidden||!canvas.isConnected){observer.disconnect();dispose();}
      });
      observer.observe(s.root,{childList:true,subtree:true,attributes:true,attributeFilter:["hidden"]});
      function frame(now){
        if(!canvas.isConnected||s.root.hidden){dispose();return;}
        requestAnimationFrame(frame);
        if(document.hidden||now-last<33)return;
        const dt=Math.min(.06,(now-last)*.001);last=now;
        // Keep the last complete frame while loading. Never mix the joint diagram into playback.
        if(!raw&&!failed)return;
        if(!dirty&&(paused||(!raw&&!clip&&pose==="Stand")))return;
        if(!paused&&gallery&&clip&&time+dt*speed>=span){
          time=span;setPause(true);
        }else if(!paused)time=span?(time+dt*speed)%span:time+dt*speed;
        if(span)range.value=Math.round(1000*time/span);
        const points=clip?sample(time):locomotion(time);
        if(clip&&follow&&!paused&&!focus){
          // Smoothly follow the shoulders, ignoring unstable angles when tilted.
          const dx=points[4][0]-points[7][0],dy=points[4][1]-points[7][1];
          if(Math.hypot(dx,dy)>15){
            const diff=Math.atan2(dy,dx)-yaw;
            const turn=Math.atan2(Math.sin(diff),Math.cos(diff));
            yaw+=Math.max(-2.6*dt,Math.min(2.6*dt,turn*dt*4));
          }
        }
        draw(points);canvas.dataset.frame=String(Math.round(time*30));dirty=false;
      }
      const more=el("details",{},el("summary",{textContent:"Playback options",style:"font-size:12px;padding:6px;text-align:center"}));
      const additional=el("div",{style:nav.style.cssText});
      for(const b of [...nav.children]){
        if(["Front","Back view","Face","Zoom","−1f","+1f"].includes(b.textContent))additional.append(b);
      }
      more.append(additional,caption);
      if(!gallery)more.append(extra);
      panel.append(canvas,range,nav,more);
      
      const browser=el("details",{},el("summary",{textContent:"Animation library"}));
      function setupBrowser(){
        const groups=el("select",{style:"max-width:100%;height:34px"});
        groups.setAttribute("aria-label","Reference category");
        const search=el("input",{type:"search",placeholder:"Search all clips",style:"width:100%;height:38px"});
        const hits=el("div",{class:"r-hits",style:"max-height:200px;overflow:auto"});
        const all=Object.values(model.library).flat();
        const labels={MD:"Match presentation",PK:"Penalty",TimeUp:"Final whistle",emo:"Reactions",
          setplay:"Set pieces",change:"Substitutions",ML:"My League",Enter:"Walkout"};
        groups.append(el("option",{value:"",textContent:"All · "+all.length}));
        for(const [k,list] of Object.entries(model.library))
          groups.append(el("option",{value:k,textContent:(labels[k]||k)+" · "+list.length}));
        let page=0;
        const stat=el("span"),back=el("button",{class:"r-chip",textContent:"‹"}),next=el("button",{class:"r-chip",textContent:"›"});
        function render(){
          const words=search.value.toLowerCase().trim().split(/[ _]+/);
          const list=(model.library[groups.value]||all).filter(row=>words.every(w=>row[2].toLowerCase().includes(w)));
          const start=page*30;
          hits.replaceChildren();hits.scrollTop=0;
          for(const row of list.slice(start,start+30)){
            const b=el("button",{type:"button",textContent:row[2].replaceAll("_"," "),style:"overflow-wrap:anywhere"});
            b.onclick=()=>{
              panel.dispatchEvent(new Event("browse"));inspect=row;time=0;setPause(false);queueTrack();
              browser.open=false;panel.scrollIntoView({block:"nearest"});
            };
            hits.append(b);
          }
          back.disabled=!page;next.disabled=start+30>=list.length;
          stat.textContent=list.length?(start+1)+"–"+Math.min(start+30,list.length)+" / "+list.length:"No clips";
        }
        groups.onchange=search.oninput=()=>{page=0;render();};
        back.onclick=()=>{page--;render();};next.onclick=()=>{page++;render();};
        browser.append(groups,search,hits,el("div",{style:"display:flex;justify-content:space-between"},back,stat,next),
          el("p",{class:"r-hint",textContent:"V19.1 actor tracks. Browsing a scene does not change your card."}));
        render();
      }
      requestAnimationFrame(frame);
      return {panel,browser,load,choose,update:key=>{
        const action=({51:"Dribble",52:"Dribble",53:"Dribble",54:"Run",55:"Run",56:"Free kick",57:"Penalty",58:"Corner"})[key];
        if(action)choose(action,inspect||pose!==action?0:variantIndex);
        dirty=true;updateCaption();
      }};
    }

    function fieldEditor(studio,shape,ctx,data){
      const picker=el("select",{style:"flex:1;min-width:0;height:42px;font-size:15px"});
      picker.setAttribute("aria-label","Edit field");
      const list=[],fields=el("div"),wrap=el("div");
      const step=d=>{picker.selectedIndex=(picker.selectedIndex+d+list.length)%list.length;activate();};
      const arrow=(label,d)=>el("button",{class:"r-chip",type:"button",textContent:label,style:"width:44px;height:44px",onclick:()=>step(d)});
      const header=el("div",{style:"display:flex;align-items:center;gap:6px;margin-bottom:6px"},arrow("‹",-1),picker,arrow("›",1));
      const hint=el("div",{class:"r-hint",style:"text-align:center;padding:4px"});
      const add=(key,label,node)=>{
        picker.append(el("option",{value:key,textContent:label}));
        node.style.display="none";fields.append(node);list.push({key,node});
      };
      function activate(){
        const k=picker.value;
        for(const {key,node} of list)node.style.display=key===k?"":"none";
        if(!shape&&k==="kick")studio.choose("Kick",0);
        else studio.update(shape?null:k);
        hint.textContent=shape?"Drag to rotate · Adjust with the slider":k==="kick"?"Kick · Reference only":"Reference motion · Save changes the card value";
        s.body.scrollTop=0;
      }
      picker.onchange=activate;
      studio.panel.addEventListener("browse",()=>{
        for(const {node} of list)node.style.display="none";
        picker.selectedIndex=-1;
        hint.textContent="Browsing clips · Select a field above to resume editing";
      });
      function finish(){
        if(!shape)add("kick","Kick",el("div"));
        wrap.append(header,studio.panel,fields,hint,studio.browser);
        if(ctx.originalEditor)wrap.append(el("button",{class:"r-chip",textContent:shape?"More body settings":"Copy or edit motion",onclick:()=>{home();ctx.originalEditor();}}));
        if(!data.owned)wrap.append(el("p",{class:"r-hint",textContent:"Read only · Select an owned card to save."}));
        s.body.replaceChildren(wrap);
        if(list.length){picker.selectedIndex=0;activate();}
      }
      return {add,finish};
    }
