"""Exercise national kit routes, card changes and celebration round trips in a disposable V19.1 install.
Arguments: APK, built payload folder and pristine FULL8 RC32.7 ZIP.
"""

from pathlib import Path
import hashlib, json, shutil, subprocess, sys, tempfile, zipfile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "rc34"))
import runtime_check


def start(app, root):
    runtime_check.start(app, root)
    import embedded_gateway as gateway
    import myleague_worlds, transfer_editor, team_kits

    verified = 0
    for key, rec in myleague_worlds.RETRO.items():
        if rec["row"]["competition"] != 113:
            continue
        tid = int(key)
        kit = {6: 5160, 8: 5151}.get(tid, tid)
        ids = [kit * 16384 + i for i in (0, 1)]
        actual = transfer_editor.kit_choices(tid, 113)
        assert actual == ids + [None, None], (tid, actual)
        transfer_editor.validate_kits(dict(kits=actual))
        routed = team_kits.route(tid, rec["kit"])
        print("Routed", tid, routed, flush=True)
        assert routed[0] == kit and routed[1][:2] == ids, (tid, routed)
        verified += 1
    assert verified == 20
    print(
        "V19.1 initialized all 20 / 20 national kit pairs and editor validations",
        flush=True,
    )
    conn = gateway._logic.conn
    select = conn.execute(
        "SELECT id,serial FROM gameplayers ORDER BY serial"
    ).fetchall()

    def raw(msg):
        result = json.loads(gateway.manage("editor_celebrations", json.dumps(msg)))
        if result.get("error"):
            raise RuntimeError(str(result["error"])[:100])
        return result

    import myleague_73, my_league, ml_super_league, ziru_data
    menu=dict(rc30tac='season_picker')
    info=raw(menu)
    print('New season slots',[(c['id'],c['name'],len(c['teams'])) for c in info['leagues']],flush=True)
    reg=ziru_data.competition_registry()['competitions']
    print('Registry',[(k,reg.get(k,{}).get('name'),len(reg.get(k,{}).get('team_ids',[]))) for k in ('113','518')],flush=True)
    for league in info["leagues"]:
        row=reg[str(league["id"])]
        assert row["name"]==league["name"]
        assert set(row["team_ids"])=={t["id"] for t in league["teams"]}
    assert info['selection'] is None
    for c in info['leagues']:
        cid=c['id']
        assert len(c['teams'])==20
        for team in c['teams']:
            if cid==518 and not team['added']:continue
            choice=dict(competition=cid,team=team['id'])
            assert raw(dict(menu,selection=choice))['selection']==choice
            for key,value in [('played',{'1':{}}),('active',True),('schedule_v2',[{}])]:
                existing=dict(competition_id=518,team_id=1,fixture=1,season=1)
                existing[key]=value
                before=json.dumps(existing)
                assert not myleague_73.selected_season(existing,myleague_worlds.config(),my_league.fixtures)
                assert json.dumps(existing)==before
            state=dict(competition_id=113,team_id=1,fixture=1,season=1,played={})
            ml_super_league.start_season(state)
            assert state['team_id']==team['id'] and state['competition_id']==cid
            assert len(my_league.fixtures(state))==(38 if cid==113 else 57)
            assert raw(menu)['selection'] is None
    raw(dict(menu,selection=choice))
    assert raw(dict(menu,selection=None))['selection'] is None
    try:myleague_73.season_picker(dict(selection=dict(competition=518,team=9999999)))
    except ValueError:pass
    else:raise AssertionError('invalid team accepted')
    print('World Cup and Y17 initial draws, existing season guards and cancel passed',flush=True)

    def call(name, msg):
        return raw(dict(rc30ed="call", action=name, req=msg))

    for pid, serial in select:
        card = dict(id=str(pid), serial=serial)
        try:
            prev = call("ui78_appearance_get", card)
            if prev.get("59") in [x["id"] for x in prev["choices"]["59"]] and prev.get(
                "60"
            ) in [x["id"] for x in prev["choices"]["60"]]:
                break
        except Exception:
            pass
    else:
        raise ValueError("No compatible card in fixture")
    for mode in ("body", "motion"):
        item = raw(
            dict(
                rc30ed="studio",
                my_card=True,
                mode=mode,
                player_id=str(pid),
                serial=serial,
            )
        )
        print(mode, item["owned"], len(item["fields"]), flush=True)
        req = dict(
            rc30ed="studio", my_card=True, mode=mode, player_id=str(pid), serial=serial
        )
        if mode == "body":
            values = {
                k: (item["values"].get(k, item["baseline"].get(k, 7)) + 1) % 15
                for k in item["fields"]
            }
        else:
            values = {
                str(f["index"]): next(
                    v for v in f["choices"] if v != item["values"][str(f["index"])]
                )
                for f in item["fields"]
                if len(f["choices"]) > 1
            }
            assert {f["index"] for f in item["fields"] if len(f["choices"]) == 1} == {
                53,
                55,
            }
            assert all(item["values"][k] == 0 for k in ("53", "55"))
        assert len(values) == (11 if mode == "body" else 6)
        saved = raw(dict(req, values=values, expected=item["values"]))
        assert saved["values"] == raw(req)["values"] == {**item["values"], **values}
        if mode == "motion":
            check = json.loads(
                conn.execute(
                    "SELECT json FROM gameplayers WHERE id=? and serial=?",
                    (pid, serial),
                ).fetchone()[0]
            )
            assert all(check["parameters"][int(k)] == v for k, v in values.items())
        print("Verified save and readback for", mode, len(values), flush=True)
    for value in [{"59": 212, "60": 14}, {k: prev[k] for k in ("59", "60")}]:
        reply = call("ui78_appearance_apply", dict(card, values=value))
        current = call("ui78_appearance_get", card)
        saved = json.loads(
            conn.execute(
                "SELECT json FROM gameplayers WHERE id=? and serial=?", (pid, serial)
            ).fetchone()[0]
        )
        for k in value:
            assert current[k] == saved["parameters"][int(k)] == value[k]
    print(
        "Shipped My Team editor and sqlite: read, save #212 + Special #14, readback and restore passed",
        flush=True,
    )

    req = {"player_id": "4522", "team_id": 6, "competition": 113}
    get_celebrations = lambda: call(
        "ui712_transfer_player_get", dict(req, section="celebrations")
    )
    r = get_celebrations()
    assert str(r["player_id"]) == "4522" and int(r["competition"]) == 113
    assert len(r["celebration_choices"]["59"]) == 286
    original = r["values"]["celebrations"]
    print("Portugal #7 initial", original, flush=True)
    for values in [{"59": 212}, {"59": 109}, original]:
        result = call(
            "ui712_transfer_player_apply", dict(req, values={"celebrations": values})
        )
        check = get_celebrations()["values"]["celebrations"]
        assert all(check[k] == v for k, v in values.items()), check
        print("WC2018 Portugal #7 readback", check, flush=True)


def test(apk, payload, baseline):
    with tempfile.TemporaryDirectory() as tmp:
        home = Path(tmp)
        root = home / "embedded-gateway"
        shutil.copytree(payload / "assets/gateway-release", root)
        # FULL8 is a patch. Provide the unmodified login corpus and resources from V19.1.
        with zipfile.ZipFile(apk) as z:
            prefix = "assets/gateway-release/"
            for item in z.infolist():
                if item.is_dir() or not item.filename.startswith(prefix):
                    continue
                dest = root / item.filename[len(prefix) :]
                assert dest.resolve().is_relative_to(root)
                if not dest.exists():
                    dest.parent.mkdir(exist_ok=True, parents=True)
                    with z.open(item) as src, dest.open("wb") as dst:
                        shutil.copyfileobj(src, dst)
        cache = home / "Download" / runtime_check.CPK
        cache.parent.mkdir()
        with zipfile.ZipFile(baseline) as z:
            old = z.read("assets/gateway-release/" + runtime_check.LEGEND)
            assert hashlib.sha256(old).hexdigest() == runtime_check.V327
            cache.write_bytes(old)
        subprocess.run(
            [
                sys.executable,
                "-IB",
                Path(__file__).resolve(),
                "--host",
                payload / "assets/chaquopy/app.imy",
                root,
            ],
            cwd=home,
            timeout=240,
            check=True,
        )


if __name__ == "__main__":
    if sys.argv[1] == "--host":
        start(*map(Path, sys.argv[2:]))
    else:
        test(*(Path(x).resolve() for x in sys.argv[1:]))
