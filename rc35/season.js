  async function seasonPicker(){
    invalidate();
    const id=generation;
    const button=(textContent,onclick)=>el("button",{type:"button",class:"t-btn",textContent,onclick});
    const box=el("div",{class:"t-card",textContent:"Loading…"});
    body.replaceChildren(button("‹ Teams",renderList),box);body.scrollTop=0;
    try{
      const request=selection=>api({rc30tac:"season_picker",...(selection===undefined?{}:{selection})});
      const data=await request();
      if(id!==generation)return;
      const tabs=el("div",{style:"display:grid;grid-template-columns:1fr 1fr;gap:6px"});
      const status=el("p",{class:"t-note"}),teams=el("select",{style:"width:100%;min-height:48px;font-size:16px"});
      teams.setAttribute("aria-label","New season team");
      const note=el("p",{class:"t-note",textContent:"Applies once when you start a new season in My League. The in-game list may still show the original names. Your current season stays unchanged."});
      let current;
      const show=choice=>{
        const league=data.leagues.find(c=>c.id===choice?.competition);
        const team=league?.teams.find(t=>t.id===choice.team);
        status.textContent=team?"Next season · "+league.name+" · "+team.name:"No selection · Use in-game choice";
        clear.disabled=!team;
      };
      const change=async value=>{
        apply.disabled=clear.disabled=true;
        try{
          const result=await request(value);
          if(id!==generation)return;
          data.selection=result.selection;show(result.selection);
        }catch(e){status.textContent=e.message;clear.disabled=false;}
        finally{apply.disabled=false;}
      };
      const clear=button("Clear selection",()=>change(null));
      const apply=button("Use for next season",()=>change({competition:current.id,team:Number(teams.value)}));
      function open(c){
        current=c;
        for(const [i,b] of Array.from(tabs.children).entries()){
          b.setAttribute("aria-pressed",String(data.leagues[i]===c));
          b.style.color=data.leagues[i]===c?"#ffd779":"";
        }
        teams.replaceChildren();
        for(const t of c.teams)teams.append(el("option",{value:t.id,textContent:t.name+(t.added?" · Added":"")}));
        if(data.selection?.competition===c.id)teams.value=String(data.selection.team);
      }
      for(const c of data.leagues)tabs.append(button(c.name,()=>open(c)));
      box.replaceChildren(tabs,teams,note,apply,status,clear);
      open(data.leagues.find(c=>c.id===data.selection?.competition)||data.leagues[0]);show(data.selection);
    }catch(e){if(id===generation)box.textContent=e.message;}
  }
