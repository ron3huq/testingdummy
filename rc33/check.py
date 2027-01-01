"""Exercise saved results, fixture coverage and native roster inputs off device."""
from collections import Counter
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch
import json, sqlite3, sys

sys.path.insert(0,str(Path(sys.argv[1]).resolve()))
import myleague_73 as league, myleague_worlds as worlds, myleague_realism as realism
import transfer_editor as teams, rc30_tactics as tactics, rc30_editor as editor

for cid, legs in ((113,2),(518,3)):
    cfg=worlds.config()['leagues'][str(cid)]
    ids=cfg['teams']
    assert len(ids)==len(set(ids))==20
    assert set(ids)=={r['id'] for r in tactics.handle(dict(rc30tac='teams',competition=cid))['teams']}
    seen=set()
    for tid in ids:
        row=teams.source(tid,cid)
        if worlds.era(tid,cid):teams.validate_team(row)
        players={int(p['id'])&262143 for p in row['roster']}
        assert len(players)==len(row['roster']) and not seen&players,(tid,seen&players)
        seen.update(players)
    s=dict(competition_id=cid,team_id=ids[0],season=1,fixture=1)
    rows=realism._fixtures(lambda _:worlds.schedule(ids,legs),s)
    assert len(rows)==19*legs
    pairs=Counter()
    for d in rows:
        games=[(g['home_team_id'],g['away_team_id']) for g in d['match_list']]
        assert sorted(t for pair in games for t in pair)==sorted(ids)
        pairs.update(games)
    assert len(pairs)==380 and all(pairs[h,a]+pairs[a,h]==legs for h,a in pairs)
    print(cfg['name'],len(rows),'matchdays,',len(seen),'player identities')

def match(home,away):
    return dict(home_team_id=home,away_team_id=away,home_goals=2,away_goals=2)

for h,a in [(8,24),(24,8)]:
    side='home' if h==24 else 'away'
    official=teams.source(24,113)['roster']
    pid,aid=map(lambda p:int(p['id']),official[8:10])
    roster={'24':[pid,aid]}
    e={'gameplayer_id':{'id':pid&262143,'serial':1}}
    assist={'player_id':aid}
    cases=[{'opp_goal_player_list':[e,e,dict(e,is_own_goal=True)],'opp_assist_player_list':[assist]},
           {side+'_player_list':[dict(e,goals=2),dict(assist,assist_count=1)]},
           {'opponent_player_list':[e,assist],'goal_player_list':[e,e],'assist_player_list':[assist]}]
    for receipt in cases:
        stats=[]
        for _ in range(2):
            league.recover_opponent(stats,[match(h,a)],8,{'match_result':receipt},roster)
        assert {r['player_id']:(r['goal'],r['assist']) for r in stats}=={pid:(2,0),aid:(0,1)},stats
    stats=[]
    for bad in [[0,None,99999],[e]*3]:
        league.recover_opponent(stats,[match(h,a)],8,dict(opp_goal_player_list=bad),roster)
        assert not stats
    with patch.object(league._result_call,'packet',dict(match_result=cases[0]),create=True):
        for cid in (113,999):
            report=league._round_events(dict(team_id=8,competition_id=cid),[match(h,a)],None,roster,[])
            assert sum(r['goal'] for r in report)==2
assert league._resolver([2**24+123,2**25+123])(123) is None
print('Nested, mixed, per-player, retransmitted, incomplete, ambiguous and over-score receipts passed')

c=sqlite3.connect(':memory:')
c.execute('CREATE TABLE state(payload TEXT)')
c.execute('CREATE TABLE gameplayers(id INTEGER,serial INTEGER,json TEXT)')
c.execute('CREATE TABLE meta(key TEXT PRIMARY KEY,value TEXT)')
def read(conn):return json.loads(conn.execute('SELECT payload FROM state').fetchone()[0])
def save(conn,s):conn.execute('UPDATE state SET payload=?',(json.dumps(s),))
season=dict(season=1,team_id=8,competition_id=113,played={'1':dict(matches=[match(8,24),match(45,49)],cpu_player_stats=[]),
    '2':dict(matches=[match(24,8)],cpu_player_stats=report)})
with c:c.execute('INSERT INTO state VALUES(?)',(json.dumps(season),))
with patch.dict(sys.modules,{'my_league':SimpleNamespace(state=read,save=save)}),patch.object(tactics,'_stores',lambda:[c]):
    r=tactics.handle(dict(rc30tac='results',day=1))
    assert r['days']==[1,2] and r['leaders']['goal'][0]['count']==2
    req=dict(rc30tac='credit',day=1,revision=r['revision'],player=str(pid),kind='goal')
    out=tactics.handle(req)
    assert out['leaders']['goal'][0]['count']==3 and out['available']['goal']==1
    try:tactics.handle(req)
    except ValueError:pass
    else:raise AssertionError('Stale request accepted')
    undo=tactics.handle(dict(req,kind='undo',revision=out['revision']))
    assert undo['leaders']==r['leaders'] and read(c)['played']['1']['matches']==season['played']['1']['matches']
print('SQLite save, season leaderboard, stale request, undo and immutable score passed')
module=SimpleNamespace(_logic=SimpleNamespace(conn=c))
req=dict(team_id=8,competition=113,player_id='8574',mode='body')
assert not editor._studio(module,req)['owned']
with c:c.execute('INSERT INTO gameplayers VALUES(8574, 1, ?)',(json.dumps({'parameters':[0]*147}),))
d=editor._studio(module,req)
assert d['owned'] and len(d['baseline'])==11
assert editor._studio(module,dict(req,values={'leg_length':11},expected=d['values']))['values']['leg_length']==11
owned=dict(player_id='8574',my_card=True,serial=1,mode='body')
assert editor._studio(module,owned)['values']['leg_length']==11
try:
    editor._studio(module,dict(owned,serial=2))
except ValueError:
    pass
else:
    raise AssertionError('Stale My Team serial accepted')
print('Card preview, exact serial, local model update and readback passed')

# Check the same uniform IDs in the editor, default match route, and home/away selections.
with patch.dict(sys.modules,{'ziru_data':SimpleNamespace(teams=lambda:{})}):
    import team_kits
    exact=[]
    for tid,rec in worlds.RETRO.items():
        cid=rec['row']['competition']
        if cid==113:
            assert rec['kit']=={6:5160,8:5151}.get(int(tid),int(tid))
        choices=teams.kit_choices(int(tid),cid)
        assert choices==[rec['kit']*16384,rec['kit']*16384+1,None,None]
        assert team_kits.route(int(tid),rec['kit'])==(rec['kit'],choices[:2])
        teams.validate_kits(dict(kits=choices))
        if cid==113:
            ref=rec['reference']
            assert set(map(int,ref['roles']))==set(ref['numbers'])
            starters={p['shirt'] for p in rec['row']['roster'][:11]}
            assert sorted(set(ref['numbers'])-starters)==ref['absent']
            if not ref['absent']:exact.append(rec['name'])
    assert len(exact)==7 and 'Portugal' in exact
    assert worlds.RETRO['6']['row']['kickers'][5]=='4522'
    print('24 kit pairs and 20 match reports checked. Starting numbers fully matched:',exact)
