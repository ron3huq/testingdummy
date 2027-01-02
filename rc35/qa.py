"""Validate the animation catalogue and render a front/back comparison in the shipped gallery."""

from pathlib import Path
import base64, json, os, sys
from hashlib import sha256

from playwright.sync_api import sync_playwright

src = Path(sys.argv[1]).resolve()
sys.path.insert(0, str(src.parent / "gateway-release/work/tools"))
import player_model

out = Path(sys.argv[2])
if __name__ != "__main__":
    raise RuntimeError("Run as a script")
model = json.loads(
    (src / "rc35-model.js").read_text().split("window.RC35Data=")[-1].strip(";\n")
)
sizes = {
    key: frames + 1 for rows in model["library"].values() for key, frames, _ in rows
}
assert sizes["0460"] == 211 and len(sizes) == 2782 and sum(sizes.values()) == 961137
assert len(model["moves"]) == 27
for action, variants in model["moves"].items():
    assert variants and len({k for k, _ in variants}) == len(variants), action
    assert all(sizes[k] == n + 1 for k, n in variants), action
for key in sorted(set(model["index"].values())):
    js = (src / f"rc35-rig-{key}.js").read_text()
    rows = json.loads(js.split(",", 1)[1].removesuffix(");\n"))
    for code, raw in rows.items():
        assert model["index"][code] == key
        assert len(base64.b64decode(raw, validate=True)) == 291 * sizes.pop(code)
assert not sizes
print("2782 tracks, 961137 frames checked")

with sync_playwright() as pw:
    b = pw.chromium.launch(
        executable_path=os.getenv("CHROMIUM"), args=["--enable-unsafe-swiftshader"]
    )
    p = b.new_page()
    p.set_content('<body style="margin:0;background:#101519"></body>')
    p.add_script_tag(path=src / "rc35-model.js")
    idx = p.evaluate(
        "()=>{window.RC35Load=(i,s)=>window.tracks=s;return RC35Data.index[RC35Data.moves.Stand[0][0]]}"
    )
    p.add_script_tag(path=src / f"rc35-rig-{idx}.js")
    p.evaluate(
        """async card=>{
    const clip=tracks[RC35Data.moves.Stand[0][0]],portugal=await RC35View(RC35Data,true,card),neutral=await RC35View(RC35Data,false,{});
    window.render=async ([id,captain])=>{
    let v=id==="6"?portugal:neutral;
    const screen=document.createElement("canvas");screen.width=1200;screen.height=680;
    const c=screen.getContext('2d');
    const grad=c.createLinearGradient(0,0,0,680);
    grad.addColorStop(0,"#121923");grad.addColorStop(.7,"#304353");grad.addColorStop(.99,"#141c24");
    c.fillStyle=grad;c.fillRect(0,0,1200,680);
    c.fillStyle="#bfccd644";c.fillRect(600,20,1,645);
    c.textAlign='center';
    for(let side=0;side<2;side++){
      await v.dress(id,side?"away":"home",captain);
      c.font="bold 20px sans-serif";c.fillStyle="#efd19d";
      c.fillText(RC35Data.uniforms[id].team.toUpperCase()+"    /    "+(side?"AWAY":"HOME") ,300+600*side,44);
      c.font="14px sans-serif";c.fillStyle="#bdcede";
      c.fillText(RC35Data.uniforms[id][side?"away":"home"].source,300+600*side,68);
      for(let k=0;k<2;k++){
        const x=150+600*side+300*k;
        c.fillStyle="rgba(0,0,0,.25)";c.beginPath();c.ellipse(x,618,93,12,0,0,2*Math.PI);c.fill();
        const shot=v.draw(clip,.18,k?3.08:-.12,1.46,127);
        c.drawImage(shot,x-360,76);
      }
    }
    return screen.toDataURL().split(',')[1];
    };
 }""",
        player_model.baseline("4522"),
    )
    records = json.loads(
        (Path(__file__).resolve().parents[1] / "rc33/squads.json").read_text()
    )
    seen = set()
    for key, team in model["uniforms"].items():
        captain = records[key]["row"]["captain"]
        shirt = team["shirts"][captain]
        for side in ["home", "away"]:
            digest = sha256(
                base64.b64decode(team[side]["image"], validate=True)
            ).hexdigest()
            assert digest not in seen
            seen.add(digest)
        image = base64.b64decode(p.evaluate("args=>render(args)", [key, shirt]))
        assert len(image) > 70000
        (out / str(team["kit"]) / "model.png").write_bytes(image)
    assert len(seen) == 40
    print("40 distinct kit textures rendered from both sides")
    b.close()
