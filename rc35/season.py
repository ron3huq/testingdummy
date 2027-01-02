# App-private preference. Only the season creation callback reads this selection.
def _season_file():
    from pathlib import Path
    return Path(__file__).resolve().parents[2]/'outputs'/'rc354-next-season.json'

def season_picker(req):
    import json
    import myleague_worlds as worlds
    cfg=worlds.config()
    choices=[]
    for cid in (113,518):
        row=cfg['leagues'][str(cid)]
        teams=[]
        for tid in row['teams']:
            rec=worlds.era(tid,cid)
            name=rec['name'] if rec else cfg['team_names'].get(str(tid),{}).get('name')
            if not name:
                try:
                    import ziru_data
                    name=ziru_data.team_names().get(str(tid),{}).get('name')
                except ImportError:pass
                name=name or str(tid)
            teams.append(dict(id=int(tid),name=name,added=bool(rec and cid==518)))
        choices.append(dict(id=cid,name=row['name'],teams=teams))
    path=_season_file()
    def valid(option):
        return isinstance(option,dict) and any(option==dict(competition=c['id'],team=t['id'])
            for c in choices for t in c['teams'])
    if 'selection' in req:
        value=req['selection']
        if value is None:path.unlink(missing_ok=True)
        elif not valid(value):raise ValueError('Select a team from this league.')
        else:
            path.parent.mkdir(parents=True,exist_ok=True)
            tmp=path.with_suffix('.tmp')
            tmp.write_text(json.dumps(value))
            tmp.replace(path)
    try:chosen=json.loads(path.read_text())
    except (ValueError,OSError):chosen=None
    return dict(leagues=choices,selection=chosen if valid(chosen) else None)

def selected_season(s,cfg,fixtures):
    if not isinstance(s,dict) or s.get('played') or s.get('active') or s.get('schedule_v2') or s.get('completed'):
        return False
    if int(s.get('fixture') or 1)>1 or not _season_file().exists():return False
    selected=season_picker({})['selection']
    if not selected:return False
    cid=selected['competition']
    ids=list(cfg['leagues'][str(cid)]['teams'])
    trial=dict(s,competition_id=cid,team_id=selected['team'],competition_teams=ids)
    draw=fixtures(trial)
    if len(draw)!=19*cfg['leagues'][str(cid)]['legs']:raise ValueError('Invalid season length')
    for day in draw:
        teams=[m[k] for m in day['match_list'] for k in ('home_team_id','away_team_id')]
        if sorted(teams)!=sorted(ids):raise ValueError('Invalid matchday')
    trial['schedule_v2']=draw
    _season_file().unlink()
    s.update(trial)
    return True
