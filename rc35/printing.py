"""One set of glyphs for the launcher and the four mobile print layers."""

import base64
import io
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
import texture2ddecoder

# V9 pc0103 has 11 of the 20 teams. These substitutes are only used
# for previews and old virtual IDs. Native matches use the actual kit IDs.
SUBSTITUTE = {44: 50, 40: 50, 53: 8, 11: 5, 15: 5, 57: 45, 32: 7, 55: 14, 46: 24}
DIRECT = {8, 24, 9, 5, 45, 49, 50, 7, 14, 6, 52}
LAYERS = {"FontBack": 1.0, "FontChest": 0.96, "FontLeg": 0.66, "FontName": 0.8}


def collect(toc, blobs):
    files = {Path(n).name: v for n, v in toc.files.items()}
    for team in DIRECT:
        for slot in [1, 2]:
            for face in LAYERS:
                name = f"T_u{team:04d}p{slot}_{face}_D.uasset"
                blobs[name] = toc.read(files[name])


def glyphs(a, face):
    import rc30_kits as K

    bounds = []
    for top, bottom in (
        [(0, 32), (32, 64)] if face == "FontName" else [(0, a.shape[0])]
    ):
        for left, right in K._runs(a[top:bottom].max(0)):
            hits = np.flatnonzero(a[top:bottom, left:right].max(1) > 16)
            bounds.append(
                (int(left), int(top + hits[0]), int(right), int(top + hits[-1] + 1))
            )
    assert len(bounds) == (27 if face == "FontName" else 10), (face, len(bounds))
    return bounds


def cut(data, face, tid):
    import rc30_kits as K

    info = K._tex_info(data)
    assert info["fmt"] == "PF_ETC2_RGBA"
    a = info["off"]
    size = info["w"], info["h"]
    rgba = texture2ddecoder.decode_etc2a8(data[a : a + info["size"]], *size)
    alpha = Image.frombytes("RGBA", size, rgba, "raw", "BGRA").getchannel("A")
    out = Image.new("L", size)
    for i, (x, y, r, b) in enumerate(glyphs(np.asarray(alpha), face)):
        width, height = r - x, b - y
        layer = alpha.crop((x, y, r, b))
        if tid == 6 and i == 7 and face != "FontName":
            # Straight bar, narrow diagonal and a clipped corner replacing
            # the pronounced wave of the later V9 Portugal digits.
            layer = Image.new("L", (240, 480))
            pen = ImageDraw.Draw(layer)
            pen.polygon(
                [
                    (0, 0),
                    (217, 0),
                    (240, 23),
                    (240, 67),
                    (89, 480),
                    (13, 480),
                    (164, 68),
                    (0, 68),
                ],
                fill=255,
            )
            pen.line([(14, 10), (210, 10), (229, 29)], fill=146, width=3)
        scale = LAYERS[face]
        # Work inside each mobile glyph cell. Lifting the whole alphabet
        # texture would feed the bottom row into the top row.
        w = max(1, round(width * scale))
        h = max(1, round(height * scale))
        top = (y + b - h) // 2
        if tid in (6, 8) and face in ("FontName", "FontBack"):
            # Only these two teams use custom WC match slots. Keep one
            # transparent texel at the top and retain the original cap height.
            first = (y // 32) * 32 if face == "FontName" else 0
            top -= min(max(0, top - first - 1), 3 if face == "FontName" else 6)
            assert first <= top and top + h <= first + (
                32 if face == "FontName" else size[1]
            )
        out.paste(
            layer.resize((w, h), Image.Resampling.LANCZOS), ((x + r - w) // 2, top)
        )
    return np.asarray(out)


def build(blobs, folder, records):
    out = {}
    arrays = {}
    for key, record in records.items():
        tid = int(key)
        if tid not in DIRECT | SUBSTITUTE.keys():
            continue
        source = SUBSTITUTE.get(tid, tid)
        out[key] = {}
        for i, side in enumerate(["home", "away"], 1):
            out[key][side] = {}
            for face in LAYERS:
                raw = blobs[f"T_u{source:04d}p{i}_{face}_D.uasset"]
                a = cut(raw, face, tid)
                arrays[f"{record['kit']}_{side}_{face}"] = a
                # White glyphs with transparency for the browser's source-in pass.
                if face in ("FontName", "FontBack"):
                    b = io.BytesIO()
                    im = Image.new("RGBA", (a.shape[1], a.shape[0]), "white")
                    im.putalpha(Image.fromarray(a))
                    im.save(b, "PNG")
                    out[key][side][face] = [
                        base64.b64encode(b.getvalue()).decode(),
                        glyphs(a, face),
                    ]
    assert len(arrays) == 160
    np.savez_compressed(folder / "printing.npz", **arrays)
    return out
