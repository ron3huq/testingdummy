    // Use the same F records as Advanced and the existing atomic batch save.
    const detail=(title,help)=>{
      const section=el("details",{class:"u-it"},el("summary",{textContent:title,style:"font-weight:bold;padding:10px 0"}),text(help));
      body.append(section);return section;
    };
    const values=tracks.flatMap(t=>[t.low,t.mid,t.full]);
    const speeds=detail("Edit speed samples","Mỗi dòng là một mẫu trong bảng sút. Chọn đúng mức 40 hoặc 99 và mẫu 1–6 để sửa ba mốc. Chưa xác minh tư thế nào dùng từng mẫu. Mốc nhẹ ≤ nửa lực ≤ đầy lực.");
    const pick=el("select",{style:"max-width:100%;min-height:40px","aria-label":"Shot sample"});
    tracks.forEach(({lvl,i},n)=>pick.append(el("option",{value:n,textContent:"Rating "+lvl+" · Sample "+(i+1)})));
    const sampleBox=el("div"),status=el("div",{class:"u-note"});
    function sync(){
      const invalid=tracks.find(t=>cur(t.low)>cur(t.mid)||cur(t.mid)>cur(t.full));
      status.textContent=invalid?"Kiểm tra mức "+invalid.lvl+", mẫu "+(invalid.i+1)+". Ba mốc đang sai thứ tự.":
        "Đã chỉnh "+values.filter(isSet).length+" / "+values.length+" mốc trong nhóm đang xem.";
      paint();
    }
    function sampleView(){
      const t=tracks[Number(pick.value)];
      sampleBox.replaceChildren();
      for(const [k,label] of [["low","Low power"],["mid","Half power"],["full","Full power"]])
        sampleBox.append(el("b",{textContent:label}),single(t[k],sync));
      sampleBox.append(button("Reset this sample",()=>{
        for(const point of [t.low,t.mid,t.full])put(point,null);
        sampleView();
      }));
      sync();
    }
    pick.onchange=sampleView;
    speeds.append(pick,sampleBox,status);sampleView();
    // A staged full-bar edit also refreshes the active sample editor.
    const stageAction=commit.onclick;
    commit.onclick=()=>{stageAction();sampleView();};
    panel.lastChild.addEventListener("click",sampleView);
    const profile=el("details",{class:"u-it"},el("summary",{textContent:"Cross & finesse · All players",style:"padding:12px 0;color:#f5d473"}));
    const presetNote=el("div",{class:"u-note"});
    const buildProfile=kind=>{
      const rows=[];
      if(kind==="cross"){
        for(const [field,v] of [["centeringCurveBase",4.8],["centeringCurveAdjustMax",5.4],["adjustSpeed",12],["centeringMaxSpeedHigh",98],["centeringMaxSpeedLow",94]])
          rows.push([find("cross",field),v]);
      }else{
        for(const rating of [40,99])for(let i=0;i<6;i++){
          for(const [level,from] of [["Min","Mid"],["Mid","Max"],["Max","Max"]]){
            const x=find("shoot","controlShootGage"+level+rating+"["+i+"]");
            const n=find("shoot","normalShootGage"+from+rating+"["+i+"]");
            rows.push([x,Math.max(x?.g,n?.g)]);
          }
        }
        rows.push([find("shoot","control_dy.gageMax"),14]);
      }
      return rows;
    };
    function stageProfile(kind,restore){
      const rows=buildProfile(kind);
      if(rows.some(([x,v])=>!x?.r||!Number.isFinite(v))){
        presetNote.textContent="Thiếu bảng gốc. Chưa thay đổi thông số.";return;
      }
      for(const [x,v] of rows)put(x,restore?null:v);
      paint();sampleView();
      presetNote.textContent=(restore?"Restore":"Draft")+" · "+rows.length+" fields · Review → Save";
    }
    profile.append(text("Dùng chung cho hai đội. Không thêm kỹ năng vào thẻ. Cross tăng hệ số cong và tốc độ tạt. Finesse giảm độ bổng và đổi tốc độ cho cả 12 mẫu. Không ép hoạt ảnh kỹ năng. Mỗi nút thay cả nhóm, kể cả giá trị tự chỉnh. Restore đưa nhóm về gốc."),
      button("Stage curved crosses",()=>stageProfile("cross",false)),
      button("Restore crosses",()=>stageProfile("cross",true)),
      button("Stage fast finesse",()=>stageProfile("control",false)),
      button("Restore finesse",()=>stageProfile("control",true)),presetNote);
    body.insertBefore(profile,panel);
    function flight(title,help,fields){
      const rows=fields.map(([group,key,label,hint])=>[find(group,key),label,hint]);
      const section=detail(title,help);
      const available=rows.filter(([x])=>x?.r&&x.g!=null);
      if(!available.length){section.append(text("Chưa đọc được dữ liệu nhóm này."));return;}
      const note=el("div",{class:"u-note"}),list=el("div");
      function update(){
        const get=name=>available.find(([x])=>x.f[1]===name)?.[0];
        const n=get("nonSpinMin"),m=get("nonSpinMax");
        const low=get(mode+"_dy.gageMin"),high=get(mode+"_dy.gageMax");
        const error=n&&m&&cur(n)>=cur(m)?"Ngưỡng dưới phải nhỏ hơn ngưỡng trên.":
          low&&high&&cur(low)>cur(high)?"Độ bổng lực nhẹ phải thấp hơn hoặc bằng mức đầy lực.":"";
        note.textContent=error||"Đã chỉnh "+available.filter(([x])=>isSet(x)).length+" / "+available.length+" thông số.";
      }
      function render(){
        list.replaceChildren();
        for(const [x,label,hint] of available)
          list.append(el("b",{textContent:label}),text(hint),single(x,update));
        update();
      }
      section.append(note,list,button("Reset "+title,()=>{for(const [x] of available)put(x,null);render();}));
      render();
    }
    if(mode!=="powerfull")flight("Launch height","Ba giá trị riêng cho "+groups[mode]+". Giữ nguyên tốc độ sút và các hệ số bóng. Thử cách cầu môn 20 m ở ba mức lực.",[
      ["shoot",mode+"_dy.gageMin","Low-power height","Mốc bổng ở đầu lực thấp. Thử 3 → 3,3 và so bóng ở vạch 5 m đầu."],
      ["shoot",mode+"_dy.gageMax","Full-power height","Mốc bổng ở đầu đầy lực. Thử giảm 5% khi vượt xà. So độ cao ban đầu trước khi chỉnh pha rơi."],
      ["shoot",mode+"_dy.interpolateRate","Height interpolation","Hệ số nối hai đầu lực, không phải góc tính bằng độ. Thử 0,5 → 0,55 ở nửa lực. Chưa xác minh công thức nội suy."]]);
    body.append(el("h3",{textContent:"Shared ball physics"}),text("Dùng chung cho hai đội và cả ba kiểu sút. Không có bằng chứng các thanh này tự kích hoạt kỹ năng. Thay từng giá trị rồi bấm Save. Nút Stage phía trên chỉ đổi tốc độ đầy lực."));
    flight("Knuckle shot","Dùng thẻ có Knuckle Shot. Sút thẳng từ 25 m, giữ cùng chân và lực. Quay từ sau cầu môn để phân biệt bóng lắc hai phía với bóng cong một chiều.",[
      ["ball","nonSpinRate","Knuckle intensity","Thử 1 → 1,12. Đếm số lần bóng đổi hướng ngang trong 10 cú. So thêm 10 cú gốc vì bóng có thể lắc khác nhau mỗi lần."],
      ["ball","nonSpinMin","Lower threshold","Mốc dưới của khoảng tốc độ. Tăng để thu hẹp phía sút chậm. Chưa biết đơn vị có trùng với bảng tốc độ sút."],
      ["ball","nonSpinMax","Upper threshold","Thử 105 → 115 nếu chỉ sút rất mạnh mới mất lắc. Đây là ngưỡng trong bảng bóng, không phải giới hạn lực."],
      ["ball","nonSpinTopRiseDecRate","Ascent decay","Thử 1 → 1,05. Đếm số khung từ lúc chân chạm bóng đến đỉnh. Giữ nguyên hệ số pha rơi."],
      ["ball","nonSpinTopDownDecRate","Descent decay","Thử 1 → 0,95, so số khung từ đỉnh đến cầu môn. Chưa xác minh thay đổi độ rơi theo chiều nào."]]);
    flight("Dipping shot","Dùng thẻ có Dipping Shot. Quay ngang để thấy điểm cao nhất và điểm qua vạch. Chỉ so những cú có hướng, lực và khoảng cách giống nhau.",[
      ["ball","topSpinChangeSpeed","Transition threshold","Thử 10 → 11. So khoảng cách từ điểm sút đến đỉnh bóng. Mốc này không biểu diễn giây hay mét."],
      ["ball","topSpinRiseDecRate","Ascent decay","Thử 1 → 1,05 khi giữ nguyên độ bổng ban đầu. So độ cao đỉnh và số khung đến đỉnh."],
      ["ball","topSpinDownDecRate","Descent decay","Thử 1 → 0,95. So mức hạ trong 5 m cuối. Nếu thay đổi cả độ bổng, khó xác định nguyên nhân."]]);
    flight("Spin and bend","Ảnh hưởng có thể lan sang tạt bóng và đá phạt. So bóng xoáy với một cú sút thẳng.",[
      ["ball","magnusRate","Magnus coefficient","Thử 0,035 → 0,037, đo khoảng lệch ngang khi bóng qua vạch. Giữ nguyên chân thuận và hướng ngắm."]]);
