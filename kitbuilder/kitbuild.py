#!/usr/bin/env python3
"""RC30 Kit Builder - club kits from your own texture pictures, built into the game files the way the Juventus kits were.

  python kitbuild.py <assets folder> <kits folder>

<assets folder>  the mod's "assets" folder you install (the one holding gateway-release/).
<kits folder>    one sub-folder per club, named by the club id (see clubs.txt written next to this script):
                     kits/102/home.png      home kit texture (1024 x 1024, the game's kit layout)
                     kits/102/away.png      away kit texture (optional - home is used for both when missing)
                     kits/102/kit.json      optional: {"numbers": "#ffffff", "shorts": "#1034a6", "socks": "#1034a6",
                                                       "names": true}
For every club the tool
  1. turns each picture into the game's kit texture (ETC2), the number / name fonts in the chosen colour and the two
     menu pictures, and adds them to the kits container livedata/pc9303 (like the Juventus kits);
  2. writes the club's own uniform entries uniform/team/<id>/<id>_DEF_1st/2nd_realUni.bin into livedata/dt870
     (both dt870_mobile_and.cpk and dt870_ui74_mobile_and.cpk), pointing at those textures;
  3. updates every sha256 / size pin of the changed files in the gateway's json registries (release-manifest,
     ui6-runtime-manifest, kits_bundle.json, ...) exactly like the mod's own release build, until nothing changes.
The first run saves the original pc9303 / dt870 in gateway-release/livedata/kitbuilder-original/; every run starts from
those originals, so a club whose folder you delete gets its normal kit back.  Then install the assets folder as usual.
Needs: python 3.9+, numpy, Pillow (Termux: pkg install python python-numpy python-pillow)."""
import base64, hashlib, io, json, os, shutil, struct, sys, types, zlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
KEY_BASE = 6001                       # texture keys u6001.. (never used by the game or the mod)
TEMPLATE_TEAM = 351
PAK_KEY = bytes.fromhex('4552d45005dfe94964893f4925ec747d3d591401e060ed8b3d58be5721c81295')                   # realUni template: the shipped Real Madrid 2017 kit (same as the Juventus build)


def log(*a):
    print(*a, flush=True)


def sha(b):
    return hashlib.sha256(b).hexdigest()


def setup(assets):
    gw = assets / 'gateway-release'
    tools = gw / 'work' / 'tools'
    for need in (tools / 'rc30_kits.py', tools / 'photo_codec.py', tools / 'rc30_iostore.py', gw / 'livedata' / 'pc9303_mobile_and.utoc',
                 gw / 'livedata' / 'pc9298_mobile_and.utoc', gw / 'livedata' / 'pc9300_mobile_and.utoc', gw / 'livedata' / 'dt870_mobile_and.cpk'):
        if not need.exists():
            raise SystemExit('Not a full RC30 assets folder - missing ' + str(need))
    sys.path.insert(0, str(tools)); sys.path.insert(0, str(HERE))
    import etcnp, kb_city
    sys.modules['v32_diy_face_codec'] = etcnp                 # the kit code's ETC2 encoder, in pure numpy
    if 'diy_iostore' not in sys.modules:                      # the game's CityHash64 (package ids), in pure Python
        sys.modules['diy_iostore'] = types.SimpleNamespace(city64=kb_city.city64)
    import rc30_kits as K
    K.ROOT = gw; K.CNAME = 'pc9303'; K._tpl.clear()
    try:
        import rc30_cpk as CPK
    except ImportError:
        import kb_cpk as CPK
    return gw, K, CPK


def originals(gw):
    live = gw / 'livedata'; keep = live / 'kitbuilder-original'
    names = ['pc9303_mobile_and.pak', 'pc9303_mobile_and.utoc', 'pc9303_mobile_and.ucas', 'dt870_mobile_and.cpk']
    if not keep.is_dir():
        keep.mkdir()
        for n in names:
            shutil.copyfile(live / n, keep / n)
        log('saved the original kit files in', keep)
    return keep


def read_kits(kits):
    clubs = []
    for d in sorted(p for p in kits.iterdir() if p.is_dir() and p.name.isdigit()):
        home = next((d / n for n in ('home.png', 'home.jpg', 'home.jpeg', '1.png') if (d / n).is_file()), None)
        away = next((d / n for n in ('away.png', 'away.jpg', 'away.jpeg', '2.png') if (d / n).is_file()), None)
        if not home and not away:
            log('skip', d.name, '(no home.png / away.png)'); continue
        opts = {}
        if (d / 'kit.json').is_file():
            opts = json.loads((d / 'kit.json').read_text(encoding='utf-8'))
        clubs.append((int(d.name), home or away, away or home, opts))
    return clubs


def b64(path):
    return 'data:image/png;base64,' + base64.b64encode(path.read_bytes()).decode()


def bundle_from(K, W, name):
    t = K._toc(name); entries = K._header(t)
    o = W.Bundle.__new__(W.Bundle); o.base = t; o.files = {}; o.entries = {}
    for path, i in t.files.items():
        o.files[path.split('/Content/Assets/', 1)[1]] = (t.ids[i], t.read(i))
    o.entries.update(entries)
    return o


def realuni(src_bin, team_key, colours):
    """the 351 template entry (plain zlib WESYS) with our texture key and the kit colours"""
    u = bytearray(zlib.decompress(src_bin[16:]))
    for k, c in enumerate(colours):
        u[4 + 3 * k:7 + 3 * k] = bytes(c)
    u = bytes(u).replace(b'u%04dp' % TEMPLATE_TEAM, b'u%04dp' % team_key)
    z = zlib.compress(u, 9)
    return src_bin[:8] + struct.pack('<II', len(z), len(u)) + z


def build(assets, kits):
    gw, K, CPK = setup(assets)
    keep = originals(gw); live = gw / 'livedata'
    clubs = read_kits(kits)
    log('clubs:', [c[0] for c in clubs] or 'none (restoring the original kits)')
    before = {n: (live / n).read_bytes() for n in ('pc9303_mobile_and.pak', 'pc9303_mobile_and.utoc', 'pc9303_mobile_and.ucas',
                                                   'dt870_mobile_and.cpk', 'dt870_ui74_mobile_and.cpk') if (live / n).exists()}
    # 1. kits container from the original pc9303
    for n in ('pc9303_mobile_and.pak', 'pc9303_mobile_and.utoc', 'pc9303_mobile_and.ucas'):
        shutil.copyfile(keep / n, live / n)
    if not clubs:                                         # no kits: exactly the original files back
        shutil.copyfile(keep / 'dt870_mobile_and.cpk', live / 'dt870_mobile_and.cpk')
        if 'dt870_ui74_mobile_and.cpk' in before:
            shutil.copyfile(keep / 'dt870_mobile_and.cpk', live / 'dt870_ui74_mobile_and.cpk')
        repin(gw, {'livedata/' + n: (old, (live / n).read_bytes()) for n, old in before.items() if (live / n).read_bytes() != old})
        log('done: original kits restored.'); return
    K._tpl.clear()
    W = K._writer()
    import kb_aes                                             # the empty-PAK index AES, in pure Python
    W._pak_aes = lambda data, encrypt: kb_aes.ecb(PAK_KEY, data, encrypt)
    o = bundle_from(K, W, 'pc9303')
    h, files, d = CPK.read(str(keep / 'dt870_mobile_and.cpk')); by = {f['name']: f for f in files}
    tpl = {s: d[by[f][('off')]:by[f]['off'] + by[f]['size']] for s, f in
           ((s, 'common/etc/uniform/team/%d/%d_DEF_%s_realUni.bin' % (TEMPLATE_TEAM, TEMPLATE_TEAM, s)) for s in ('1st', '2nd'))}
    new_dt = []; report = []
    for n, (team, home, away, opts) in enumerate(clubs):
        key = KEY_BASE + n
        for slot, pic in enumerate((home, away)):
            req = dict(opts); req['front'] = b64(pic); req['mode'] = 'template'
            tex, cols, _ = K.texture(req)
            names = bool(opts.get('names', True))
            pk = K.packages(tex, cols, key, slot, names=names, sizes=K.sizes_from(opts) if hasattr(K, 'sizes_from') else None)
            for path, idb, data, entry in pk:
                o.put(path, idb, data, entry)
            colours = [cols['body'], cols.get('trim', cols['body']), cols['shorts'], cols['socks'], cols.get('sleeves', cols['body'])]
            new_dt.append(('common/etc/uniform/team/%d' % team, '%d_DEF_%s_realUni.bin' % (team, ('1st', '2nd')[slot]),
                           realuni(tpl[('1st', '2nd')[slot]], key, colours)))
            log('  club %d %s: %s -> texture u%04dp%d, numbers #%02x%02x%02x' % (team, ('home', 'away')[slot], pic.name, key, slot + 1, *cols['numbers']))
        report.append({'club': team, 'key': 'u%04d' % key})
    tmp = live / 'kitbuilder-tmp'; shutil.rmtree(tmp, ignore_errors=True)
    o.write(tmp)
    shutil.copyfile(keep / 'pc9303_mobile_and.pak', tmp / 'pc9303_mobile_and.pak')   # the pak stays as shipped (like the mod build)
    # read-back: every original package unchanged, every new package present
    from rc30_iostore import Toc
    t2 = Toc(str(tmp / 'pc9303_mobile_and.utoc'))
    got = {k.split('/Content/Assets/', 1)[1]: t2.read(i) for k, i in t2.files.items()}
    for rel, (idb, data) in o.files.items():
        if got.get(rel) != data:
            raise SystemExit('pc9303 read-back mismatch: ' + rel)
    for ext in ('pak', 'utoc', 'ucas'):
        shutil.move(str(tmp / ('pc9303_mobile_and.' + ext)), str(live / ('pc9303_mobile_and.' + ext)))
    shutil.rmtree(tmp, ignore_errors=True)
    # 2. dt870 with the clubs' uniform entries
    out = live / 'dt870_mobile_and.cpk.new'
    CPK.build(str(keep / 'dt870_mobile_and.cpk'), new_dt, str(out))
    h2, f2, d2 = CPK.read(str(out)); by2 = {f['name']: f for f in f2}
    for dirn, name, data in new_dt:
        x = by2.get(dirn + '/' + name)
        if x is None or d2[x['off']:x['off'] + x['size']] != data:
            raise SystemExit('dt870 read-back mismatch: ' + name)
    for f in files:                                                   # originals untouched
        x = by2[f['name']]
        if f['name'] not in {a + '/' + b for a, b, _ in new_dt} and d2[x['off']:x['off'] + x['size']] != d[f['off']:f['off'] + f['size']]:
            raise SystemExit('dt870 original entry changed: ' + f['name'])
    nd = out.read_bytes(); out.unlink()
    (live / 'dt870_mobile_and.cpk').write_bytes(nd)
    if 'dt870_ui74_mobile_and.cpk' in before:
        (live / 'dt870_ui74_mobile_and.cpk').write_bytes(nd)
    # 3. pins
    changed = {}
    for n, old in before.items():
        new = (live / n).read_bytes()
        if new != old:
            changed['livedata/' + n] = (old, new)
    repin(gw, changed)
    (gw / 'work' / 'tools' / 'kitbuilder-report.json').write_text(json.dumps({'clubs': report}, indent=1))
    log('done:', len(clubs), 'club(s).  Install this assets folder as usual, then open the game twice (the first start downloads the new files).')


MANIFESTS = ['release-manifest.json', 'ui6-runtime-manifest.json']


def repin(gw, changed):
    """Targeted pins: manifest rows by path, kits_bundle rows by file name; a json file that changes in turn is re-pinned
    the same way.  An old sha256 is replaced as text only when no other file shares it (e.g. empty paks)."""
    # legends_v10 checks the source and active CPK against the same kits_bundle entry.
    legend = 'custom-resources/legends-v10/dt870_mobile_and.cpk'
    if (gw / legend).is_file():
        source = (gw / 'livedata/dt870_mobile_and.cpk').read_bytes()
        old = (gw / legend).read_bytes()
        if source != old:
            (gw / legend).write_bytes(source)
            changed[legend] = (old, source)
    for _ in range(8):
        if not changed:
            return
        shared = {}
        for man in MANIFESTS:
            for r in json.loads((gw / man).read_text(encoding='utf-8')).get('files', []):
                shared.setdefault(r.get('sha256'), set()).add(r['path'])
        next_changed = {}
        for p in sorted(gw.rglob('*.json')):
            if 'kitbuilder-original' in p.parts:
                continue
            rel = p.relative_to(gw).as_posix()
            text = p.read_text(encoding='utf-8'); new = text
            if rel in MANIFESTS or rel.endswith('kits_bundle.json'):
                doc = json.loads(text)
                if rel in MANIFESTS:
                    for r in doc.get('files', []):
                        if r.get('path') in changed:
                            data = changed[r['path']][1]; r['sha256'] = sha(data); r['bytes'] = len(data)
                else:
                    for name, row in doc.get('files', {}).items():
                        crel = 'livedata/' + name
                        if crel in changed:
                            data = changed[crel][1]; row['sha256'] = sha(data); row['size'] = len(data)
                new = json.dumps(doc, indent=1 if text.count('\n') > 10 else None, ensure_ascii=False) + ('\n' if text.endswith('\n') else '')
                if json.loads(new) == json.loads(text):
                    new = text
            else:
                for crel, (old, data) in changed.items():
                    o = sha(old)
                    if len(shared.get(o, ())) <= 1 and o in new:
                        new = new.replace(o, sha(data))
            if new != text:
                p.write_text(new, encoding='utf-8'); next_changed[rel] = (text.encode('utf-8'), new.encode('utf-8'))
                log('  pins updated:', rel)
        changed = next_changed
    raise SystemExit('pins did not settle')


def clubs(assets):
    """club id - name for every My League competition (from the mod's own config)"""
    cfg = json.loads((assets / 'gateway-release' / 'work' / 'tools' / 'myleague_custom.json').read_text(encoding='utf-8'))
    names = cfg.get('team_names', {}); out = []
    for cid, L in cfg.get('leagues', {}).items():
        out.append('== %s (%s)' % (L.get('name', cid), cid))
        for t in L.get('teams', []):
            out.append('%6s  %s' % (t, names.get(str(t), {}).get('name', '')))
    return '\n'.join(out)


if __name__ == '__main__':
    if len(sys.argv) == 3 and sys.argv[1] == '--clubs':
        txt = clubs(Path(sys.argv[2]).resolve()); print(txt)
        (HERE / 'clubs.txt').write_text(txt + '\n', encoding='utf-8'); sys.exit(0)
    if len(sys.argv) != 3:
        print(__doc__); sys.exit(1)
    build(Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve())
