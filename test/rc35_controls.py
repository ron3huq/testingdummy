"""Touch smoke tests for the shipped launcher on a simulated app origin, with a fake card."""

import os
from pathlib import Path
import shutil
import sys
import tempfile

from playwright.sync_api import sync_playwright

launcher = Path(sys.argv[1]).resolve()
sys.path.insert(0, str(launcher.parent / "gateway-release/work/tools"))
import transfer_native_data

choices = transfer_native_data.celebrations()
assert [len(choices[k]) for k in ("59", "60")] == [286, 32]
card = {"59": 212, "60": 0}
saves = []


def request(msg):
    if msg.get("rc30ed") == "studio":
        if msg.get("mode")=="motion":
            return dict(baseline={},values={str(i):0 for i in range(51,59)},
                        fields=[dict(index=i,name="Field "+str(i),choices=[0,1]) for i in range(51,59)])
        return dict(baseline=dict(arm_length=7,leg_length=7),values={},fields=["arm_length","leg_length"])
    if msg.get("rc30ed") != "call":
        raise ValueError("Unexpected operation")
    req = msg["req"]
    if msg["action"].startswith("ui78_"):
        assert req.get("id") == "4522" and req.get("serial") == 3
        if msg["action"] == "ui78_appearance_get":
            return dict(card, choices=choices)
        assert msg["action"] == "ui78_appearance_apply"
        saves.append(req["values"])
        card.update(req["values"])
        return {"saved": True}
    if msg["action"] == "ui712_transfer_player_get":
        return dict(
            player_id=4522,
            competition=113,
            values={"celebrations": card},
            celebration_choices=choices if req.get("section") == "celebrations" else {},
        )
    assert msg["action"] == "ui712_transfer_player_apply"
    delta = req["values"]["celebrations"]
    saves.append(delta)
    card.update(delta)
    return {}


with tempfile.TemporaryDirectory() as tmp, sync_playwright() as pw:
    root = Path(tmp)
    for file in ("rc30-squad.js", "rc34-poses.js"):
        shutil.copyfile(launcher / file, root / file)
    for path in launcher.glob("rc35-*.js"):
        shutil.copyfile(path, root / path.name)
    pagefile = root / "index.html"
    pagefile.write_text("""<!doctype html><meta charset=utf-8><style>
    :root{--bg:#0e1014;--text:#f5f5f5;--muted:#b7bac3;--line:#36383d;--line2:#444;--disp:sans-serif;--red:#ce183b}
    *{box-sizing:border-box}button,input,select{background:#272735;color:white;border:1px solid #424451;border-radius:9px;padding:8px}
    </style><div id="home"><div class="quick-grid"></div></div><script>
    window.LauncherApi={};window.RC30Dialog={ask:async()=>true};
    window.EditorUI={U:{api:(_,req)=>window.bridge(req)}};
    </script><script src="rc30-squad.js"></script>""")
    browser = pw.chromium.launch(
        executable_path=os.getenv("CHROMIUM"), args=["--enable-unsafe-swiftshader"]
    )
    page = browser.new_page(viewport={"width": 360, "height": 740}, has_touch=True)
    page.set_default_timeout(10000)
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.expose_function("bridge", request)
    page.route(
        "https://launcher.test/*",
        lambda route: route.fulfill(path=root / route.request.url.split("/")[-1]),
    )
    page.goto("https://launcher.test/index.html")

    def tap(text):
        page.get_by_text(text, exact=True).first.tap()

    def player(label):
        page.evaluate(
            "RC30Squad.player({team:{id:6},comp:113,name:'Cristiano Ronaldo',role:12,id:4522,teams:[]})"
        )
        tap(label)
        page.wait_for_function(
            "document.querySelector('#rsq canvas')?.dataset.model==='4522'"
        )

    def wait_clip(key):
        page.wait_for_function(
            "id=>document.querySelector('#rsq canvas').dataset.track===id", arg=key
        )

    player("Player Model")
    body=page.locator("#rsq canvas")
    page.wait_for_timeout(200)
    front=body.screenshot()
    arm=page.locator('#rsq [data-setting="arm_length"]')
    assert arm.bounding_box()['x']+arm.bounding_box()['width']<=body.bounding_box()['x']
    arm.tap()
    page.wait_for_timeout(200)
    assert body.screenshot()!=front
    page.get_by_label("arm length",exact=True).fill("10")
    page.locator('#rsq [data-setting="leg_length"]').tap()
    tap("Full body")
    assert not saves
    print("Body split layout, focus, direct edit and full view passed")
    player("Celebrations")
    wait_clip("0460")
    assert page.get_by_label("Celebration ID").input_value() == "212"
    tap("Pause")
    page.get_by_label("Scene timeline").fill("624")
    page.wait_for_timeout(250)
    tap("Playback options")
    canvas = page.locator("#rsq canvas")

    def capture():
        page.wait_for_timeout(270)
        return canvas.screenshot()

    baseline = capture()
    tap("Back view")
    assert capture() != baseline
    tap("Front")
    baseline = capture()
    tap("Home")
    away = capture()
    assert baseline != away
    tap("Face")
    assert capture() != away
    tap("Full body")
    tap("+1f")
    assert capture() != away
    assert page.get_by_label("Reference kit").locator("option").count() == 20
    page.get_by_label("Reference kit").select_option("8")
    assert capture() != away
    assert not saves
    assert page.get_by_text("CR7 · Gesture studies",exact=True).count()==0
    tap("CR7 · Shirt off")
    wait_clip("CR7-RUNOUT")
    assert not page.get_by_text("Save celebrations",exact=True).is_visible()
    for value,target in [(0,0),(350,98),(550,154),(1000,280),(350,98)]:
        page.get_by_label("Scene timeline").fill(str(value))
        page.wait_for_function("n=>+document.querySelector('#rsq canvas').dataset.frame===n",arg=target)
        if value==350:
            frame_image=capture()
            if 'cloth' in locals():assert cloth==frame_image
            cloth=frame_image
    tap("Rotate")
    assert capture()!=cloth
    tap("Goal #212")
    wait_clip("0460")
    assert page.get_by_label("Celebration ID").input_value()=="212"
    assert page.get_by_text("Save celebrations",exact=True).is_visible()
    assert not saves
    print("CR7 start, pull, throw, finish, seek, rotate and card isolation passed")
    print("Card 4522, Goal 212, kit switching, zoom and frame step passed")
    page.evaluate("""()=>{
        const canvas=document.querySelector('#rsq canvas');
        window.flashes=[];
        new MutationObserver(()=>{if(canvas.dataset.model==='diagram')flashes.push(1)})
          .observe(canvas,{attributes:true,attributeFilter:['data-model']});
    }""")
    tap("Find a player or ID")
    page.get_by_placeholder("Name, card ID or #code").fill("#57")
    page.locator("#rsq .r-hits button").first.tap()
    wait_clip("0077")
    for _ in range(3):
        tap("Next ›")
    for _ in range(3):
        tap("‹ Previous")
    wait_clip("0077")
    assert page.evaluate("flashes.length")==0
    page.get_by_label("Scene timeline").fill("1000")
    page.wait_for_function("document.querySelector('#rsq canvas').dataset.frame==='200'")
    tap("Highlight")
    tap("Full scene")
    player("Animation")
    for k,name in [('56','Free kick'),('51','Dribble'),('57','Penalty'),('58','Corner'),('kick','Kick'),('54','Run')]:
        page.locator(f'#rsq [data-setting="{k}"]').tap()
        wait_clip(page.evaluate("n=>RC35Data.moves[n][0][0]",name))
        if k!='kick':
            page.get_by_label("Field "+k,exact=True).select_option("1")
            wait_clip(page.evaluate("n=>RC35Data.moves[n][0][0]",name))
    tap("Restore opening values")
    wait_clip(page.evaluate("RC35Data.moves.Run[0][0]"))
    print("Full 0077, field changes, clip routing and restore passed")
    tap("Playback options")
    actions = page.evaluate("Object.keys(RC35Data.moves)")
    assert len(actions) == 27
    for name in actions:
        page.get_by_label("Reference action").select_option(name)
        key = page.evaluate("n=>RC35Data.moves[n][0][0]", name)
        wait_clip(key)
        tap("Pause")
        assert len(capture()) > 4000
    tap("Animation library")
    search = page.get_by_placeholder("Search all clips")
    search.fill("goal celebrate 0460 sub2")
    page.locator(".r-hits button").first.tap()
    wait_clip("goal_celebrate_0460_sub2")
    assert not errors and not saves, (errors, saves)
    print("All 27 reference actions and secondary actors search passed")
    browser.close()
