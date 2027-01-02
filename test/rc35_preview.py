"""Check the WebGL renderer against the motion packets in a built Android launcher.

python3 -B test/rc35_preview.py /path/to/output/payload/assets/launcher
"""

import os
from pathlib import Path
import sys
from playwright.sync_api import sync_playwright


def check(src):
    sys.path.insert(0, str(src.parent / "gateway-release/work/tools"))
    import player_model

    with sync_playwright() as pw:
        browser = pw.chromium.launch(
            executable_path=os.getenv("CHROMIUM"), args=["--enable-unsafe-swiftshader"]
        )
        page = browser.new_page()
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.set_content("<body></body>")
        page.add_script_tag(path=src / "rc34-poses.js")
        page.add_script_tag(path=src / "rc35-model.js")
        sizes = page.evaluate(
            """async card=>{
          const data=RC35Data;
          const view=await RC35View(data,true,card);
          const goals=Object.keys(RC34Tracks);
          const actions=Object.values(data.moves).flat().map(([k])=>k);
          const all=new Set([...goals,...actions]);
          const got=new Set();
          const ink=document.createElement("canvas");
          ink.width=90;ink.height=72;
          const c=ink.getContext("2d",{willReadFrequently:true});
          const counts=Object.values(RC34Links).map(f=>Object.values(f).filter(x=>x.clips.length).length);
          for(const [key,record] of Object.entries(RC34Links))
            for(const [id,item] of Object.entries(record)){
              if(!item.clips.length && !(key==="59" && id==="128"))throw Error("Unexpected gap "+key+":"+id);
              for(const k of item.clips)if(!RC34Tracks[k])throw Error("Unlinked "+k);
            }
          window.RC35Load=(block,rows)=>{
            for(const [code,raw] of Object.entries(rows)){
              if(!all.has(code))continue;
              if(block!==data.index[code]||got.has(code))throw Error("Packet mismatch "+code);
              for(const t of [0,.25,.75,1]){
                view.draw(raw,t,.19,1.05,110);
                if(!view.joints().flat().every(Number.isFinite))throw Error("Invalid joint "+code+" @ "+t);
              }
              const canvas=view.draw(raw,.42,.19,1.05,110);
              if(!view.joints().flat().every(Number.isFinite))throw Error("Invalid joint "+code);
              c.clearRect(0,0,90,72);c.drawImage(canvas,0,0,90,72);
              const rgba=c.getImageData(0,0,90,72).data;
              let covered=0;
              for(let i=3;i<rgba.length;i+=4)if(rgba[i]>32)covered++;
              if(covered<35)throw Error("Blank or outside view "+code);
              got.add(code);
            }
          };
          window.remaining=()=>[...all].filter(key=>!got.has(key));
          return {counts,goals:goals.length,actions:actions.length,
            packets:[...new Set([...all].map(k=>data.index[k]))]};
        }""",
            player_model.baseline("4522"),
        )
        assert sizes["counts"] == [284, 31], sizes["counts"]
        assert (sizes["goals"], sizes["actions"]) == (447, 151)
        for idx in sizes["packets"]:
            page.add_script_tag(path=src / f"rc35-rig-{idx}.js")
            assert not errors, errors
        missing = page.evaluate("remaining()")
        assert not missing and not errors, (missing, errors)
        print("WebGL frame checks passed for 447 celebration and 151 action references")
        browser.close()


if __name__ == "__main__":
    check(Path(sys.argv[1]).resolve())
