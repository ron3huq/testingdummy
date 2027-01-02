    async function library(){
      if(window.RC34Tracks)return window.RC34Tracks;
      // Keep the preview file off the startup path, including Enter Game.
      return new Promise((resolve,reject)=>{
        const node=document.createElement("script");
        node.src="rc34-poses.js";
        const done=()=>{
          clearTimeout(limit);node.remove();
          if(window.RC34Tracks)resolve(window.RC34Tracks);
          else reject(Error("Scene library unavailable. Check assets/launcher/rc34-poses.js."));
        };
        const limit=setTimeout(done,12000);
        node.onload=node.onerror=done;document.head.append(node);
      });
    }
    async function celebrate(){
      head("Celebrations · "+ctx.name,true);clear();loading();
      const revision=s.revision;
      const read=async(list=false)=>{
        if(ctx.ownedPreview){
          const card=await T("ui78_appearance_get",{id:String(ctx.id),serial:ctx.serial,section:list?"celebrations":"skin"});
          const choices={};
          for(const k of ["59","60"]){
            choices[k]=(card.choices?.[k]||[]).map(o=>({...o,label:[...new Set((o.cards||[]).map(c=>c.name))].join(" / ")}));
          }
          return {celebration_choices:choices,values:{celebrations:{"59":card["59"],"60":card["60"]}}};
        }
        const r=await T("ui712_transfer_player_get",{...req(),section:list?"celebrations":""});
        if(String(r.player_id)!==String(ctx.id)||+r.competition!==+ctx.comp)throw Error("Reload this player.");
        return r;
      };
      let r;
      try{r=await read(true);}catch(e){if(revision===s.revision)s.body.textContent=e.message;return;}
      if(revision!==s.revision)return;
      const saved={...r.values.celebrations},cur={...saved},opening={...saved};
      const norm=v=>String(v??"").normalize("NFD").replace(/[\u0300-\u036f]/g,"").toLowerCase().trim();
      const label=(tag,text)=>el(tag,{class:"r-hint",textContent:text});
      const btn=(textContent,onclick)=>el("button",{type:"button",class:"r-chip",textContent,onclick});
      const row=(...children)=>el("div",{style:"display:flex;align-items:center;justify-content:center;flex-wrap:wrap;gap:5px;margin:6px 0"},...children);
      const video=clipPreview(),clipBox=el("details",{},el("summary",{textContent:"Local reference video"}),video.wrap);
      const names={"59":"Goal","60":"Special"};
      let key="59",tracks={},codes=[],shown=[],selected="",activeClip="";
      const shape={};
      const studio=stage("celebrations",shape);
      ed("studio",{...req(),mode:"body"}).then(data=>{
        if(revision!==s.revision)return;
        Object.assign(shape,data.baseline,data.values);
        studio.update();
      }).catch(()=>{});
      const note=label("p","Loading local scenes…"),owner=label("p","");
      const pick=el("select",{style:"max-width:56%;min-height:38px;min-width:136px"});
      pick.setAttribute("aria-label","Preview scene");
      let playingRun=false;
      const tabs=Object.keys(names).map(k=>btn(names[k],()=>{
        if(key===k&&!playingRun)return;
        key=k;query.value="";redraw(true);showCard();
      }));
      const query=el("input",{type:"search",placeholder:"Name, card ID or #code",style:"width:100%"});
      const hits=el("div",{class:"r-hits",style:"max-height:196px"}),count=el("small");
      const idLabel=el("input",{style:"height:40px;max-width:50%;min-width:114px"});
      idLabel.setAttribute("aria-label","Celebration ID");
      idLabel.readOnly=true;idLabel.hidden=true;
      const choices=()=>r.celebration_choices[key]||[];
      const storageKey=()=>"rc34.preview."+key+"."+cur[key];
      const readLink=()=>{try{return localStorage.getItem(storageKey());}catch{return null;}};
      const mapped=()=>window.RC34Links?.[key]?.[cur[key]];
      const variants=row();
      function selectScene(code){
        if(playingRun)sceneMode(false);
        selected=code;pick.value=code;
        studio.load(code,tracks[code]);
        link.disabled=!code||!cur[key];
        unlink.disabled=!readLink();
        const tag=names[key]+" #"+cur[key],record=mapped();
        variants.replaceChildren();
        if(record?.clips.length>1){
          for(const item of record.clips){
            const b=btn(item,()=>selectScene(item));
            b.disabled=item===code;variants.append(b);
          }
        }
        if(!code){
          note.textContent=cur[key]?tag+" · Scene "+(record?.scene||"unknown")+" has no main track in V19.1. Browse scenes below.":tag+" · Default. No single animation assigned.";
        }else if(readLink()===code){
          note.textContent="Your local reference for "+tag+".";
        }else if(record?.clips.includes(code)){
          note.textContent=tag+" · V19.1 scene "+record.scene+
            (code.slice(0,4)===record.scene?" · Main player":" · Shared cutscene reference "+code);
        }else{
          note.textContent="Browsing scenes · "+tag+" stays selected.";
          if(record?.clips.length)variants.append(btn("Back to "+tag,showCard));
        }
      }
      function showCard(){
        const title=names[key]+" celebration #"+cur[key];
        if(title!==activeClip){activeClip=title;video.show(title);}
        if(!codes.length)return;
        const stored=references.open?readLink():null;
        selectScene(tracks[stored]?stored:mapped()?.clips[0]||"");
      }
      const link=btn("Link preview",()=>{
        if(!selected||!cur[key])return;
        try{localStorage.setItem(storageKey(),selected);selectScene(selected);}
        catch{note.textContent="Local storage unavailable.";}
      });
      const unlink=btn("Unlink",()=>{
        try{localStorage.removeItem(storageKey());showCard();}
        catch{note.textContent="Local storage unavailable.";}
      });
      function stepScene(dir){
        if(codes.length)selectScene(codes[selected?(codes.indexOf(selected)+dir+codes.length)%codes.length:dir>0?0:codes.length-1]);
      }
      pick.append(el("option",{value:"",textContent:"Browse scenes",disabled:true}));
      pick.onchange=()=>selectScene(pick.value);
      const chooser=row(btn("‹ Scene",()=>stepScene(-1)),pick,btn("Scene ›",()=>stepScene(1)));
      function choose(id){
        cur[key]=id;redraw(false);showCard();
        s.body.scrollTop=0;
      }
      function stepId(dir){
        if(!shown.length)return;
        const i=shown.findIndex(o=>o.id===cur[key]);
        choose(shown[i<0?(dir>0?0:shown.length-1):(i+dir+shown.length)%shown.length].id);
      }
      function redraw(reset){
        const list=choices(),f=norm(query.value),entry=list.find(o=>o.id===cur[key]);
        shown=list.filter(o=>!f||(f.startsWith("#")?String(o.id)===f.slice(1):String(o.id).includes(f)||norm(o.label).includes(f)||(o.cards||[]).some(c=>String(c.id)===f||norm(c.name).includes(f))));
        tabs.forEach((b,i)=>{
          const k=Object.keys(names)[i];
          b.textContent=names[k]+" #"+cur[k]+(saved[k]!==cur[k]?" *":"");
          b.setAttribute("aria-pressed",String(key===k));b.style.color=key===k?"#ffd779":"";
        });
        idLabel.value=cur[key];owner.textContent=entry?.label||"No named reference";
        count.textContent=shown.length+" / "+list.length;
        const pos=hits.scrollTop;
        hits.replaceChildren();
        for(const o of shown){
          const b=el("button",{type:"button",class:o.id===cur[key]?"on":""},"#"+o.id+(o.id===cur[key]?" ✓":""),el("small",{textContent:(window.RC34Links?.[key]?.[o.id]?.scene?"Scene "+window.RC34Links[key][o.id].scene+" · ":"")+o.label}));
          b.onclick=()=>{query.value="";search.open=false;choose(o.id);};hits.append(b);
        }
        if(!shown.length)hits.textContent="No match";
        hits.scrollTop=reset?0:pos;
      }
      query.oninput=()=>redraw(true);
      const restore=btn("Restore opening ID",()=>{query.value="";choose(opening[key]);});
      const help=el("details",{},el("summary",{textContent:"How preview links work"}),
        label("p","3D uses V19.1 main tracks and V9 meshes. The kit, lighting and body scale are previews. Teammates, props and effects are omitted. Scene controls never edit your card. Link preview stores a personal reference for this ID on this device. To change a card, select a valid Goal or Special ID and save."));
      const save=saveBar("Save celebrations",async()=>{
        if(playingRun)return "Return to Goal or Special first.";
        const changes=Object.fromEntries(Object.entries(cur).filter(([k,v])=>saved[k]!==v));
        if(!Object.keys(changes).length)return "Nothing changed.";
        const before=(await read()).values.celebrations;
        if(Object.keys(saved).some(k=>before[k]!==saved[k]))throw Error("Celebrations changed. Reopen.");
        if(ctx.ownedPreview)await T("ui78_appearance_apply",{id:String(ctx.id),serial:ctx.serial,values:changes});
        else await T("ui712_transfer_player_apply",{...req(),values:{celebrations:changes}});
        const after=(await read()).values.celebrations;
        if(Object.keys(cur).some(k=>after[k]!==cur[k]))throw Error("Reopen to check the saved IDs.");
        Object.assign(saved,after);redraw(false);
        return "Saved and read back. Reopen before playing.";
      });
      link.disabled=unlink.disabled=true;
      const fold=(title,...nodes)=>el("details",{class:"r-card"},el("summary",{textContent:title}),...nodes);
      const search=fold("Find a player or ID",query,row(count,restore),hits,owner);
      search.ontoggle=()=>{if(!search.open&&query.value){query.value="";redraw(false);}};
      const references=fold("Scene details",chooser,variants,row(link,unlink),help,clipBox);
      references.ontoggle=()=>{if(!references.open&&codes.length)showCard();};
      const ids=row(btn("‹ Previous",()=>stepId(-1)),idLabel,btn("Next ›",()=>stepId(1)));
      for(const b of ids.querySelectorAll("button"))b.style.cssText="min-height:44px;flex:1;font-size:15px";
      const sprint=btn("CR7 · Shirt off",()=>{
        sceneMode(true);studio.load("CR7-RUNOUT",null);
        note.textContent="Full sequence · Editor only · Card unchanged";
        s.body.scrollTop=0;
      });
      sprint.disabled=true;
      const actions=el("div",{},ids,save),options=el("div",{},search,references);
      function sceneMode(enabled){
        playingRun=enabled;
        actions.hidden=options.hidden=enabled;
        // The fixed Done/Save bar is a sibling of the scrolling editor.
        // Preserve Done and the unsaved values while hiding the write action.
        for(const button of s.bar.querySelectorAll("button")){
          if(button.textContent.trim()==="Save celebrations"||button.dataset.cr7Save){
            button.dataset.cr7Save="1";
            button.style.display=enabled?"none":"";
          }
        }
        sprint.setAttribute("aria-pressed",String(enabled));
        sprint.style.color=enabled?"#ffd779":"";
        tabs.forEach((tab,i)=>{
          const current=!enabled&&Object.keys(names)[i]===key;
          tab.style.color=current?"#ffd779":"";tab.setAttribute("aria-pressed",String(current));
        });
      }
      s.body.replaceChildren(row(...tabs,...(studio.isRonaldo?[sprint]:[])),studio.panel,actions,note,options);
      redraw(true);showCard();
      try{
        tracks=await library();
        if(revision!==s.revision)return;
        codes=Object.keys(tracks).sort();sprint.disabled=!codes.length;
        for(const n of codes)pick.append(el("option",{value:n,textContent:"Scene "+n+" · "+(tracks[n][0]/30).toFixed(1)+" s"}));
        redraw(false);showCard();
      }catch(e){if(revision===s.revision)note.textContent=e.message;}
    }
