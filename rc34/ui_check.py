"""Touch smoke tests for the shipped launcher on a simulated app origin, with a fake card."""
import os
from pathlib import Path
import shutil
import sys
import tempfile

from playwright.sync_api import sync_playwright

launcher=Path(sys.argv[1]).resolve()
sys.path.insert(0,str(launcher.parent/'gateway-release/work/tools'))
import transfer_native_data

choices=transfer_native_data.celebrations()
assert [len(choices[k]) for k in ('59','60')]==[286,32]
card={'59':6,'60':0}
saves=[]

def request(msg):
    if msg.get('rc30ed')=='studio':
        return dict(baseline={},values={},fields=[])
    if msg.get('rc30ed')!='call':
        raise ValueError('Unexpected operation')
    req=msg['req']
    if msg['action'].startswith('ui78_'):
        assert req.get('id')=='8574' and req.get('serial')==3
        if msg['action']=='ui78_appearance_get':
            return dict(card,choices=choices)
        assert msg['action']=='ui78_appearance_apply'
        saves.append(req['values'])
        card.update(req['values'])
        return {'saved':True}
    if msg['action']=='ui712_transfer_player_get':
        return dict(player_id=8574,competition=113,values={'celebrations':card},
                    celebration_choices=choices if req.get('section')=='celebrations' else {})
    assert msg['action']=='ui712_transfer_player_apply'
    delta=req['values']['celebrations']
    saves.append(delta)
    card.update(delta)
    return {}


with tempfile.TemporaryDirectory() as tmp,sync_playwright() as pw:
    root=Path(tmp)
    for file in ('rc30-squad.js','rc34-poses.js'):
        shutil.copyfile(launcher/file,root/file)
    for path in launcher.glob("rc35-*.js"):
        shutil.copyfile(path,root/path.name)
    pagefile=root/'index.html'
    pagefile.write_text("""<!doctype html><meta charset=utf-8><style>
    :root{--bg:#0e1014;--text:#f5f5f5;--muted:#b7bac3;--line:#36383d;--line2:#444;--disp:sans-serif;--red:#ce183b}
    *{box-sizing:border-box}button,input,select{background:#272735;color:white;border:1px solid #424451;border-radius:9px;padding:8px}
    </style><div id="home"><div class="quick-grid"></div></div><script>
    window.LauncherApi={};window.RC30Dialog={ask:async()=>true};
    window.EditorUI={U:{api:(_,req)=>window.bridge(req)}};
    </script><script src="rc30-squad.js"></script>""")
    browser=pw.chromium.launch(executable_path=os.getenv('CHROMIUM'),args=['--enable-unsafe-swiftshader'])
    page=browser.new_page(viewport={'width':360,'height':740},has_touch=True)
    page.set_default_timeout(10000)
    errors=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.expose_function('bridge',request)
    page.route("https://launcher.test/*",lambda route:route.fulfill(path=root/route.request.url.split("/")[-1]))
    page.goto("https://launcher.test/index.html")
    def tap(text):
        page.get_by_text(text,exact=True).first.tap()
    def open_card():
        page.evaluate("RC30Squad.player({team:{id:8},comp:113,name:'Test',role:0,id:8574,teams:[]})")
        tap('Celebrations')
        page.wait_for_function("document.querySelectorAll('[aria-label=\"Preview scene\"] option').length===448")
    open_card()
    pick=page.get_by_label('Preview scene',exact=True)
    assert pick.input_value()=='0002'
    canvas=page.locator('#rsq canvas')
    page.wait_for_function("document.querySelector('#rsq canvas').dataset.model==='base'")
    tap('Pause')
    slider=page.get_by_label('Scene timeline')
    def seek(x):
        slider.fill(str(x))
        page.wait_for_timeout(100)
        return canvas.screenshot()
    assert seek(20)!=seek(620)
    if len(sys.argv)>2:
        page.screenshot(path=sys.argv[2])
    tap('Rotate')
    tap('1×')
    tap('Scene details')
    tap('Scene ›')
    chosen=pick.input_value()
    assert chosen!='0002' and not saves
    tap('Link preview')
    tap('Next ›')
    tap('‹ Previous')
    assert pick.input_value()==chosen
    tap('Unlink')
    assert pick.input_value()=='0002'
    # Exercise every track and its last frame, including lettered variants.
    page.evaluate("""()=>{
      const pick=document.querySelector('[aria-label="Preview scene"]'),range=document.querySelector('[aria-label="Scene timeline"]');
      for(const option of pick.options){
        if(!option.value)continue;pick.value=option.value;pick.onchange();range.value=1000;range.oninput();
        if(range.disabled||!window.RC34Tracks[option.value])throw Error(option.value);
      }
    }""")
    query=page.get_by_placeholder('Name, card ID or #code')
    tap('Find a player or ID')
    query.fill('#109')
    page.locator('.r-hits button').tap()
    assert pick.input_value()=='0279'
    tap('Find a player or ID')
    query.fill('#128')
    page.locator('.r-hits button').tap()
    assert not pick.input_value() and slider.is_disabled()
    tap('Find a player or ID')
    query.fill('#212')
    page.locator('.r-hits button').tap()
    assert pick.input_value()=='0460'
    page.wait_for_function("document.querySelector('#rsq canvas').dataset.track==='0460'")
    tap('Special #0')
    assert not pick.input_value()
    tap('Next ›')
    assert pick.input_value()=='0369' and not saves
    tap('Save celebrations')
    page.get_by_text('Saved and read back. Reopen before playing.').wait_for()
    assert saves==[{'59':212,'60':choices['60'][1]['id']}],saves
    open_card()
    assert pick.input_value()=='0460'
    page.evaluate("void RC30Squad.player({name:'Test',id:'8574',serial:3,ownedPreview:'celebrations'})")
    page.wait_for_function("document.querySelectorAll('[aria-label=\"Preview scene\"] option').length===448")
    tap('Find a player or ID')
    query.fill('#6')
    page.locator('.r-hits button').tap()
    tap('Save celebrations')
    page.get_by_text('Saved and read back. Reopen before playing.').wait_for()
    assert saves[-1]=={'59':6}
    tap('Done')
    page.locator('#rsq').wait_for(state='hidden')
    assert not errors,errors
    print('447 tracks loaded. Link, unlink, search, scene isolation, Goal + Special save and readback passed.')
    browser.close()
