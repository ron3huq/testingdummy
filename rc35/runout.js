// Dedicated, seekable actor scene. Units are cm and source frames at 30 Hz.
// Authored from the first scoring sequence of 55444 and the approach to the corner in 55443.
// 21 strike, 47 grip, 57 face covered, 96 clearance, 119/139 cuffs, 150 release,
// 154-198 arms wide, 201 arrival, 219 look up, 247-265 second shout.
window.RC35Runout=(()=>{
  const {sin,cos,sqrt,min,max,abs,hypot,PI}=Math,TAU=2*PI;
  const X=[1,0,0],Y=[0,1,0],Z=[0,0,1],I=[X,Y,Z],O=[0,0,0];
  const add=(a,b)=>[a[0]+b[0],a[1]+b[1],a[2]+b[2]];
  const sub=(a,b)=>[a[0]-b[0],a[1]-b[1],a[2]-b[2]];
  const mul=(a,k)=>[a[0]*k,a[1]*k,a[2]*k];
  const dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2];
  const cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
  const unit=a=>mul(a,1/max(.000001,hypot(...a)));
  const mix=(a,b,t)=>add(mul(a,1-t),mul(b,t)),lerp=(a,b,t)=>a+(b-a)*t;
  const sat=t=>min(1,max(0,t)),ease=t=>sat(t)**2*(3-2*sat(t));
  const step=(a,b,t)=>ease((t-a)/(b-a));
  function curve(t,A){
    let i=0;
    while(i<A.length-2&&t>A[i+1][0])i++;
    const a=A[max(0,i-1)],b=A[i],c=A[i+1],d=A[min(A.length-1,i+2)];
    const span=c[0]-b[0],u=sat((t-b[0])/span);
    return b.slice(1).map((v,k)=>{
      k++;
      const m=(c[k]-a[k])*span/(c[0]-a[0]),n=(d[k]-v)*span/(d[0]-b[0]);
      return lerp(v,c[k],ease(u))+u*(1-u)*(m*(1-u)-n*u);
    });
  }
  const turn=(m,p)=>[0,1,2].map(i=>m[0][i]*p[0]+m[1][i]*p[1]+m[2][i]*p[2]);
  const transform=(a,b)=>b.map(v=>turn(a,v));
  const rx=t=>[X,[0,cos(t),sin(t)],[0,-sin(t),cos(t)]];
  const ry=t=>[[cos(t),0,-sin(t)],Y,[sin(t),0,cos(t)]];
  const rz=t=>[[cos(t),sin(t),0],[-sin(t),cos(t),0],Z];
  const rot=(x,y,z)=>transform(rz(z),transform(ry(y),rx(x)));
  function align(a,b){
    const u=unit(a),v=unit(b),k=cross(u,v),q=1/max(.000001,1+dot(u,v));
    return I.map(e=>add(e,add(cross(k,e),mul(cross(k,cross(k,e)),q))));
  }
  // Resolve axial twist from the arm plane. A shortest-arc rotation alone has
  // no unique roll when the forearm points opposite its bind direction.
  function orient(rest,dir,bend){
    function frame(x,y){
      const a=unit(x),c=unit(cross(a,y));
      return [a,cross(c,a),c];
    }
    const from=frame(rest,Y),to=frame(dir,bend);
    return I.map(e=>turn(to,from.map(v=>dot(v,e))));
  }
  function solve(origin,target,pole,a,b){
    const v=sub(target,origin),l=max(abs(a-b)+.1,min(hypot(...v),a+b-.2));
    const axis=unit(v),up=unit(sub(pole,mul(axis,dot(axis,pole))));
    const reach=(l*l+a*a-b*b)/(2*l);
    return [add(origin,add(mul(axis,reach),mul(up,sqrt(max(0,a*a-reach*reach))))),add(origin,mul(axis,l))];
  }
  const gait=[
    [0,0,11.2,0],[.075,-23,12,-.06],[.142,-41,23,-.66],[.235,-54,45,-1.05],
    [.325,-51,62,-1.24],[.425,-31,62,-1.05],[.535,-6,49,-.83],
    [.685,24,32,-.48],[.795,39,18,-.11],[.888,31,11.8,.08],[1,0,11.2,0],[1.075,-23,12,-.06]
  ];
  // Anatomical left is +X. Wrist targets are relative to the shoulder line.
  // Each side is keyed separately: the left sleeve loosens first.
  const hands=[
    [39,18,21,-28,31,-17,-30],[45,15,21,-18,22,13,-20],
    [50,9,16,4,11,16,3],[55,10,15,14,9,16,13],
    [60,13,13,22,12,14,20],[66,12,10,33,11,10,34],
    [71,10,8,42,13,10,41],[76,8,14,46,11,15,44],
    [80,7,17,41,9,19,44],[85,6,23,39,9,23,44],
    [90,5,30,42,9,31,43],[94,4,38,39,8,38,39],
    [97,3,50,20,8,49,21],[100,3,49,-8,6,50,-3],
    [104,8,35,-36,10,36,-34],[108,11,24,-40,15,26,-39],
    [114,10,21,-33,19,22,-35],[118,10,20,-38,13,24,-36],
    [123,14,17,-43,36,12,-38],[127,19,15,-41,33,16,-39],
    [131,10,24,-42,11,28,-39],[135,18,28,-39,10,25,-41],
    [139,29,21,-36,15,23,-38],[143,46,5,-33,45,7,-32],
    [148,64,-14,-17,67,-9,-9],[152,65,-14,-14,70,-9,2],
    [157,68,-9,-16,68,-14,-14],[165,69,-10,-16,65,-13,-24],
    [173,66,-12,-23,66,-12,-21],[181,68,-9,-17,67,-10,-21],
    [190,67,-15,-21,65,-10,-25],[197,65,-13,-22,68,-11,-18],
    [202,44,-9,-39,42,-11,-43],[208,23,-2,-52,27,6,-52],
    [214,21,16,-47,28,19,-42],[218,24,15,-41,32,21,-34],
    [222,28,11,-40,39,16,-39],[229,23,4,-49,24,2,-50],
    [235,23,-3,-49,24,-6,-48],[239,24,1,-49,26,-1,-49],
    [246,63,4,-12,65,2,-14],[249,56,10,-23,57,8,-24],
    [254,30,11,-42,28,10,-43],[259,20,12,-43,19,12,-43],
    [265,19,11,-44,18,12,-44],[280,21,10,-43,20,10,-43]
  ];
  function pose(f,B,parent,friend=0){
    const time=f;
    if(friend)f-=friend===1?28:41;
    const E=(a,b)=>step(a,b,f),pulse=(a,b,c,d)=>E(a,b)-E(c,d);
    const run=1-E(186,208),strike=pulse(13,19,22,34);
    // Three speeds, beginning with the last strides of the penalty approach.
    const cycles=(f-20)/14.6-.075*min(0,f-10)/10;
    const phase=TAU*cycles,rock=sin(phase),bounce=sin(phase)**2;
    const chestLift=pulse(150,160,192,204)+pulse(222,230,233,240)+E(244,253);
    const strain=pulse(49,56,92,100),roar=pulse(131,141,143,149)+pulse(149,159,194,205)+pulse(221,229,236,241)+pulse(241,250,262,280);
    const P=Array(67),M=Array(67);
    const put=(i,m=I,p)=>{
      M[i]=m;
      const a=parent[i];
      P[i]=p||add(P[a],turn(M[a],sub(B[i],B[a])));
    };
    let [lean,twist,roll,look,nod]=curve(f,[
      [0,-.21,.08,.02,-.08,-.14],[14,-.24,.24,.06,0,-.28],
      [20,-.24,.24,.18,-.12,-.31],[26,-.12,-.4,.18,.07,-.2],
      [32,-.04,-.36,.12,.22,-.06],[39,-.29,.07,.03,.05,.02],
      [47,-.24,.04,0,-.05,0],[54,-.21,0,0,0,-.31],
      [66,.04,0,0,0,-.48],[81,.03,.05,.03,0,-.36],
      [90,-.16,0,0,0,-.54],[95,-.23,0,-.02,0,-.55],
      [101,-.15,-.06,0,-.12,-.13],[114,-.14,.04,0,-.12,.01],
      [130,-.165,-.12,.04,0,.045],[138,-.2,-.22,.055,.06,.06],[146,-.325,.18,-.105,.06,.03],
      [154,-.16,.02,.06,.06,.06],[178,-.08,.04,0,.21,.06],
      [199,-.12,0,-.06,.13,.01],[208,-.46,.07,.04,-.1,-1.04],
      [216,-.42,-.1,.08,-.17,-.86],[221,-.26,-.13,.07,-.1,-.49],[230,.02,-.08,.02,-.17,-.18],
      [238,-.02,-.08,0,-.38,.02],[246,.05,-.14,-.03,-.46,.09],
      [256,.055,-.28,0,-.52,.025],[265,.04,-.25,.01,-.49,.015],[280,.012,-.21,0,-.41,-.08]
    ]);
    if(friend){
      const sign=friend===1?1:-1;
      lean=-.135+.125*E(188,220)+.037*sin(f*.19);
      twist=-sign*.2;roll=.05*sin(.22*f);
      look=-sign*(.35+.29*cos(.15*f));nod=.055+.135*sin(.18*f);
    }
    const hipZ=lerp(104.2+1.1*sin(.28*f),98+7*bounce,run)-3*strike-5*pulse(200,206,211,219);
    const hipY=.18*run*rock, thorax=rot(lean+.029*run* cos(phase*2)+.025*chestLift,roll+.056*run*cos(phase),twist-hipY*(1-.77*strain));
    const pelvis=rot(-.06*run,-.053*run*cos(phase),hipY-.28*pulse(20,24,26,33));
    put(0,I,O);put(1,pelvis,[2.1*cos(phase)*run,0,hipZ]);
    put(2,rot(lean*.38,roll*.4,twist*.32));put(3,rot(lean*.74,roll*.7,twist*.6));put(4,thorax);
    const skull=rot(nod+run*.021*sin(phase*2),.55*roll+.03*run*cos(phase),look+.13*run*rock);
    put(5,rot(lean*.63+nod*.37,roll*.7,look*.5));put(6,skull);put(7,skull);
    put(16,pelvis);put(17,pelvis);
    const chest=add(P[4],turn(thorax,[0,-1.8,21.5+chestLift]));
    const hand=curve(f,hands);
    for(let side=0;side<2;side++){
      const sign=1-2*side,leg=18+side*3,arm=9+side*4;
      put(leg,pelvis);
      const u=((cycles+side*.5)%1+1)%1;
      let [y,h,ankle]=curve(u,gait);
      let x=10+2.2*sin(phase+side*PI);
      if(side===1&&f>=10&&f<34){
        const k=curve(f,[[10,-3,14,0],[14,-49,38,-.89],[17,-60,51,-1.12],[19,-34,29,-.9],[21,10,17,-.38],[23,57,38,-.32],[25,74,68,-.24],[28,44,38,-.17],[31,3,12,0],[34,-27,29,-.6]]);
        const w=pulse(10,14,28,34);
        y=lerp(y,k[0],w);h=lerp(h,k[1],w);ankle=lerp(ankle,k[2],w);
        x+=9*w;
      }
      const stop=pulse(237,243,248,256);
      const dest=mix([sign*(19+3*stop),-sign*7,11.3],[sign*x,y,h],run);
      const len=i=>hypot(...sub(B[i+1],B[i]));
      const [knee,foot]=solve(P[leg],dest,[sign*.135,1,.1],len(leg),len(leg+1));
      const point=(i,a,b)=>align(sub(B[i+1],B[i]),sub(b,a));
      M[leg]=point(leg,P[leg],knee);
      put(leg+1,point(leg+1,knee,foot),knee);
      put(leg+2,rot(ankle*run,0,-sign*(.12-.08*run)),foot);
      const raise=friend?0:pulse(51,69,95,104);
      put(arm-1,thorax);
      const shoulder=add(chest,turn(thorax,[sign*(19-1.45*raise),raise*4,raise*5]));
      put(arm,thorax,shoulder);
      const swing=cos(phase+.22)*sign;
      let w=[sign*(23+5*swing),13-swing*34,-31-swing*7];
      const balance=side?[ -39,-27,-22]:[58,29,-8];
      w=mix(w,balance,pulse(7,16,21,27));
      w=mix(w,side?[-52,19,-12]:[45,-18,-21],pulse(19,26,28,36));
      const key=hand.slice(side*3,side*3+3);
      key[0]*=sign;
      // Make room for both thumbs at the narrowest part of the collar.
      const grasp=pulse(41,47,132,142);
      key[0]=sign*lerp(abs(key[0]),max(13.25,abs(key[0])),grasp);
      key[1]+=grasp*2;
      key[2]+=raise*4;
      if(side===1){
        key[1]+=6*pulse(107,112,134,139);
        key[2]+=8*pulse(117,123,137,142);
      }
      key[0]+=sign*(3.6*pulse(221,227,238,245)+3*E(249,258));
      w=mix(w,key,E(38,45));
      if(friend){
        const inner=friend===1?side===0:side===1;
        const pace=[sign*(25+5*swing),17-31*swing,-29-9*swing];
        const high=friend===1?pulse(166,181,203,225):pulse(183,196,210,230);
        const reach=inner?[sign*46,28,1+4*cos(time*.2)]:[sign*(36+12*high),15,48*high-25*(1-high)];
        const salute=inner?[sign*34,17,-35]:[sign*50,5,-18];
        w=mix(pace,mix(reach,salute,E(199,228)),E(164,184));
      }
      const target=add(chest,turn(thorax,w));
      // Guide the elbows out while the wrists pass the collar, then down when released.
      const pole=turn(thorax,[sign*(.55+1.0*pulse(42,51,86,101)-.44*pulse(141,147,198,204)), -1+1.32*pulse(40,49,92,103),-.62+.78*pulse(48,59,62,72)-.36*raise]);
      const [elbow,wrist]=solve(shoulder,target,pole,len(arm),len(arm+1));
      const upper=sub(elbow,shoulder),fore=sub(wrist,elbow);
      M[arm]=orient(sub(B[arm+1],B[arm]),upper,fore);
      put(arm+1,orient(sub(B[arm+2],B[arm+1]),fore,mul(upper,-1)),elbow);
      const take=pulse(42,48,88,100);
      const curl=friend?.14:pulse(40,48,side?132:144,side?142:152)+pulse(208,216,238,246)+E(249,256);
      const highGrip=E(48,58)-E(88,96);
      const gripDir=turn(thorax,unit([-sign*.38,.54-.36*highGrip,.38+.65*highGrip]));
      const down=turn(thorax,unit([-sign*.25,.49,-.9]));
      const forward=turn(thorax,unit([-sign*.06,.97,.13]));
      let dir=unit(mix(unit(sub(wrist,elbow)),gripDir,take*.93));
      dir=unit(mix(dir,forward,pulse(88,94,98,105)*.85));
      dir=unit(mix(dir,down,pulse(99,105,135,144)*.84+.9*E(249,257)));
      const palm=align(sub(B[27+15*side],B[arm+2]),dir);
      put(arm+2,palm,wrist);
      const first=24+side*15;
      for(let j=0;j<15;j++){
        const digit=Math.floor(j/3),joint=j%3;
        // Keep a pinch on the collar. In the last two clenches the thumb
        // instead folds over the index and middle finger, distal joint last.
        const fist=friend?0:curl*E(204,213);
        const angle=(.068+.12*run+.855*curl)*[1.36,2.91,3.71][joint];
        const bend=digit===4
          ?rot(-[.29,.36,.56][joint]*curl-[.165,.78,.95][joint]*fist,
              sign*([.395,.42,.395][joint]*curl-[0,.27,.265][joint]*fist),sign*.1*curl)
          :rot(-.07*curl,sign*(angle+digit*.033*curl),sign*(digit-1.5)*.075*curl);
        put(first+j,transform(palm,bend));
      }
    }
    const mouth=friend?.12+.095*sin(time*.23):.012+roar*.215+.077*pulse(97,102,121,131)+.03*run;
    put(54,transform(skull,rx(-mouth)));put(55,M[54]);
    const blink=pulse(43,45,46,48)+pulse(91,95,96,99)+pulse(149,151,152,154)+pulse(208,210,212,214);
    for(let i=56;i<67;i++){
      const shift=[0,0,0];
      if(i<60)shift[2]=(i%2?1:-1)*(.13*roar+.42*blink);
      if(i===62)shift[2]=.26*roar;
      if(i===63||i===65){shift[0]=(i===63?1:-1)*.25*roar;shift[2]=-.23*roar;}
      if(i===64||i===66)shift[2]=-.4*roar+.14*run*sin(.33*f);
      put(i,skull,add(P[7],turn(skull,add(sub(B[i],B[7]),shift))));
    }
    // A narrow directional light on the brow and jaw is handled in the shader.
    return {P,M,chest,thorax,pelvis,roar,phase,run};
  }
  // Continuous ring meshes. Every vertex is reconstructed from source time, including
  // the released cloth, so reverse scrubbing uses exactly the same folds as playback.
  const skin=[.577,.354,.252],ivory=[.95,.955,.987],trim=[.135,.16,.23],band=[.12,.55,.78];
  const gauss=x=>Math.exp(-x*x);
  function geometry(){
    const data=new Float32Array(9*3*22000);
    let count=0;
    const vertex=(p,n,color)=>{
      data.set(p,count);data.set(n,count+3);data.set(color,count+6);count+=9;
    };
    function rings(rows,n,fn,two=false){
      const grid=[];
      for(let i=0;i<=rows;i++){
        const ring=[];
        for(let j=0;j<n;j++)ring.push(fn(i/rows,TAU*j/n,i,j));
        grid.push(ring);
      }
      for(let i=0;i<=rows;i++){
        const r=grid[i],hi=grid[min(rows,i+1)],lo=grid[max(i-1,0)];
        for(let j=0;j<n;j++){
          const a=sub(r[(j+1)%n][0],r[(j+n-1)%n][0]),b=sub(hi[j][0],lo[j][0]);
          // Ring winding starts at the chest centreline and runs towards +X.
          const normal=unit(cross(b,a));
          r[j].push(normal);
        }
      }
      const emit=v=>vertex(v[0],two?mul(v[2],-1):v[2],v[1]);
      for(let i=0;i<rows;i++)for(let j=0;j<n;j++){
        const k=(j+1)%n,a=grid[i],b=grid[i+1];
        emit(a[j]);emit(a[k]);emit(b[j]);emit(b[j]);emit(a[k]);emit(b[k]);
      }
    }
    // Tubular limb through sampled sections. Transport the cross section between
    // rows to avoid twisting the sleeve when the forearm crosses the camera.
    function pipe(path,colors,n=16,ruffle=0){
      const basis=[];
      let prev=null;
      for(let i=0;i<path.length;i++){
        const d=unit(sub(path[min(i+1,path.length-1)][0],path[max(0,i-1)][0]));
        const ref=prev|| (abs(d[1])<.87?Y:Z);
        const a=unit(cross(ref,d)),b=cross(d,a);
        prev=b;basis.push([a,b]);
      }
      rings(path.length-1,n,(_,a,i)=>{
        const [origin,r,h=r]=path[i], [right,front]=basis[i];
        const w=ruffle*(.5*sin(6*a+i)+.27*cos(4*a-i*2));
        return [add(origin,add(mul(right,(r+w)*sin(a)),mul(front,(h+w)*cos(a)))),colors[i]||colors[0]];
      });
    }
    const ellipsoid=(c,m,rx,ry,rz,rgb,n=18)=>{
      rings(10,n,(u,a)=>{
        const t=(u-.5)*PI;
        return [add(c,turn(m,[rx*cos(t)*sin(a),ry*cos(t)*cos(a),rz*sin(t)])),rgb];
      });
    };
    function build(f,S){
      count=0;
      const {P,M,thorax,pelvis,phase,chest,run}=S;
      const E=(a,b)=>step(a,b,f);
      const rel=(m,c,v)=>add(c,turn(m,v)),local=v=>rel(thorax,chest,v);
      const waist=rel(pelvis,P[1],[0,0,-12]);
      const spine=t=>mix(waist,chest,t);
      const breath=1+.033*sin(f*.26)+.039*S.roar;
      const skinStart=E(58,74);
      // Elastic waistband overlaps the pelvis throughout the stride.
      const belt=z=>rel(pelvis,P[1],[0,0,z]);
      pipe([[-18,16.3,12.5],[-13,16.65,13.35],[-9.5,16.35,12.92],[-8.9,16.3,12.91],[-8.4,16.18,12.8],[-8,15.7,12],[-8,12,9]].map(([h,w,d])=>[belt(h),w,d]),
        [ivory,ivory,ivory,[.65,.34,.34],ivory,ivory,ivory],42);
      const chestPoint=(t,x,y)=>add(spine(t),mix(turn(pelvis,[x,y,0]),turn(thorax,[x,y,0]),sat(t*1.6)));
      if(skinStart){
        rings(54,52,(t,a)=>{
          const z=t*60-51,front=max(0,cos(a)),s=sin(a),c=cos(a);
          const [w,d]=curve(z,[[-51,15.4,10.25],[-39,14.9,10.3],[-31,14.9,9.6],[-20,16.1,10.6],
            [-12,18.8,11.6],[-6,20.5,13.2],[0,21,11.2],[4,21,10.1],[7,16.6,8.4],[9,7,6.8]]);
          const x=w*s,ax=abs(x);
          const pec=2.72*gauss((ax-8.9)/8.3)*gauss((z+7.8-ax*.09)/6.1);
          const absX=gauss((ax-4.35)/3.85);
          const absZ=[-18,-24.4,-30.2,-36.8].reduce((r,k)=>r+gauss((z-k-.28*s-.035*ax)/3.04),0);
          const groove=(.45*gauss(x/1.05)+.64*gauss((ax-8.6)/1.6))*gauss((z+23)/16);
          const oblique=.62*gauss((ax-11)/3)*gauss((z+24)/9)*sin(z*.97-ax*.7);
          const clavicle=.71*gauss((z+.6-ax*.23)/1.15);
          const bump=front*(pec+absX*absZ*1.45+oblique+clavicle-groove);
          const y=c*d*breath+1.55+bump;
          const ao=1-front*(.16*gauss((z+13.3)/1.4)*gauss((ax-9)/8)+.17*groove+.29*gauss(x/1.1)*gauss((z+34)/1.35)+.08*gauss((z+41)/2));
          const point=chestPoint((z+51)/51,x,y);
          const sternum=.12*front*gauss(x/1.6)*gauss((z+6)/8);
          const veins=.05*front*gauss((ax-.5*z-16)/.65)*gauss((z+4)/6);
          const clav=.14*front*gauss((z-ax*.18+1.8)/1.5);
          const collar=step(0,10,z);
          return [add(point,turn(thorax,[0,0,collar*(3.8*gauss(x/11)-1)])),mul(skin,(ao-sternum-clav+veins-.18*front*gauss((ax-11.8)/1.26)*gauss((z+9.7)/1.18))*(1-.17*step(1,10,z)))];
        });
      }
      // Trapezius slope and taper under the jaw.
      if(f>76)pipe([[local([0,.6,3]),16,8.4],[local([0,1.2,6.6]),14,8.5],
        [local([0,2,10]),9.4,7.5],[P[6],7.4,6.5],[P[7],6,6.4]],
        [skin,mul(skin,.96),mul(skin,.89),mul(skin,.8),mul(skin,.74)],24);
      // Give the jaw a recessed oral cavity when the lips separate. Do not
      // let the pitch or the inside of the face show through from the side.
      const opening=hypot(...sub(P[62],P[55]));
      if(opening>2.12){
        const cavity=add(mix(P[62],P[55],.5),turn(M[7],[0,-2.52,0]));
        ellipsoid(cavity,M[7],2.43,1.62,opening*.52,[.118,.042,.043],16);
        const teeth=add(P[62],turn(M[7],[0,-1.71,-.58]));
        ellipsoid(teeth,M[7],1.75,.52,.315,[.72,.665,.59],16);
      }
      // Shoulder cap, upper arm, elbow, lower arm and wrist tape.
      for(const k of [9,13]){
        const a=P[k],b=P[k+1],c=P[k+2];
        if(f>=84){
          const shoulder=mix(local([k===9?14:-14,0,.4]),a,.58);
          ellipsoid(shoulder,thorax,8.35,9.25,7.8,skin);
          // Continuously move the visible cuff over the elbow before exposing
          // the joint. The concave side of a bent sleeve can otherwise clip.
          const covered=1-E(90,94);
          if(covered>0)ellipsoid(b,I,6.43*covered,6.37*covered,6.45*covered,ivory,16);
          pipe([[mix(a,b,-.22),3.8],[mix(a,b,-.13),6.5,7],[a,7.65,8.1],[mix(a,b,.16),7,7.2],[mix(a,b,.3),6.1,6.6],
            [mix(a,b,.46),5.9,6.6],[mix(a,b,.65),5.35,6.25],[mix(a,b,.85),4.3,4.6],[b,4.05],
            [mix(b,c,.17),4.6,5.1],[mix(b,c,.31),4.6,4.95],[mix(b,c,.50),3.98,4.15],
            [mix(b,c,.76),3.23],[mix(b,c,.95),2.9],[mix(b,c,1.015),2.66],[mix(b,c,1.07),2.1]],[skin],20);
          ellipsoid(b,I,4.25,4.2,4.4,skin,12);
        }
        if(k===9)pipe([[mix(b,c,.78),3.81],[mix(b,c,.81),3.86],[mix(b,c,.98),3.65],[c,3.54]],[ivory],14);
      }
      // A continuous pull from waist to chin, over crown, then forwards and off.
      const [low,high]=curve(f,[[0,-48,8],[45,-48,8],[50,-50,10],[55,-49,21],
        [60,-48,30],[67,-45,38],[74,-39,43],[82,-32,43],[87,-26,43],
        [91,-12,43],[93,3,43],[95,30,42],[97,39,43],[99,41,44]]);
      const grip=k=>mix(P[k+1],P[k+13],.5);
      const L=grip(25),R=grip(40);
      const leftFree=E(114,123),rightFree=E(130,139),fly=E(142,149);
      const lead=mix(mix(L,R,.5),R,leftFree);
      const hold=mix(lead,L,E(129,135));
      const flight=max(0,(f-148)/30);
      const throwPos=[75+305*flight,5-535*flight,128+121*flight-490*flight*flight];
      const hand=mix(hold,throwPos,fly);
      const off=E(94,100);
      const bias=sin(phase)*1.25;
      // Keep the shoulder openings attached to the arm tubes until the hem has
      // passed the head. After release the material trails the moving hand.
      function tube(q,a){
        const z=lerp(low,high,q);
        const x=sin(a),y=cos(a),front=max(0,y),back=max(0,-y);
        const top=E(46,62),stretch=E(63,90);
        const [w,d]=curve(z,[[-52,18.5,14.3],[-40,17.6,13.1],[-31,16.75,13.1],
          [-14,20.6,14.7],[-5,22.5,16.8],[0,23.4,15.1],[4,20.8,13.7],[8,8.9,9.7],
          [15,11.6,13.1],[24,12.4,15.4],[35,11.2,13.4],[42,8.7,9.7]]);
        // The back edge stays lower until the wrists pass over the hair.
        const cowl=step(2,19,z)*top;
        const dim=1-.63*step(30,max(31,high+1),z);
        const crest=step(0,9,z)*(1-step(9,16,z));
        const wr=.45*sin(8*a+3*q+bias)+.21*sin(13*a-q*7)+.31*sin(29*q+x*5+phase);
        const folds=wr*(.62+.95*step(0,1,1-q)+.71*top);
        const r=(w+folds+crest*top*9+1.4*cowl)*dim;
        const deep=(d+folds+crest*top*6+3*cowl)*dim;
        let p=chestPoint((min(z,0)+51)/51,x*r,1.95+y*deep);
        const lift=cowl*(3.4+8*stretch+4*front);
        p=add(p,turn(thorax,[0,lift+stretch*step(30,44,z)*11-1.6*back,z>0?z:0]));
        p[2]+=1.1*sin(3*a+phase)*run*(1-q)+q*q*(1-top)*(-5*front**4)-E(60,83)*4*front*(1-q);
        if(z>5&&top>.05){
          const head=sub(p,P[7]),dist=hypot(head[0]/11.3,(head[1]-2)/14,(head[2]-7)/15.8);
          if(dist<1&&dist>.01)p=mix(p,add(P[7],add([0,2,7],mul(sub(head,[0,2,7]),1/dist))),top);
        }
        // Hinge the bottom edge around the crown before the fabric drops.
        const hinge=E(91,96)*step(-14,24,z);
        p=add(p,[0,hinge*8,hinge*4]);
        const drop=1-q,drag=sin(phase-3*drop);
        const lag=lerp(1,1.8,rightFree);
        const fling=E(139,150);
        const span=(1-leftFree)*min(23,hypot(...sub(L,R))*.54);
        const rumple=wr*(1-.76*q*q);
        const out=lerp(-1,1,fling);
        let loose=add(hand,[
          x*(4.4+drop*9+span*q+1.64*rumple)+drop*(lag*drag*8-24*out*rightFree-33*(E(113,123)-E(126,135))+26*(E(129,136)-E(138,144))),
          2.7+y*(4.6+1.6*rumple+drop*3.2)+drop*(6+4*drag+8*fling),
          -drop*(42+6*drag-19*fling-14*(E(115,121)-E(127,132))-17*(E(131,137)-E(140,146)))+2.3*rumple+sin(6*a+drop*3)*drop*2
        ]);
        if(f<111)loose[1]+=max(0,111-f)*drop*2.3;
        // Pull the collar to the two actual palms, not a fixed cylinder.
        const edge=mix(L,R,(1-x)*.5);
        const tuck=E(44,55)*(1-E(94,101))*step(.77,1,q);
        p=mix(p,add(edge,[x*3.25,5.5*y,1.7*sin(4*a)]),tuck*.91);
        // During the hand-off gather the collar directly between thumb and
        // index. Distant folds still swing freely below this narrow seam.
        const pinch=E(110,121)*(1-E(145,151))*step(.87,1,q);
        loose=mix(loose,add(hand,[2.8*x,2.95*y,.9*sin(4*a)]),pinch);
        return mix(p,loose,off);
      }
      if(f<171){
        rings(34,40,(q,a,i,j)=>{
          const seam=(j===10||j===30)&&f<68;
          const color=i===34||i===33&&f<48?trim:seam?[.6,.62,.66]:ivory;
          return [tube(q,a),color];
        });
        for(const [k,s,free] of [[9,1,leftFree],[13,-1,rightFree]]){
          const a=P[k],b=P[k+1],c=P[k+2],gr=s>0?L:R;
          const loose=E(86,104);
          const path=[],colors=[];
          for(let j=0;j<=22;j++){
            const t=j/22;
            const startT=loose*(.64+.2*E(101,117));
            const u=lerp(startT,min(1,.97+.07*loose),t);
            const center=u<.52?mix(a,b,u/.52):mix(b,c,(u-.52)/.48);
            const v=step(0,.42,t);
            const root=mix(mix(chest,a,.65),tube(.72,s*PI/2),loose);
            let pos=mix(root,center,lerp(step(0,.135,t),v,loose));
            let radius=curve(u,[[0,9.3],[.15,9],[.36,7.3],[.49,6.8],[.65,6.5],[.89,5.1],[1,4.2]])[0];
            radius+=loose*1.1;
            pos=mix(pos,add(gr,[0,2,0]),free*(1-v));
            const tail=add(tube(.71,s*PI/2),[s*12*t+t*7*cos(phase-4*t),4*t,-31*t+7*t*sin(phase-4*t)]);
            pos=mix(pos,tail,free);
            path.push([pos,lerp(radius,5.1-1.9*t,free)]);
            colors.push(j===22?[.23,.28,.35]:ivory);
          }
          pipe(path,colors,18,.74);
          if(f<94){
            const size=1-E(88,94);
            ellipsoid(mix(mix(chest,a,.87),path[4][0],loose),thorax,10.85*size,10.1*size,8.1*size,ivory);
          }
        }
      }
      // Optional kinesiology tape visible at the left knee in the source.
      const knee=P[19],shin=P[20];
      pipe([[mix(knee,shin,.035),5.8],[mix(knee,shin,.06),5.97],[mix(knee,shin,.143),6.05]],[band],18);
      return data.subarray(0,count);
    }
    return build;
  }
  function camera(f,angle=0,zoom=1){
    // A moving touchline camera, then a head-on approach and a tighter finish.
    const [yaw,scale,centre]=curve(f,[[0,1.15,1.13,94],[20,1.22,1.03,92],
      [32,1.24,1.10,92],[48,1.18,1.23,96],[71,1.09,1.24,104],[87,.76,1.28,106],
      [104,.36,1.33,103],[130,.16,1.36,101],[157,.08,1.39,101],
      [196,.02,1.41,109],[206,-.13,1.72,111],[227,-.03,2.01,119],
      [247,.16,1.73,119],[263,.31,2.16,124],[280,.34,2.08,119]]);
    return [yaw+angle,scale*zoom,centre*scale*zoom];
  }
  function pack(S,bind,packed){
    for(let i=0;i<67;i++){
      const r=S.M[i],v=sub(S.P[i],turn(r,bind[i]));
      for(let j=0;j<3;j++)packed.set([r[0][j],r[1][j],r[2][j],v[j]],i*12+j*4);
    }
  }
  return {pose,geometry,camera,pack,last:280};
})();
