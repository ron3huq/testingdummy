"""Map the three supplied layouts to mobile UVs and resolve WC kit pairs.

The gallery uses stable folder numbers. In My League, 18 teams select their
original national pair, independently of the preview or old virtual slots.
"""

from pathlib import Path
import hashlib, json, tempfile, zipfile
import numpy as np
from PIL import Image
import texture2ddecoder
from printing import DIRECT

FILES = Path(__file__).with_name("kits")
ART = {
    (6, "home"): (
        "portugal.png",
        "4f3e75870ae03a4be3161e3446d67e10312086efa220d940179c87d43de5458f",
    ),
    (8, "home"): (
        "france.jpg",
        "90f1c2242a5d080cf6af974653cc8edde1a7da25ebe57e7197d01779796f2800",
    ),
    (8, "away"): (
        "france-away.webp",
        "7bc508b4c84e68a9c918e74fb14ac3d6b444a7e061ff5895c7774cf9fb30a234",
    ),
}
# Top, legs, socks, sleeves, trim, shirt ink, shorts ink.
COLORS = {
    (6, "home"): "c52427 c52427 00815b c4242b 00815b e7c362 e7c362",
    (8, "home"): "202e47 ffffff cb1617 202e47 153b78 ffffff 17253c",
    (8, "away"): "fcfcfc 192b44 fcfcfc fcfcfc 192b44 192b44 ffffff",
}


def style(palette, source):
    return dict(
        zip(
            ("body", "shorts", "socks", "sleeves", "trim", "numbers", "leg_numbers"),
            ["#" + s for s in palette.split()],
            strict=True,
        ),
        source=source,
    )


def routes(records):
    result = {}
    for key, rec in records.items():
        native = rec["row"]["competition"] == 113 and int(key) not in (6, 8)
        result[key] = dict(rec, kit=int(key)) if native else rec
    assert sum(int(k) == r["kit"] for k, r in result.items()) == 18
    return result


def supplied(key, target):
    """Sample each UV island separately. Never project the full square on the chest."""
    name, sha = ART[key]
    src = FILES / name
    assert hashlib.sha256(src.read_bytes()).hexdigest() == sha
    opts = style(COLORS[key], "Supplied · " + name)
    im = Image.open(src).convert("RGBA")
    assert im.size == ((300, 300) if key[1] == "away" else (509, 510))
    arr = np.asarray(im, dtype=int)
    # The JPEG carries a green matte outside the panels. The PNG has
    # transparent gutters and a red mark between (not on) the two legs.
    if name == "france.jpg":
        # Sample blue/white shirt pixels only above the sock band.
        y, x = np.indices(arr.shape[:2])
        matte = (arr[:, :, 1] > arr[:, :, 0] + 6) & (arr[:, :, 1] > arr[:, :, 2] + 4)
        arr[:, :, 3][
            matte
            | ((y < 270) & (arr[:, :, 2] < arr[:, :, 0] + 7) & (arr[:, :, 0] < 105))
        ] = 0
    if name == "france-away.webp":
        # The white matte in the gap between the two shorts legs should
        # never appear as a sliver along the waistband in the mobile mesh.
        y, x = np.indices(arr.shape[:2])
        arr[:, :, 3][
            (y >= 226) & (arr[:, :, 0] > 135) & ((y < 246) | ((x > 103) & (x < 197)))
        ] = 0
    if name == "portugal.png":
        # The semitransparent background lives outside the opaque UV islands.
        arr[:, :, 3][arr[:, :, 3] < 245] = 0
    im = Image.fromarray(arr.astype("uint8"))

    def put(box, dest, field, turn=0):
        l, t, r, b = box
        a = im.crop(
            (
                round(l * im.width / 509),
                round(t * im.height / 510),
                round(r * im.width / 509),
                round(b * im.height / 510),
            )
        )
        if turn:
            a = a.rotate(turn, expand=True)
        x, y, w, h = dest
        backing = Image.new("RGB", a.size, opts[field])
        backing.paste(a, (0, 0), a)
        target.paste(backing.resize((w, h), Image.Resampling.LANCZOS), (x, y))

    # The printed front panel flares below the arms. Keep the crest and
    # manufacturer at the game chest line and allow space for number decals.
    target.paste(opts["body"], (0, 0, 1024, 1024))
    put((184, 0, 329, 178), (374, 12, 276, 471), "body")
    put((167, 181, 344, 377), (356, 480, 312, 465), "body")
    # Local shoulder seam and collar tape. The tricolour crosses the neckline.
    if key[0] == 8:
        put((249, 159, 261, 181), (502, 422, 20, 60), "body")
    for right in (False, True):
        put(
            (355, 3, 509, 124) if right else (0, 3, 158, 124),
            (676 if right else 0, 65, 348, 280),
            "sleeves",
        )
        put(
            (336, 119, 437, 269) if right else (73, 119, 174, 269),
            (645 if right else 246, 345, 133, 259),
            "sleeves",
        )
        # Both source legs point down. On mobile they point away from centre.
        put(
            (288, 385, 509, 510) if right else (0, 385, 222, 510),
            (694 if right else 0, 605, 330, 399),
            "shorts",
            90 if right else -90,
        )
        # Sock tops point towards the outside of the source atlas. On
        # SK_001a01 the front calf occupies x≈57 rather than the centre.
        x = 800 if right else 0
        target.paste(opts["socks"], (x, 355, x + 224, 605))
        put(
            (355, 305, 492, 376) if right else (15, 305, 155, 376),
            (x, 355, 120, 250),
            "socks",
            -90 if right else 90,
        )
        put(
            (355, 272, 492, 306) if right else (15, 272, 155, 306),
            (x + 120, 355, 104, 250),
            "socks",
            -90 if right else 90,
        )
    return opts


def decode(blob):
    import rc30_kits as K

    info = K._tex_info(blob)
    a = info["off"]
    fn = {
        "PF_ETC2_RGB": texture2ddecoder.decode_etc2,
        "PF_ETC2_RGBA": texture2ddecoder.decode_etc2a8,
    }[info["fmt"]]
    size = info["w"], info["h"]
    pixels = fn(blob[a : a + info["size"]], *size)
    return Image.frombytes("RGBA", size, pixels, "raw", "BGRA")


def collect(toc, blobs, group):
    files = {Path(n).name: v for n, v in toc.files.items()}
    from printing import SUBSTITUTE

    for tid in DIRECT | SUBSTITUTE.keys():
        if tid in (6, 8):
            continue
        for slot in (0, 1):
            if group == "0101":
                if tid not in DIRECT:
                    continue
                name = f"T_u{tid:04d}p{1+slot}_Uni_D.uasset"
            else:
                tag = "r" if tid in DIRECT else "f"
                name = f"uni{tid*16384+slot}_full_{tag}.uasset"
            blobs[name] = toc.read(files[name])


def color(v):
    return bytes(
        np.clip(np.median(v.reshape(-1, v.shape[-1])[:, :3], axis=0), 0, 255).astype(
            "uint8"
        )
    ).hex()


def direct(tid, n, blobs):
    prefix = f"T_u{tid:04d}p{n}_"
    tex = decode(blobs[prefix + "Uni_D.uasset"]).convert("RGB")
    assert tex.size == (1024, 1024)
    arr = np.asarray(tex)
    palette = [
        color(arr[y - 6 : y + 7, x - 6 : x + 7])
        for x, y in [(512, 722), (152, 856), (110, 502), (282, 533), (512, 502)]
    ]
    for label in ["FontBack", "FontLeg"]:
        ink = np.asarray(decode(blobs[prefix + label + "_D.uasset"]))
        palette.append(color(ink[ink[:, :, 3] > 210]))
    return tex, style(" ".join(palette), "Resource v9 · " + prefix[2:] + "Uni_D")


def sample(menu):
    # Generic (_f) outfits are rendered by the game. Only the browser and
    # legacy virtual slots use this proxy. Never bake the thumbnail's '10'.
    raw = np.asarray(menu.convert("RGB"))

    def patch(x, y, w, h):
        return color(raw[y : y + h, x : x + w])

    body, shorts, socks = (
        patch(42, 85, 44, 41),
        patch(31, 159, 19, 34),
        patch(24, 250, 15, 23),
    )

    def contrast(x, y, w, h, base):
        px = raw[y : y + h, x : x + w].reshape(-1, 3)
        dist = np.linalg.norm(px - np.array(list(bytes.fromhex(base))), axis=1)
        return color(px[dist >= np.percentile(dist, 88)])

    opts = style(
        " ".join(
            [
                body,
                shorts,
                socks,
                patch(22, 48, 8, 18),
                patch(54, 30, 17, 4),
                contrast(49, 59, 27, 17, body),
                contrast(85, 179, 15, 17, shorts),
            ]
        ),
        "Resource v9 · menu reference (3D approximation)",
    )
    out = Image.new("RGB", (1024, 1024), opts["sleeves"])

    def area(box, dst):
        x, y, w, h = dst
        out.paste(
            menu.crop(box).convert("RGB").resize((w, h), Image.Resampling.BICUBIC),
            (x, y),
        )

    # Texture bands below the menu decals. Use the flag from the same thumbnail.
    area((34, 82, 94, 148), (378, 488, 268, 449))
    area((34, 82, 94, 148), (378, 10, 268, 465))
    area((75, 47, 89, 57), (558, 556, 46, 34))
    area((49, 27, 79, 36), (453, 474, 118, 46))
    for x in (0, 694):
        area((29, 163, 50, 206), (x, 605, 330, 399))
        area((26, 229, 36, 300), (800 if x else 0, 355, 224, 250))
    return out, opts


def prepare(apk, blobs, records, folder):
    import rc30_cpk

    with zipfile.ZipFile(apk) as z, tempfile.TemporaryDirectory() as tmp:
        _, entries, _ = rc30_cpk.read(z.extract("assets/dt200_mobile_all.cpk", tmp))
        paths = {e["name"] for e in entries if e["size"] > 0}
    total = 0
    for key, rec in records.items():
        if rec["row"]["competition"] != 113:
            continue
        tid = int(key)
        for slot, side in enumerate(("home", "away")):
            base = folder / str(rec["kit"]) / side
            png, meta = base.with_suffix(".png"), base.with_suffix(".json")
            if (tid, side) in ART:
                tex = Image.new("RGB", (1024, 1024))
                opts = supplied((tid, side), tex)
                # The captain armband has a separate patch of UV space.
                with Image.open(png) as old:
                    tex.paste(old.crop((0, 0, 256, 63)), (0, 0))
            elif tid == 6:
                opts = dict(
                    json.loads(meta.read_text()), source="Portugal · reconstructed away"
                )
                tex = Image.open(png).convert("RGB")
            else:
                tag = "r" if tid in DIRECT else "f"
                suffix = ("1st", "2nd")[slot] + ("_realUni" if tag == "r" else "")
                route = f"common/etc/uniform/team/{tid}/{tid}_DEF_{suffix}.bin"
                assert route in paths, route
                uid = tid * 16384 + slot
                menu = decode(blobs[f"uni{uid}_full_{tag}.uasset"])
                assert menu.size == (128, 512)
                menu.crop((0, 0, 128, 324)).save(
                    base.with_suffix(".webp"), lossless=True
                )
                tex, opts = direct(tid, slot + 1, blobs) if tag == "r" else sample(menu)
                opts.update(native=uid, definition=route, menu=tag)
                total += 1
            tex.save(png)
            meta.write_text(json.dumps(opts, ensure_ascii=False))
    assert total == 36
    print("36 native WC kit slots, 3 supplied layouts, 1 retained Portugal away")
