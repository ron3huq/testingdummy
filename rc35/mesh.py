"""Build a lightweight preview rig from the supplied V9 mobile assets.

The V19.1 animation skeleton and each UE4 SkeletalMesh have different local
bone maps. Resolve by name. Secondary deformers follow their closest driving
joint, retaining hand and facial joints but omitting cloth physics and hair simulation.
"""

import base64
import io
import json
from pathlib import Path
import re
import struct as s
import sys
import tempfile
import zipfile

import numpy as np
from PIL import Image
from scipy.spatial.transform import Rotation
import texture2ddecoder

BONES = [
    "root_main",
    "hip",
    "sk_spine_01",
    "sk_spine_02",
    "sk_spine_03",
    "sk_cervicalspine_01",
    "sk_cervicalspine_02",
    "sk_head",
]
for side in ["l", "r"]:
    BONES.extend(
        [
            "sk_" + part + "_" + side
            for part in ("shoulder", "upperarm", "forearm", "hand")
        ]
    )
BONES.extend(["sk_root_hip", "dsk_hip"])
for side in ["l", "r"]:
    BONES.extend(["sk_" + part + "_" + side for part in ("thigh", "leg", "foot")])


for side in ("l", "r"):
    for finger in ("index", "middle", "ring", "pinky", "thumb"):
        for joint in (
            ("mata", "mcp", "pip") if finger == "thumb" else ("mcp", "pip", "dip")
        ):
            BONES.append(f"skh_{finger}_{joint}_{side}")
BONES.extend(
    [
        "skf_jaw",
        "skf.5",
        "skf_eyelid_t_l",
        "skf_eyelid_b_l",
        "skf_eyelid_t_r",
        "skf_eyelid_b_r",
        "skf_eye_l",
        "skf_eye_r",
        "skf.4",
        "skf_25_l",
        "skf_37_l",
        "skf_25_r",
        "skf_37_r",
    ]
)
assert len(BONES) == 67


def names(d):
    off, length = s.unpack_from("<II", d, 24)
    p = off
    result = []
    while p < off + length:
        size = s.unpack_from(">H", d, p)[0]
        p += 2
        result.append(d[p : p + size].decode())
        p += size
    assert p == off + length
    return result


def candidates(d):
    for m in re.finditer(rb"\x0c\x00\x00\x00", d):
        o = m.start()
        if o < 8 or o + 8 > len(d) or d[o - 8 : o] != d[o : o + 8]:
            continue
        n = s.unpack_from("<I", d, o + 4)[0]
        if 8 < n < 45000 and o + 8 + 12 * n < len(d):
            p = np.frombuffer(d, dtype="<f4", count=3 * n, offset=o + 8).reshape(n, 3)
            if (abs(p) < 500).all() and abs(p).max() > 2:
                yield o, n, p


def model(d):
    ns = names(d)
    root = d.find(s.pack("<IIII", 166, ns.index("root_main"), 0, 0xFFFFFFFF))
    bones = [s.unpack_from("<3i", d, root + 4 + i * 12) for i in range(166)]
    ref = np.frombuffer(d, dtype="<f4", count=1660, offset=root + 8 + 166 * 12).reshape(
        166, 10
    )
    ids = [ns[x[0]] + (f".{x[1]}" if x[1] else "") for x in bones]
    assert root > 0
    mat = []
    for i, b in enumerate(bones):
        B = np.eye(4)
        B[:3, :3] = Rotation.from_quat(ref[i, :4]).as_matrix()
        B[:3, 3] = ref[i, 4:7]
        mat.append((mat[b[2]] @ B) if i else B)
    mat = np.array(mat)
    o, n, p = next(candidates(d))
    ix = next(
        q
        for q in range(o - 20, 0, -2)
        if s.unpack_from("<I", d, q)[0] == (o - 12 - q) // 2
    )
    tri = np.frombuffer(
        d, dtype="<u2", count=(o - 12 - ix) // 2, offset=ix + 4
    ).reshape(-1, 3)
    k = o + 8 + 12 * n
    u = s.unpack_from("<H6I", d, k)
    t = k + 26
    v = t + 8 * n
    tangent = np.frombuffer(d, dtype="u1", count=n * 8, offset=t).reshape(n, 8)
    uv = (
        np.frombuffer(d, dtype="<f2", count=n * u[1] * 2, offset=v + 8)
        .reshape(n, u[1], 2)
        .astype("f")
    )
    v += 8 + n * u[1] * 4
    count = s.unpack_from("<I", d, v + 6)[0]
    assert 1 <= count <= 8
    weights = np.frombuffer(d, dtype="u1", count=n * 2 * count, offset=v + 30).reshape(
        n, 2, count
    )
    assert (weights[:, 1].sum(axis=1) == 255).all()
    start = d.rfind(s.pack("<I166H", 166, *range(166)), 0, ix) + 336
    sec = start + 33
    ws = np.zeros((n, 166))
    # Section bone lists follow the active bone table.
    ranges = []
    while True:
        m = s.unpack_from("<I", d, sec)[0]
        assert 0 < m <= 166, (sec, m)
        boneset = s.unpack_from(f"<{m}H", d, sec + 4)
        pa = sec + 4 + 2 * m
        off = s.unpack_from("<I", d, sec - 8)[0]
        length = s.unpack_from("<I", d, pa)[0]
        first, num = s.unpack_from("<II", d, sec - 25)
        vi = np.arange(off, off + length)
        assert length > 0 and off + length <= n and first + num * 3 <= tri.size
        for j in range(count):
            ws[vi, np.array(boneset)[weights[vi, 0, j]]] += weights[vi, 1, j] / 255
        ranges.append((off, length, first, num))
        if off + length == n:
            break
        sec = pa + 34 + 29
    assert np.allclose(ws.sum(1), 1)
    return p, tri, uv, ws, mat, ids, bones, ranges, tangent


def b64(data):
    return base64.b64encode(data).decode("ascii")


def make_texture(raw, width, height, alpha=False):
    size = width * height // (1 if alpha else 2)
    assert len(raw) >= size
    decoder = texture2ddecoder.decode_etc2a8 if alpha else texture2ddecoder.decode_etc2
    rgba = decoder(raw[:size], width, height)
    im = Image.frombytes("RGBA", (width, height), rgba, "raw", "BGRA")
    buf = io.BytesIO()
    im.save(buf, format="PNG")
    return b64(buf.getvalue())


def driver(name):
    if name in BONES:
        return BONES.index(name)
    side = name[-1]
    if side in ("l", "r"):
        for phrase, part in [
            ("knee", "leg"),
            ("thigh", "thigh"),
            ("toe", "foot"),
            ("foot", "foot"),
            ("deltoid", "upperarm"),
            ("upperarm", "upperarm"),
            ("forearm", "forearm"),
            ("elbow", "forearm"),
            ("hand", "hand"),
            ("skh_", "hand"),
        ]:
            if phrase in name:
                return BONES.index("sk_" + part + "_" + side)
    return None


def compile_model(data, part):
    pos, tri, uv, ws, mat, ids, bones, ranges, tangent = model(data)
    n = len(pos)
    assert tri.max() < n
    bind = mat[[ids.index(b) for b in BONES]]
    w = np.zeros((n, len(BONES)))
    for j in np.flatnonzero(ws.sum(axis=0)):
        k = j
        while driver(ids[k]) is None:
            k = bones[k][2]
            assert k >= 0
        w[:, driver(ids[k])] += ws[:, j]
    links = np.argsort(-w, axis=1)[:, :4]
    weights = np.take_along_axis(w, links, axis=1)
    assert np.all(weights.sum(axis=1) > 0.80)
    weights /= weights.sum(axis=1)[:, None]
    normals = tangent[:, 4:7].view("i1") / 127
    # Material groups for this specific mobile mesh. Keep the shirt and
    # sleeve seams, arms, lower legs and boot surfaces distinct.
    coord = uv[:, 0].copy()
    slot = np.full(n, 1)
    if part == "body":
        assert n == 2887
        from scipy.sparse import coo_matrix
        from scipy.sparse.csgraph import connected_components

        edges = np.vstack([tri[:, [0, 1]], tri[:, [1, 2]]])
        ncomp, groups = connected_components(
            coo_matrix((np.ones(len(edges)), edges.T), shape=(n, n)), directed=False
        )
        assert ncomp == 62
        slot[:] = 0
        for material, indices in [
            (1, [6, 7, 26, 27, 32, 45, 46, 47, 48, 49, 52, 53, 54, 55, 59, 60]),
            (2, [28, 43, 44, 51, 57, 61]),
            (3, [2, 3, 30, 31, 41, 42, 50, 56]),
            (4, [0, 1, *range(8, 15), 25, 33, 34, 39, 40, 58]),
        ]:
            slot[np.isin(groups, indices)] = material
        # T_Uni_D is the single 1024² packed mobile texture. Project each
        # island into its own panel, not the face/skin UV or a solid tint.
        coord[:, 0] = 0.5 + (coord[:, 0] - 0.5) * 0.83
        coord[:, 1] = 0.025 + (coord[:, 1] - 0.018) * 1.32
        x, y = uv[:, 0, :].T * 1024
        mask = np.isin(groups, [0, 1, *range(8, 15), 33, 34])
        coord[mask, 0] = (
            np.where(
                pos[mask, 0] < 0, np.clip(x[mask], 247, 377), np.clip(x[mask], 646, 776)
            )
            / 1024
        )
        coord[mask, 1] = np.clip((y[mask] - 259) * 1.29 + 348, 349, 599) / 1024
        # The neck taping and the upper yoke are not a second layer of skin.
        slot[groups == 25] = 0
        slot[np.isin(groups, [39, 40, 58])] = 10
        slot[groups == 32] = 11
        mask = slot == 3
        coord[mask, 0] = (
            np.where(
                # Vertices at the inseam can cross x=0. A triangle must
                # always sample a single leg island, including at the seam.
                x[mask] < 512,
                np.clip((x[mask] - 16) * 1.415 + 3, 3, 327),
                np.clip((x[mask] - 778) * 1.415 + 696, 696, 1020),
            )
            / 1024
        )
        coord[mask, 1] = np.clip((y[mask] - 437) * 1.34 + 607, 609, 998) / 1024
        mask = slot == 2
        # Channel 1 holds two continuous calf UV strips, split at the ankle.
        a, b = uv[mask, 1, :].T * 1024
        offset = np.where(pos[mask, 0] < 0, 5, 839)
        coord[mask, 0] = (
            np.where(pos[mask, 0] < 0, 0, 800)
            + np.clip(np.where(pos[mask, 0] < 0, 184 - a, a - offset) * 1.2 + 3, 3, 220)
        ) / 1024
        coord[mask, 1] = np.clip(360 + 1.25 * (b - 240), 359, 601) / 1024
    if part == "boots":
        slot[:] = np.where(pos[:, 0] > 0, 5, 9)
    if part in ("face", "base"):
        slot[:] = 6
        slot[ranges[-1][0] :] = 8
        if part == "face":
            slot[ranges[1][0] : ranges[2][0]] = 7
    return (
        dict(
            name=part,
            n=n,
            tri=b64(tri.astype("<u2").tobytes()),
            pos=b64(np.rint(pos * 100).astype("<i2").tobytes()),
            normal=b64(np.round(normals * 127).astype("i1").tobytes()),
            uv=b64(np.rint(np.clip(coord, 0, 1) * 65535).astype("<u2").tobytes()),
            bones=b64(links.astype("u1").tobytes()),
            weights=b64(np.round(weights * 255).astype("u1").tobytes()),
            slot=b64(slot.astype("u1").tobytes()),
        ),
        bind,
    )


def preview_assets(blobs, kit):
    out = []
    for part, name in [
        ("body", "001a01"),
        ("hands", "Hand_pl"),
        ("boots", "s0051_Shoes"),
        ("face", "4522_Face"),
        ("base", "Base_Face"),
    ]:
        data, transform = compile_model(blobs["SK_" + name + ".uasset"], part)
        if not out:
            bind = transform
        assert np.max(abs(bind[:54] - transform[:54])) < 0.1
        if part == "face":
            facebind = transform[54:, :3, 3]
        out.append(data)
    textures = [
        b64(kit),
        make_texture(blobs["T_s0051_L_High_D.ubulk"], 512, 256),
        make_texture(blobs["T_4522_Face_D.uptnl"], 256, 256),
        make_texture(blobs["T_4522_Hair_High_D.uptnl"], 256, 256, True),
        make_texture(blobs["T_Base_Face_D.ubulk"], 128, 128),
        make_texture(blobs["T_Eye_01_D.uasset"][841:], 128, 128, True),
        make_texture(blobs["T_s0051_R_High_D.ubulk"], 512, 256),
    ]
    return (
        dict(
            parts=out,
            facebind=np.round(facebind, 4).tolist(),
            bind=np.round(bind[:, :3, 3], 4).tolist(),
            textures=textures,
        ),
        bind,
    )


def mobile_files(resources):
    from rc30_iostore import Toc
    import shutil

    wanted = {
        "1000": [],
        "0101": ["SK_001a01.uasset", "SK_Hand_pl.uasset"],
        "0102": ["SK_Base_Face.uasset", "T_Base_Face_D.ubulk"],
        "0103": [
            "SK_s0051_Shoes.uasset",
            "T_s0051_L_High_D.ubulk",
            "T_s0051_R_High_D.ubulk",
        ],
        "3600": ["SK_4522_Face.uasset"],
        "3611": ["T_Eye_01_D.uasset"],
        "3611_optional": ["T_4522_Face_D.uptnl", "T_4522_Hair_High_D.uptnl"],
    }
    blobs = {}
    with zipfile.ZipFile(resources) as z:
        for group, items in wanted.items():
            key = "pc" + group[:4] + "_mobile_and" + group[4:]
            with tempfile.TemporaryDirectory() as tmp:
                for ext in ["ucas", "utoc"]:
                    filename = key + "." + ext
                    (member,) = [
                        n for n in z.namelist() if n.split("/")[-1] == filename
                    ]
                    with z.open(member) as src, (Path(tmp) / filename).open(
                        "wb"
                    ) as dest:
                        shutil.copyfileobj(src, dest)
                toc = Toc(str(Path(tmp) / (key + ".utoc")))
                if group in ("0101", "1000"):
                    import national

                    national.collect(toc, blobs, group)
                if group == "0103":
                    import printing

                    printing.collect(toc, blobs)
                for item in items:
                    (idx,) = [
                        i
                        for name, i in toc.files.items()
                        if name.endswith("/" + item) and "/MaterialLibrary/" not in name
                    ]
                    blobs[item] = toc.read(idx)
    return blobs


def compact(obj):
    return json.dumps(obj, separators=(",", ":"))


class Rig:
    # SKEL_Body in V19.1 uses a different order than each mesh.
    parents = [
        -1,
        0,
        1,
        2,
        3,
        4,
        5,
        6,
        4,
        8,
        9,
        10,
        4,
        12,
        13,
        14,
        1,
        16,
        17,
        18,
        19,
        17,
        21,
        22,
        11,
        24,
        25,
        11,
        27,
        28,
        11,
        30,
        31,
        11,
        33,
        34,
        11,
        36,
        37,
        15,
        39,
        40,
        15,
        42,
        43,
        15,
        45,
        46,
        15,
        48,
        49,
        15,
        51,
        52,
        7,
        54,
        7,
        7,
        7,
        7,
        7,
        7,
        7,
        7,
        7,
        7,
        7,
    ]

    def __init__(self, resources, launcher):
        self.blobs = mobile_files(resources)
        self.launcher = launcher
        _, self.bind = compile_model(self.blobs["SK_001a01.uasset"], "body")
        self.groups = {}
        self.moves = {}
        self.windows = {}
        self.paths = set()
        self.index = {}
        self.library = {}
        self.sizes = {}
        self.block_id = 0

    def capture(self, m, xyz):
        # Derive global rotations relative to rest. Preserve expressive facial
        # translations relative to their moving parent, and hip height in mm.
        rot = m @ self.bind[None, :, :3, :3].transpose(0, 1, 3, 2)
        assert np.isfinite(rot).all() and np.isfinite(xyz).all()
        q = Rotation.from_matrix(rot.reshape(-1, 3, 3)).as_quat()
        quat = np.rint(q * 127).astype("i1").reshape(len(m), -1)
        h = np.rint(np.clip(xyz[:, 1, 2], -40, 215) * 10).astype("<i2")
        joints = [54, 55, 62, 63, 64, 65, 66]
        par = np.array(self.parents)[joints]
        delta = xyz[:, joints] - xyz[:, par]
        local = (rot[:, par].transpose(0, 1, 3, 2) @ delta[..., None])[..., 0]
        diff = local - (self.bind[joints, :3, 3] - self.bind[par, :3, 3])
        facial = np.rint(np.clip(diff * 32, -127, 127)).astype("i1").reshape(len(m), -1)
        packet = np.concatenate((quat, h.view("i1").reshape(-1, 2), facial), axis=1)
        # Byte deltas compress well inside the APK, no additional quantisation.
        packet[1:] = packet[1:] - packet[:-1]
        self.track = b64(packet.tobytes())
        self.count = len(m)
        self.landmarks = xyz[:,[1,7,20,23],:].copy()

    def save(self, code):
        assert code not in self.groups and code not in self.index
        if code == "0460":
            assert self.count == 211
        # Clip bounds are in source frames, independent of the editable card ID.
        if code.startswith(("setplay_FK_", "setplay_CK_", "pk_ready", "md_myclub_cardpack_fp_kick_")) and self.count>=30:
            points=self.landmarks
            hip,head=points[:,0],points[:,1]
            feet=points[:,2:]
            if code.startswith("md_"):
                # Centre the reference on the fastest swing relative to the pelvis.
                speed=np.linalg.norm(np.diff(feet-hip[:,None,:],axis=0),axis=2).max(axis=1)
                peak=int(np.argmax(np.convolve(speed,np.ones(5),mode="same")))
                a,b=max(0,peak-36),min(self.count-1,peak+30)
            else:
                # Skip placing the ball. Prefer the last sustained upright stance.
                up=head[:,2]-hip[:,2]
                stand=(up>max(35,np.percentile(up,90)*.83)) & (hip[:,2]>65)
                runs=np.flatnonzero(np.diff(np.r_[False,stand,False])).reshape(-1,2)
                valid=[(int(i),int(j)-1) for i,j in runs if j-i>=30]
                if not valid:
                    return self._store_track(code)
                a,b=valid[-1]
                a=max(a,b-119)
            assert 0<=a<b<self.count
            self.windows[code]=[a,b]
            print('Playback window',code,a,b,self.count)
        self._store_track(code)

    def _store_track(self,code):
        self.groups[code] = self.track
        self.sizes[code] = self.count - 1
        if sum(map(len, self.groups.values())) >= 1600000:
            self.flush()

    def flush(self):
        if not self.groups:
            return
        idx = self.block_id
        self.index.update({k: idx for k in self.groups})
        path = self.launcher / f"rc35-rig-{idx}.js"
        path.write_text(f"window.RC35Load({idx}," + compact(self.groups) + ");\n")
        self.paths.add(path)
        self.groups.clear()
        self.block_id += 1

    def references(self, toc, decode):
        refs = {
            "Stand": [
                "cmn_idle_stand_06_loop",
                "cmn_idle_stand_08_loop",
                "cmn_idle_stand_09_loop",
            ],
            "Walk": ["cmn_walk_fast01", "cmn_walk_fast02", "cmn_walk_fast03"],
            "Run": [
                "end_triumph07_run02",
                "cmn_joy_run_jog_01",
                "cmn_joy_run_jog_02",
                "cmn_joy_run_jog_03",
            ],
            "Dribble": [
                "md_cardbox_v600_dribble",
                "md_cardbox_v600_dribble_2",
                "md_myclub_cardpack_fp_dribble_01",
            ],
            "Free kick": ["setplay_FK_0_00", "setplay_FK_0_01", "setplay_FK_0_02"],
            "Penalty": [
                "pk_ready01_firstkicker",
                "pk_ready02_firstkicker",
                "pk_ready03_kicker_in",
            ],
            "Corner": ["setplay_CK_0_00", "setplay_CK_0_01", "setplay_CK_0_02"],
            "Keeper": [
                "pk_prekick_keeper_01",
                "pk_prekick_keeper_02",
                "pk_prekick_keeper_03",
            ],
            "Turn": [
                "ent_dash_turn_right01",
                "ent_dash_turn_left02",
                "ent_dash_turn_left03",
            ],
        }
        for action, names in refs.items():
            self.moves[action] = []
            for label in names:
                (i,) = [
                    v
                    for k, v in toc.files.items()
                    if k.endswith("/A_dml_" + label + ".uasset")
                ]
                decode(toc.read(i), self.capture, self.parents)
                self.save(label)
                self.moves[action].append([label, self.count - 1])
        self.flush()
        # Include the secondary actors too. The filename of a scene is not a
        # player field ID. Keep references and writable choices independent.
        for filename, idx in toc.files.items():
            path = Path(filename)
            if not path.name.startswith("A_") or path.suffix != ".uasset":
                continue
            blob = toc.read(idx)
            count, fmt, _, num, sc, _, extra = s.unpack_from(
                "<7I", blob, len(blob) - 28
            )
            stride = {0x06060602: 2, 0x10001: 4}.get(fmt)
            if not stride or num != 67 * stride or sc or extra:
                continue
            name = path.stem.removeprefix("A_").removeprefix("dml_")
            main = re.fullmatch(r"goal_celebrate_(\d{4}(?:_[A-F1-4])?)", name, re.I)
            key = main[1].replace("_", "") if main else name
            if key not in self.sizes:
                try:
                    decode(blob, self.capture, self.parents)
                except Exception as exc:
                    raise ValueError(filename) from exc
                self.save(key)
            assert self.sizes[key] + 1 == count
            category = path.parent.name
            if category == "goal":
                category = "Goal" if main else "Goal cast"
            self.library.setdefault(category, []).append([key, count - 1, name])
        self.flush()
        assert len(self.index) == sum(map(len, self.library.values())) == 2782
        print(
            "RC35 rig", len(self.index), "tracks,", len(self.paths), "on-demand files"
        )

    def action_groups(self):
        """Reuse decoded scene references without duplicating any 3D packets."""
        actions = {
            "Kit poses": "md_Uniform_Set_set",
            "Hands on hips": "md_idle_akimbo_",
            "Tired walk": "cmn_walk_tired",
            "Jog": "ent_kickoff02_jogging",
            "Warm-up": "ent_kickoff02_stretch",
            "Kick": "md_myclub_cardpack_fp_kick_",
            "Kick-off pass": "ent_kickoff02_center05_passer",
            "Goal kick": "ent_fastestgoal_goalkick_",
            "Throw-in": "ent_fastestgoal_thrower_",
            "Wall": "setplay_wall_",
            "Jostling": "setplay_jostling_",
            "Pick up ball": "goal_pickBall_",
            "Offside reaction": "goal_offside_pl_",
            "After a penalty": "pk_afterkick_",
            "After conceding": "goal_df_lost_",
            "Sent off": "foul_sentoff_pl_",
            "Injury": "foul_injury_pl_",
            "Coach": "coach_",
        }
        rows = sorted(row for items in self.library.values() for row in items)
        for title, stem in actions.items():
            clips = [
                [key, frames]
                for key, frames, name in rows
                if name.startswith(stem) and "_sub" not in name
            ]
            assert clips and all(k in self.index and n > 0 for k, n in clips), title
            self.moves[title] = clips
        for title, stem in [("Free kick", "setplay_FK_"), ("Corner", "setplay_CK_")]:
            for key, frames, name in rows:
                if (
                    name.startswith(stem)
                    and name.endswith("_flip")
                    and [key, frames] not in self.moves[title]
                ):
                    self.moves[title].append([key, frames])
        print(
            "Motion preview",
            len(self.moves),
            "groups",
            sum(map(len, self.moves.values())),
            "references",
        )

    def finish(self, kit, records):
        import printing

        self.action_groups()
        data, _ = preview_assets(self.blobs, kit.read_bytes())
        data["letters"] = printing.build(self.blobs, kit.parents[2], records)
        data.update(
            index=self.index,
            moves=self.moves,
            windows=self.windows,
            parent=self.parents,
            library=self.library,
            uniforms=wardrobe(kit.parents[1], records),
        )
        path = self.launcher / "rc35-model.js"
        source = "\n".join(Path(__file__).with_name(script).read_text() for script in ("runout.js", "field.js", "view.js"))
        path.write_text(source + "\nwindow.RC35Data=" + compact(data) + ";\n")
        self.paths.add(path)
        return self.paths


def wardrobe(folder, records):
    """Small browser copies from the same 1024px atlases packed for the game."""
    out = {}
    for tid, item in records.items():
        if not (5151 <= item["kit"] <= 5170):
            continue
        team = {
            "team": item["name"],
            "surnames": {
                pid: name.split()[0 if tid in ("52", "53") else -1]
                for pid, name in item["names"].items()
            },
            "captain": item["row"]["captain"],
            "kit": item["kit"],
            "shirts": {str(p["id"]): p["shirt"] for p in item["row"]["roster"]},
        }
        for side in ("home", "away"):
            stem = folder / str(item["kit"]) / side
            colors = json.loads(stem.with_suffix(".json").read_text())
            stream = io.BytesIO()
            with Image.open(stem.with_suffix(".png")) as im:
                im.save(stream, format="WEBP", quality=94, method=3)
            team[side] = dict(
                source=colors["source"],
                proxy=colors.get("menu") == "f",
                image=b64(stream.getvalue()),
                numbers=colors["numbers"],
                leg=colors["leg_numbers"],
                collar=colors["body"],
            )
        out[tid] = team
    assert len(out) == 20 and out["6"]["shirts"]["4522"] == 7
    return out
