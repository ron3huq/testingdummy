"""Touch tests at 360px with the shipped launcher JS and Python handlers."""
from pathlib import Path
from playwright.sync_api import sync_playwright
from types import SimpleNamespace
import os, sqlite3, sys, tempfile

launcher=Path(sys.argv[1]).resolve()
sys.path.insert(0,str(launcher.parent/'gateway-release/work/tools'))
import rc30_tune as tuning, rc30_tactics as tactics, rc30_editor as editor
conn=sqlite3.connect(':memory:')
conn.execute('CREATE TABLE gameplayers(id INTEGER,serial INTEGER)')
module=SimpleNamespace(_logic=SimpleNamespace(conn=conn))
state=dict(competition_id=113,team_id=8,season=1,played={str(i):dict(matches=[
    dict(home_team_id=8,away_team_id=24,home_goals=i,away_goals=1)],
    cpu_player_stats=[dict(team_id=24,player_id=123,goal=1,assist=0)]) for i in (1,2)})
def bridge(req):
    if req.get('rc30ed')=='studio':return editor._studio(module,req)
    if req.get('rc30tac')=='season_picker':
        import myleague_73
        myleague_73._season_file=lambda:Path(tmp)/'selection.json'
        return tactics.handle(req)
    if req.get('rc30tac')=='results':return tactics._matchday(state,req)
    if req.get('rc30tac'):
        import json
        return json.loads(json.dumps(tactics.handle(req)))
    return tuning.handle(req)

with tempfile.TemporaryDirectory() as tmp, sync_playwright() as pw:
    tuning.CFG=Path(tmp)/'test.json'
    tactics.CFG=Path(tmp)/'teams.json'
    errors=[]
    browser=pw.chromium.launch(executable_path=os.getenv('CHROMIUM'))
    def open_tab(script):
        page=browser.new_page(viewport={'width':360,'height':740},has_touch=True)
        page.set_default_timeout(10000)
        page.on('pageerror',lambda e:errors.append(str(e)))
        page.set_content('<div id="home"><div class="quick-grid"></div></div>')
        page.expose_function('bridge',bridge)
        page.evaluate("""() => {
          window.LauncherApi={};window.RC30Dialog={ask:async()=>true};
          window.EditorUI={U:{api:(_,req)=>window.bridge(req)}};
        }""")
        page.add_script_tag(path=str(launcher/('rc30-'+script+'.js')))
        return page
    page=open_tab('tune')
    def tap(text):page.get_by_text(text,exact=True).first.tap()
    page.evaluate('RC30Tune.open()')
    tap('Full-power shots')

    tap('Stage full-bar speeds')
    page.locator('.u-bar .p').tap()
    page.get_by_text('Saved. Check the next match.').first.wait_for()
    vals=tuning.config()['raw']
    assert sum(map(len,vals.values()))==12,vals
    cat=next(t for t in tuning.catalogue() if t['key']=='shoot')
    for f in cat['fields']:
        if 'powerfullShootGageMax' in f[1]:
            assert abs(vals[cat['vt']][str(f[0])]-f[3]*1.05)<.0001
    tap('Restore selected full-bar speeds')
    page.locator('.u-bar .p').tap()
    page.get_by_text('Saved. Check the next match.').first.wait_for()
    assert not tuning.config()['raw']
    page.locator(".u-x").first.tap()
    for mode,tag in [('Power','powerfull'),('Finesse','control'),('Normal','normal')]:
        tap('Full-power shots')
        tap(mode)
        keys=page.locator('.u-body input[type="number"]').evaluate_all('xs=>xs.map(x=>x.getAttribute("aria-label"))')
        print(mode,keys)
        assert 'nonSpinRate' in keys and 'topSpinChangeSpeed' in keys
        if tag!='powerfull':assert tag+'_dy.gageMax' in keys
        tap('Rated 99')
        tap('Stage full-bar speeds')
        page.locator('.u-bar .p').tap()
        page.get_by_text('Saved. Check the next match.').first.wait_for()
        vals=tuning.config()['raw']
        assert sum(map(len,vals.values()))==6,vals
        for f in cat['fields']:
            if tag+'ShootGageMax99' in f[1]:
                assert abs(vals[cat['vt']][str(f[0])]-f[3]*1.05)<.0001
        tap('Restore selected full-bar speeds')
        page.locator('.u-bar .p').tap()
        page.get_by_text('Saved. Check the next match.').first.wait_for()
        assert not tuning.config()['raw']
        page.locator(".u-x").first.tap()
    page.close()
    page=open_tab('squad')
    for label,control in [('Player Model','input[type=range]:not([aria-label="Scene timeline"])'),('Animation','select[aria-label]:not([aria-label^="Reference"]):not([aria-label="Edit field"])')]:
        page.evaluate("RC30Squad.player({team:{id:8},comp:113,name:'Test',role:0,id:8574,teams:[]})")
        tap(label)
        page.locator('#rsq canvas').wait_for()
        assert page.locator('#rsq '+control).count()==(11 if label.startswith('Player') else 8)
        tap('Rotate')
        if label.startswith('Animation'):
            for k,expected in [('56','Free kick'),('51','Dribble'),('57','Penalty'),('58','Corner'),('54','Run')]:
                page.locator(f'#rsq [data-setting="{k}"]').tap()
                assert page.get_by_label('Reference action').input_value()==expected
                active=page.locator('#rsq '+control+':visible')
                assert active.count()==1
                canvas=page.locator('#rsq canvas').bounding_box()
                rect=active.bounding_box()
                assert rect['y']>=canvas['y']+canvas['height'] and rect['x']>=0 and rect['x']+rect['width']<=361
            tap('Restore opening values')
            assert page.locator('#rsq [data-setting="54"]').get_attribute('aria-pressed')=='true'
            assert page.get_by_label('Reference action').input_value()=='Run'
        if label.startswith('Animation'):tap('Pause')
        else:
            assert page.locator('#rsq [data-setting]').count()==11
            page.locator('#rsq [data-setting="arm_length"]').tap()
            tap('Full body')
    page.close()
    page=open_tab('tactics')
    page.evaluate('void RC30Teams.open()')
    tap('My League · New season')
    pick=page.get_by_label('New season team')
    pick.wait_for()
    assert pick.locator('option').count()==20
    tap('Y17 Champion League')
    pick.select_option('327')
    tap('Use for next season')
    page.get_by_text('Next season · Y17 Champion League · Napoli',exact=True).wait_for()
    tap('Clear selection')
    page.get_by_text('No selection · Use in-game choice',exact=True).wait_for()
    tap('‹ Teams')
    tap('Match results · Current season')
    page.locator('#tac select').first.select_option('1')
    page.get_by_text('1 – 1',exact=True).first.wait_for()
    tap('Season · Goals')
    assert not errors,errors
    print('Full bar +5% save, body & motion preview, match history and leaders passed')
    browser.close()
