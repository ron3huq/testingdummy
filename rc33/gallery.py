"""Self-contained index of the generated uniform archive. No network or saved game required."""
import json
from pathlib import Path

def publish(textures,records):
    page=Path(__file__).with_name('gallery.html').read_text()
    rows=[]
    for info in records.values():
        row=info['row']
        players=[dict(name=info['names'][p['id']],number=p['shirt'],role=p['role'],
                     captain=p['id']==row['captain'],tasks=[i for i,v in enumerate(row['kickers']) if v==p['id']])
                 for p in row['roster']]
        item=dict(name=info['name'],kit=info['kit'],formation=info['formation'],players=players,
                  season=info.get('year','2018'),ref=info.get('reference'),missing=info['missing'],
                  extra=info.get('stand_in',{}))
        for side in ('home','away'):
            item[side]=json.loads((textures/str(info['kit'])/(side+'.json')).read_text())
        rows.append(item)
    (textures/'index.html').write_text(page.replace('__DATA__',json.dumps(rows,ensure_ascii=False).replace('<','\\u003c')))
