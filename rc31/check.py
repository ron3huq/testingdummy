"""Host-side checks for RC31, with temporary preferences and a simulated season."""
from pathlib import Path
import collections, copy, json, re, sys, tempfile, types

tools = Path(sys.argv[1]).resolve()
sys.path.insert(0,str(tools))
import myleague_worlds as W, myleague_realism as R, rc30_tactics as T
import player_tuning as P, stat_editor, transfer_player_editor as TP
import rc30_glbface as F, rc30_tune as U

js = (tools.parents[2]/'launcher/rc30-squad.js').read_text()
slots = json.loads(re.search(r'const slot = (\[[0-9,]+\]);',js)[1])
records = json.loads((tools/'native_player_parameters.json').read_text())
assert sorted(slots)==list(range(1,14))
assert all(p[slots[p[0]]] == 2 for p in records.values())
print('Position records:',len(records))
stat_editor.validate({'17':127})
try:
    stat_editor.validate({'17':128})
except ValueError:
    pass
else:
    raise AssertionError('128 wraps')
p = [0]*147
p[0]=9
values = dict(parameters={'17':127},foot={'42':0,'43':1,'45':3},positions={'0':12,'1':2})
q = TP.project_parameters(p,values)
assert (q[17],q[42],q[43],q[45],q[0],q[1]) == (127,0,1,3,12,2)
P.skills={'7':list(range(10))}
v={'id':7,'parameters':p,'additional_skill_id':list(range(10,20))}
out=P.project(v)
assert out['innate_skills']==P.skills['7'] and out['additional_skill_id']==v['additional_skill_id']
assert sum(out['parameters'][k] for k in P.editor.FLAGS)==10 and 'innate_skills' not in v
print('Stats, foot, 10+10 projection passed')
with tempfile.TemporaryDirectory() as tmp:
    T.CFG=Path(tmp)/'test.json'
    F.DATA=Path(tmp)
    F.REG=F.DATA/'test-faces.json'
    card=next(iter(F.FIXED.values()))[0]
    F.handle(dict(rc30face='fixed_profile',card=card,profile='NR17'))
    assert F.handle(dict(rc30face='list'))['profiles'][card]=='NR17'
    assert F.MAX_GLB==64*1024*1024
    team=next(k for k in T.db()['teams'] if T._club_coach(k))
    coach=str(T._club_coach(team))
    T._save(dict(teams={team:dict(style=0,chemistry=50)},coaches={coach:dict(possession=92)}))
    assert T._row(team)['chemistry']==92
    assert (T._desired()[1][T.db()['coaches'][coach][0]]>>78)&127==92
    assert not U.blitz_targets()
    assert not any(W.apply_global(p.copy(),'7')[i] for i in (119,120))
    print('Coach precedence, face preset, shot and crossing flags passed')
    for count in (12,16):
        ids=W.config()['leagues']['518']['teams'][:count]
        s=dict(competition_id=518,team_id=ids[0],season=1,fixture=2)
        gen=lambda _: W.schedule(ids,3)
        rows=R._fixtures(gen,s)
        assert len(rows)==3*(count-1) and rows==R._fixtures(gen,s)
        pairs=collections.Counter()
        for n,row in enumerate(rows,1):
            assert row['fixture']==n
            matches=[(m['home_team_id'],m['away_team_id']) for m in row['match_list']]
            assert sorted(i for pair in matches for i in pair)==sorted(ids)
            pairs.update(tuple(sorted(pair)) for pair in matches)
        assert len(pairs)==count*(count-1)//2 and set(pairs.values())=={3}
        s['schedule_v2']=rows
        assert R._fixtures(lambda _:copy.deepcopy(rows),s)==rows
    sys.modules['my_league']=types.SimpleNamespace(state=lambda c:s, fixtures=lambda s:rows,
        _info_fixture=lambda s,r:(0,0,r[s['fixture']-1]['match_list'][0]))
    T._stores=lambda:[None]
    req=dict(rc30tac='days',competition=518,team=ids[0])
    view=T.handle(req)
    assert len(view['days'])==45 and view['days'][0]['locked']
    req.update(rc30tac='day_save',seasonKey=view['key'],fixture=2,mode=4)
    T.handle(req)
    assert T.day_weather(s,2)==4 and T.day_weather(dict(s,season=2),2)==0
    W.NATIVE_BRIDGE=types.SimpleNamespace(activate_context=lambda c:None,set_environment=lambda *a:1)
    W._environment_diagnostic=lambda **k:None
    cfg=W.config()['match_environment']
    env=W._prepare_environment(s)
    assert (env['weather'],env['time_zone'])==(cfg['rain_weather'],cfg['night'])
    for change in [dict(mode=5),dict(fixture=1),dict(seasonKey='stale')]:
        try:T.handle(dict(req,**change))
        except ValueError:continue
        raise AssertionError(change)
    T.handle(dict(req,mode=0))
    assert T.day_weather(s,2)==0
    print('Round robin, season preservation, weather and locks passed')

import myleague_editor_runtime as ML
from unittest.mock import patch
pid='7511'
edits={'skills':list(range(10)), 'tendencies':{'63':1,'69':1}}
card={'gameplayer_id':{'id':int(pid)},'parameters':p,
      'additional_skill_id':list(range(20,30)), 'additional_skill':list(range(20,30)),
      'is_skill_added':'YES'}
row={'competition':518,'id':pid,'parameters':{},'ui77_innate':True}
with patch.object(ML,'projection_rows',lambda:{pid:[row]}),patch.object(TP,'_profiles',{'518:'+pid:edits}):
    result=ML.project(card,518)
    assert result['innate_skills']==edits['skills']
    assert result['additional_skill']==result['additional_skill_id']==list(range(20,30))
    assert result['is_skill_added']=='YES'
    assert result['parameters'][63:70]==[1,0,0,0,0,0,1]
    assert ML.project(card,122)==card
    assert 'innate_skills' not in card
print('My League 10+10, CPU flags and competition isolation passed')

import rc25_settings as settings, transfer_editor as teams, myleague_73 as league
bayern=teams.validate_team(teams.source(127,122))
assert {p['id'] for p in bayern['roster']}==set(map(str,W.config()['native_rosters']['127']))
assert len(bayern['roster'])==22
for h,a in [(127,1),(1,127)]:
    rows=[]
    for _ in range(2):
        league.recover_opponent(rows,[dict(home_team_id=h,away_team_id=a,away_goals=2,home_goals=2)],1,
          dict(opp_goal_player_list=[dict(id=47287)]*2,opp_assist_player_list=[dict(id=138000)]),W.config()['native_rosters'])
    assert sum(x['goal'] for x in rows)==2 and sum(x['assist'] for x in rows)==1
speed=settings.speed
data={s['offset']:int(s['stock_bytes'],16) for s in speed['sites']}
def write(offset,value,*_):
    data[offset]=value
    return 0
for i,label in enumerate(speed['labels']):
    assert settings.apply_feature(speed,i,lambda o,n:data[o],write)['readback_verified']
print('Bayern, opponent goals, assists and speed settings passed')
