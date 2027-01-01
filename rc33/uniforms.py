"""Build uniforms, including the two menu thumbnails for the actual virtual team ID."""

from pathlib import Path
import sys, json
import etcpak
import numpy as np
from PIL import Image
from kits import designs

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kitbuilder"))
import kitbuild

assets, kits = map(lambda arg: Path(arg).resolve(), sys.argv[1:])
gw, K, CPK = kitbuild.setup(assets)
# The standard builder normally renames textures using 6001.., but the
# thumbnail UID is team_id * 16384 + slot. Keep all four lookups consistent.
kitbuild.KEY_BASE = 5151
expected = set(range(5151, 5151 + len(designs)))
assert {int(p.name) for p in kits.iterdir() if p.is_dir()} == expected
original = K.texture
masks = np.load(kits.parent / "printing.npz", allow_pickle=False)
images = {
    kitbuild.b64(p): (p, json.loads(p.with_suffix(".json").read_text()))
    for p in kits.glob("*/*.png")
}
assert len(images) == 48
font = K._sized_font


def themed(req):
    path, opts = images[req["front"]]
    tex, cols, auto = original(dict(req, **opts))

    # The slot's own shorts can be white below a dark jersey.
    def mark(data, face, rgb, scale, hide=False):
        if face == "FontLeg":
            rgb = K._hex(opts["leg_numbers"], rgb)
        key = f"{path.parent.name}_{path.stem}_{face}"
        if not hide and key in masks:
            info = K._tex_info(data)
            alpha = masks[key]
            assert alpha.shape == (info["h"], info["w"])
            texture = Image.new("RGBA", (info["w"], info["h"]), "white")
            texture.putalpha(Image.fromarray(alpha))
            return K._recolour_font(K._tex_replace(data, K._encode(texture, True)), rgb)
        return font(data, face, rgb, scale, hide)

    K._sized_font = mark
    return tex, cols, auto


K.texture = themed


def encode(img, alpha):
    impl = etcpak.compress_etc2_rgba if alpha else etcpak.compress_etc2_rgb
    return impl(img.convert("RGBA").tobytes(), *img.size)


K._encode = encode
kitbuild.build(assets, kits)

# Verify the final containers, not the input drawings.
import numpy as np
import texture2ddecoder
from PIL import Image
from rc30_iostore import Toc
from kits import SHIRT_LOGO, LEG_LOGO
from zlib import decompress

live = gw / "livedata"
toc = Toc(str(live / "pc9303_mobile_and.utoc"))
entries = {name.rsplit("/", 1)[-1]: index for name, index in toc.files.items()}
_, files, raw = CPK.read(str(live / "dt870_mobile_and.cpk"))
bins = {r["name"].split("/")[-1]: r for r in files}


def payload(name):
    data = toc.read(entries[name])
    info = K._tex_info(data)
    return data[info["off"] : info["off"] + info["size"]]


for team in sorted(expected):
    for slot, side in enumerate(("home", "away")):
        stem = kits / str(team) / side
        style = json.loads(stem.with_suffix(".json").read_text())
        prefix = "u%04dp%d" % (team, 1 + slot)
        uid = team * 16384 + slot
        assert all(
            "uni%d%s.uasset" % (uid, end) in entries for end in ("_r", "_full_r")
        )
        r = bins["%d_DEF_%s_realUni.bin" % (team, ("1st", "2nd")[slot])]
        entry = decompress(raw[r["off"] + 16 : r["off"] + r["size"]])
        assert prefix.encode() in entry, (prefix, "kit link")
        for j, key in enumerate(["body", "trim", "shorts", "socks", "sleeves"]):
            assert entry[4 + 3 * j : 7 + 3 * j] == bytes.fromhex(style[key][1:]), (
                prefix,
                key,
            )
        for face in ("FontName", "FontChest", "FontBack", "FontLeg"):
            pixels = payload("T_%s_%s_D.uasset" % (prefix, face))
            ink = style["leg_numbers" if face == "FontLeg" else "numbers"]
            assert pixels[8:16] == K._solid_block(K._hex(ink, None)), (prefix, face)
            if team <= 5170:
                ref = masks[f"{team}_{side}_{face}"]
                h, w = ref.shape
                rgba = texture2ddecoder.decode_etc2a8(pixels, w, h)
                a = (
                    np.frombuffer(rgba, dtype="u1")
                    .reshape(h, w, 4)[:, :, 3]
                    .astype(float)
                )
                assert np.mean(abs(a - ref)) < 6 and np.max(a) > 220, (team, side, face)
        rgb = texture2ddecoder.decode_etc2(
            payload("T_%s_Uni_D.uasset" % prefix), 1024, 1024
        )
        decoded = np.array(
            Image.frombytes("RGBA", (1024, 1024), rgb, "raw", "BGRA").convert("RGB"),
            dtype=float,
        )
        expected_image = np.array(Image.open(stem.with_suffix(".png")), dtype=float)
        for x, y in [
            (129, 511),
            (906, 511),
            (150, 867),
            (858, 866),
            SHIRT_LOGO,
            LEG_LOGO,
            (512, 693),
        ]:
            window = np.s_[y - 22 : y + 22, x - 22 : x + 22]
            err = np.mean(np.abs(decoded[window] - expected_image[window]))
            assert err < 23, (prefix, x, y, err)
        # Striped stock outfits and submitted artwork are deliberately
        # non-uniform. Compare every decoded area with its source texture.
        if "source" in style:
            assert np.mean(abs(decoded-expected_image)) < 8, prefix
            continue
        for x, y, key in [
            (110, 502, "socks"),
            (915, 502, "socks"),
            (151, 856, "shorts"),
            (855, 856, "shorts"),
        ]:
            assert max(abs(decoded[y, x] - K._hex(style[key], None))) < 19, (
                prefix,
                key,
            )
print(
    "48 kits: verified kit links, menu IDs, five colors, fonts, chest, socks and both legs"
)
