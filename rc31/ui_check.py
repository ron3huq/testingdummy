"""Run with Playwright and Chromium against unpacked assets."""
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path='/usr/bin/chromium')
    page=browser.new_page(viewport={'width':360,'height':740},has_touch=True)
    page.set_default_timeout(2500)
    errors=[]
    page.on('pageerror',lambda err:errors.append(str(err)))
    page.set_content('<div id="tac"><div id="body"></div><div id="bar"></div></div>')
    page.evaluate("""() => {
      window.LauncherApi={}; window.calls=[];
      window.EditorUI={U:{api:async (_,payload)=>{
        calls.push(payload);
        if(payload.action==='ui712_transfer_get') return {ready:true,team:{kickers:Array(6).fill(null),
          roster:Array.from({length:14},(_,i)=>({id:String(i),name:'Test'+i,shirt:i+1,role:i%12,x:50,y:40}))}};
        return {positions:{0:12,1:2,13:0},foot:{42:0,43:1,45:3},
          values:{tendencies:{63:1,69:0},sleeve:'inner',accessories:{8:2},accessory_colors:{8:'#ff5500'}},accessory_choices:{8:'Layer',9:'Neck'}};
      }}};
      window.ctx={team:{id:1},comp:518,name:'Player',role:12,id:7,teams:[]};
    }""")
    page.add_script_tag(path=str(Path(sys.argv[1])/'rc30-squad.js'))
    page.evaluate('RC30Squad.player(ctx)')
    page.get_by_text('Foot & positions',exact=True).tap()
    assert page.get_by_label('CF proficiency').input_value()=='2'
    page.get_by_text('GK',exact=True).tap()
    page.get_by_label('CF proficiency').select_option('1')
    page.get_by_text('Save foot & positions',exact=True).tap()
    assert page.evaluate('calls.at(-1).req.positions')=={'0':0,'1':1,'13':2}
    page.evaluate('RC30Squad.player(ctx)')
    page.get_by_text('Accessories & sleeves',exact=True).tap()
    page.get_by_text('High neck',exact=True).tap()
    page.get_by_text('Save accessories',exact=True).tap()
    assert page.evaluate('calls.at(-1).req.values.accessory_colors')=={'8':'#ff5500','9':'#ff5500'}
    page.evaluate('RC30Squad.player(ctx)')
    page.get_by_text('CPU style',exact=True).tap()
    page.get_by_text('Long Ranger',exact=False).tap()
    page.get_by_text('Save CPU style',exact=True).tap()
    assert page.evaluate('calls.at(-1).req.values.tendencies')=={'69':1}
    page.evaluate('document.getElementById("rsq").hidden=true;RC30Squad.lineup(body,bar,ctx)')
    page.get_by_text('⇄ Swap 2 players',exact=True).tap()
    for i in [0,1,1,2]:
        page.locator('.sq-b').nth(i).tap()
    assert page.locator('.sq-b span').all_text_contents()==['Test12','Test13','Test11']
    assert not errors,errors
    print('Touch UI: positions, sleeves and two consecutive swaps passed')
    page.set_content('<div id="home"><div class="quick-grid"></div></div>')
    page.evaluate("""() => {
      window.LauncherApi={}; window.calls=[];
      window.EditorUI={U:{api:async (_,payload)=>{
        calls.push(payload);
        if(payload.rc30tac==='comps') return {comps:[{id:122,name:'Test'}],styles:['Test']};
        if(payload.rc30tac==='teams') return {teams:[{id:12,name:'TestClub',style:0}]};
        if(payload.rc30tac==='days') return {season:2,key:'test',days:[{n:1,locked:true,match:'A',mode:0},{n:2,locked:false,match:'B',mode:0}]};
        return {};
      }}};
    }""")
    page.add_script_tag(path=str(Path(sys.argv[1])/'rc30-tactics.js'))
    page.evaluate('RC30Teams.open()')
    page.get_by_text('TestClub',exact=True).first.tap()
    page.get_by_text('Schedule',exact=True).tap()
    assert page.locator('#tac select').first.is_disabled()
    page.locator('#tac select').last.select_option('4')
    assert page.evaluate('calls.at(-1).rc30tac==="day_save" && calls.at(-1).fixture===2 && calls.at(-1).mode===4')
    assert not errors,errors
    print('Matchday tab and weather save passed')
    import tempfile
    sys.path.insert(0,str(Path(sys.argv[1]).resolve().parent/'gateway-release/work/tools'))
    import rc30_tune as tuning
    with tempfile.TemporaryDirectory() as tmp:
        tuning.CFG=Path(tmp)/'test.json'
        page=browser.new_page(viewport={'width':360,'height':740},has_touch=True)
        page.set_default_timeout(4000)
        page.on('pageerror',lambda e:errors.append(str(e)))
        import rc25_settings as settings
        page.set_content('<button id="realtime-settings">Match Settings</button>')
        page.expose_function('bridge',lambda r:settings.snapshot() if r.get('rc30ed') else tuning.handle(r))
        page.evaluate("""() => {
          window.LauncherApi={};window.RC30Dialog={ask:async()=>true};
          window.EditorUI={U:{api:(_,req)=>window.bridge(req)}};
        }""")
        page.add_script_tag(path=str(Path(sys.argv[1])/'rc30-tune.js'))
        page.evaluate('RC30Tune.open()')
        page.locator('.u-sec').first.wait_for()
        assert page.locator('.u-sec').count()==11
        print(page.locator('.u-sec').all_text_contents())
        page.locator('.u-q').fill('Free kick support angle')
        page.get_by_text('Set pieces / Support & shape · Free kick support angle',exact=True).tap()
        assert page.locator('.u-it input[type=number]').count()>0
        page.locator('.u-x').first.tap()
        page.locator('.u-q').fill('normal_dy.gageMax')
        page.locator('.u-body .u-more').first.tap()
        assert not page.get_by_text('Quick',exact=True).count()
        control=page.locator('.u-it input[type=number]').first
        control.fill('1.01')
        control.press('Tab')
        page.locator('.u-bar .p').tap()
        page.get_by_text('Saved. Check the next match.').wait_for()
        assert tuning.config()['raw']
        page.locator('.u-x').first.tap()
        page.get_by_text('Reset all gameplay values',exact=True).tap()
        page.get_by_text('Gameplay values restored.').wait_for()
        assert not tuning.config()['raw']
        page.get_by_text('Close',exact=True).tap()
        page.locator('#realtime-settings').tap()
        page.locator('#tune select').first.wait_for()
        assert page.locator('#tune select').count()==8
        assert page.locator('#tune select').first.locator('option').all_text_contents()[-4:]==['+1.25','+1.5','+1.75','+2']
        assert not errors,errors
        print('Match Settings and tuning save/reset passed')
    browser.close()
