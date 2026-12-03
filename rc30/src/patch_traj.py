"""RC30.56 build 2 (new trajectory): dipping-shot ball physics changed in the game's own data file.

constant_match.bin (dt270_mobile_all.cpk, common/match/constant/) holds ball.o, the table the engine copies into its ball
object.  The .o layout was decoded from the loader's field list (0x699ecf8): scalars inline, arrays/sub-structs as 4-byte
pointers to 16-aligned out-of-line data; checked on every field (nonSpin 105/45/1/1/1, magnus 0.035, topSpin 0.175/10/1).

dt270 itself stays untouched (replacing it in the APK gave a black screen twice).  The patched constant_match.bin is added
to the livedata dt870 CPK the mod already ships; dt870 files override the APK packs (it already overrides dt200's pesdb,
appearance, etc. for the same paths), so the engine reads our ball.o instead of dt270's.
usage: patch_traj.py OUT_OVERLAY_DIR
"""
import hashlib, json, struct, sys, zlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOLS = HERE / 'mod/assets/gateway-release/work/tools'
sys.path.insert(0, str(TOOLS))
import rc30_cpk as CPK  # noqa: E402

DT270 = Path('/home/user/work/cpks/assets/dt270_mobile_all.cpk')
BALL_FIELDS = Path('/home/user/work/re/ball_fields.txt')
DIRN, NAME = 'common/match/constant', 'constant_match.bin'
# dipping (top spin) only, every distance and every power: the ball keeps rising much longer (apex over the bar line) and
# then drops hard.  Knuckle (no spin), magnus (curl) and everything else keep the game's values.
NEW = {'topSpinRiseDecRate': 0.25, 'topSpinDownDecRate': 40.0}
ORIG = {'topSpinRiseDecRate': 1.0, 'topSpinDownDecRate': 10.0, 'topSpinChangeSpeed': 0.175, 'magnusRate': 0.035,
        'nonSpinMax': 105.0, 'nonSpinMin': 45.0, 'nonSpinRate': 1.0}


def ball_fields():
    out = []
    for line in BALL_FIELDS.read_text().split('\n'):
        if line.strip():
            n, _, off, t = line.split()
            out.append((n, int(off, 16), t, 'strb' if t == 'b' else 'str'))
    return out


def tree(fields, depth=0):
    out = []
    for n, o, t, m in fields:
        parts = n.split('.'); head = parts[depth]; leaf = depth == len(parts) - 1
        if out and out[-1][0] == head and (not leaf or out[-1][2]):
            out[-1][1].append((n, o, t, m)); out[-1][3] = out[-1][3] or not leaf
        else:
            out.append([head, [(n, o, t, m)], leaf, not leaf])
    return out


def mapping(fields, blob, base=0, depth=0, res=None):
    """{field name (first element for arrays): .o offset} for every scalar; arrays get name[i]."""
    res = {} if res is None else res; pos = base
    for name, items, leaf, sub in tree(fields, depth):
        if leaf and len(items) == 1 and not sub:
            n, o, t, m = items[0]
            if m == 'strb':
                res[n] = pos; pos += 1
            else:
                pos = (pos + 3) & ~3; res[n] = pos; pos += 4
            continue
        pos = (pos + 3) & ~3; ptr = struct.unpack_from('<I', blob, pos)[0]; pos += 4
        if sub:
            mapping(items, blob, ptr, depth + 1, res)
        else:
            for i, (n, o, t, m) in enumerate(items):
                res['%s[%d]' % (n, i)] = ptr + i * (1 if m == 'strb' else 4)
    return res


def sections(raw):
    n = struct.unpack_from('<I', raw, 0)[0]; out = {}
    for i in range(n):
        off, size, no = struct.unpack_from('<III', raw, 8 + 12 * i)
        out[raw[no:raw.index(b'\0', no)].decode()] = (off, size)
    return out


def patched_constant_match():
    h, files, d = CPK.read(str(DT270))
    f = next(x for x in files if x['name'] == DIRN + '/' + NAME)
    src = d[f['off']:f['off'] + f['size']]
    assert src[:8] == b'\xff\x20QWESYS', src[:8]
    clen, ulen = struct.unpack_from('<II', src, 8)
    raw = bytearray(zlib.decompress(src[16:16 + clen])); assert len(raw) == ulen
    off, size = sections(bytes(raw))['ball.o']
    blob = bytes(raw[off:off + size]); mp = mapping(ball_fields(), blob)
    for k, v in ORIG.items():
        got = struct.unpack_from('<f', blob, mp[k])[0]
        assert abs(got - v) < 1e-5, (k, got, v)          # layout check against the game's own values
    for k, v in NEW.items():
        struct.pack_into('<f', raw, off + mp[k], v)
    comp = zlib.compress(bytes(raw), 9)
    out = src[:8] + struct.pack('<II', len(comp), len(raw)) + comp
    # read back
    back = zlib.decompress(out[16:])
    b2 = back[off:off + size]; changed = [i for i in range(len(blob)) if blob[i] != b2[i]]
    assert back[:off] == bytes(raw[:off]) and len(changed) <= 8, changed
    for k, v in NEW.items():
        assert struct.unpack_from('<f', b2, mp[k])[0] == struct.unpack('<f', struct.pack('<f', v))[0]
    return out, {k: mp[k] for k in list(NEW) + list(ORIG)}


def main(overlay):
    overlay = Path(overlay); gw = overlay / 'assets/gateway-release'
    data, offs = patched_constant_match()
    live = HERE / 'mod/assets/gateway-release/livedata'
    tmp = overlay / 'dt870.tmp'; tmp.parent.mkdir(parents=True, exist_ok=True)
    CPK.build(str(live / 'dt870_mobile_and.cpk'), [(DIRN, NAME, data)], str(tmp))
    _h, files, d = CPK.read(str(tmp))
    hit = [x for x in files if x['name'] == DIRN + '/' + NAME]
    assert len(hit) == 1 and d[hit[0]['off']:hit[0]['off'] + hit[0]['size']] == data
    old = {x['name']: x['sha'] for x in CPK.read(str(live / 'dt870_mobile_and.cpk'))[1]}
    assert all(old[x['name']] == x['sha'] for x in files if x['name'] in old) and len(files) == len(old) + 1
    nd = tmp.read_bytes(); tmp.unlink()
    for rel in ('livedata/dt870_mobile_and.cpk', 'livedata/dt870_ui74_mobile_and.cpk',
                'custom-resources/legends-v10/dt870_mobile_and.cpk'):
        p = gw / rel; p.parent.mkdir(parents=True, exist_ok=True); p.write_bytes(nd)
    tools = gw / 'work/tools'; tools.mkdir(parents=True, exist_ok=True)
    kb = json.loads((TOOLS / 'kits_bundle.json').read_text())
    kb['files']['dt870_mobile_and.cpk'] = {'size': len(nd), 'sha256': hashlib.sha256(nd).hexdigest()}
    (tools / 'kits_bundle.json').write_text(json.dumps(kb, indent=2) + '\n')
    (tools / 'rc30_ball.json').write_text(json.dumps({'enabled': True, 'mode': 'verify', 'values': NEW}) + '\n')
    print('dt870', len(nd), hashlib.sha256(nd).hexdigest()[:16], 'constant_match', len(data), 'ball.o offsets', offs)


if __name__ == '__main__':
    main(sys.argv[1])
