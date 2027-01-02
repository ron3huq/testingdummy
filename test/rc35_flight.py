"""Touch tests at 360px with the shipped launcher JS and Python handlers."""

from pathlib import Path
from playwright.sync_api import sync_playwright
import os, sys, tempfile

launcher = Path(sys.argv[1]).resolve()
sys.path.insert(0, str(launcher.parent / "gateway-release/work/tools"))
import rc30_tune as tuning

with tempfile.TemporaryDirectory() as tmp, sync_playwright() as pw:
    tuning.CFG = Path(tmp) / "test.json"
    bridge = tuning.handle
    errors = []
    browser = pw.chromium.launch(executable_path=os.getenv("CHROMIUM"))

    def open_tab(script):
        page = browser.new_page(viewport={"width": 360, "height": 740}, has_touch=True)
        page.set_default_timeout(10000)
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.set_content('<div id="home"><div class="quick-grid"></div></div>')
        page.expose_function("bridge", bridge)
        page.evaluate("""() => {
          window.LauncherApi={};window.RC30Dialog={ask:async()=>true};
          window.EditorUI={U:{api:(_,req)=>window.bridge(req)}};
        }""")
        page.add_script_tag(path=str(launcher / ("rc30-" + script + ".js")))
        return page

    page = open_tab("tune")

    def tap(text):
        page.get_by_text(text, exact=True).first.tap()

    page.evaluate("RC30Tune.open()")
    tap("Full-power shots")

    tap("Normal")
    edits = [
        ("Edit speed samples", "normalShootGageMax99[5]"),
        ("Launch height", "normal_dy.gageMax"),
        ("Knuckle shot", "nonSpinRate"),
        ("Dipping shot", "topSpinDownDecRate"),
        ("Spin and bend", "magnusRate"),
    ]
    expected = {}
    for title, field in edits:
        page.locator("summary").filter(has_text=title).first.tap()
        if "samples" in title:
            box = page.get_by_label("Shot sample")
            for i in range(12):
                box.select_option(str(i))
                for level in ("Min", "Mid", "Max"):
                    k = f"normalShootGage{level}{40 if i<6 else 99}[{i%6}]"
                    assert page.get_by_label(k, exact=True).is_visible(), k
        inp = page.get_by_label(field, exact=True)
        val = float(inp.input_value())
        assert val > 0, (field, val)
        inp.fill(str(round(val * 1.03, 6)))
        inp.press("Tab")
        expected[field] = float(inp.input_value())
        assert expected[field] != val, (field, val, expected[field])
    page.locator(".u-bar .p").tap()
    page.get_by_text("Saved. Check the next match.").first.wait_for()
    vals = tuning.config()["raw"]
    assert sum(map(len, vals.values())) == 5, vals
    for t in tuning.catalogue():
        for f in t["fields"]:
            if f[1] in expected:
                assert abs(vals[t["vt"]][str(f[0])] - expected.pop(f[1])) < 1e-5
    assert not expected and not errors, (expected, errors)
    assert not errors
    print(
        "12 samples x 3, launch, knuckle, dipping, bend: edited and verified persisted values"
    )
    page.close()
    tuning.CFG=Path(tmp)/"preset.json"
    page=open_tab("tune")
    page.evaluate("RC30Tune.open()")
    tap("Full-power shots")
    tap("Cross & finesse · All players")
    tap("Stage curved crosses")
    tap("Stage fast finesse")
    page.locator(".u-bar .p").tap()
    page.get_by_text("Saved. Check the next match.").first.wait_for()
    cfg=tuning.config()["raw"]
    groups={t["key"]:t["vt"] for t in tuning.catalogue()}
    assert set(cfg)=={groups["shoot"],groups["cross"]}
    assert cfg[groups["shoot"]]["176"]==14 and abs(cfg[groups["cross"]]["88"]-4.8)<.001
    print('Shared flight profile saved',[(k,len(v)) for k,v in cfg.items()])
    page.close()
    page=open_tab("tune")
    page.evaluate("RC30Tune.open()")
    tap("Full-power shots")
    tap("Cross & finesse · All players")
    tap("Restore crosses")
    tap("Restore finesse")
    page.locator(".u-bar .p").tap()
    page.get_by_text("Saved. Check the next match.").first.wait_for()
    assert not tuning.config()["raw"] and not errors
    print('Shared profile restore passed')
    browser.close()
