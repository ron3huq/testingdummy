"""Export per-card comparisons and a tuning index from the supplied RC30 data."""
import csv, sys, json
from pathlib import Path
tools = Path(sys.argv[1]).resolve()
sys.path.insert(0,str(tools))
import motion_editor as motion, rc30_tune as tune, rc30_tactics as tactics, stat_editor
dest = Path(sys.argv[2])
records=json.loads((tools/'native_player_parameters.json').read_text())
moves=motion.native_values()
with (dest/'Players.csv').open('w',encoding='utf-8-sig',newline='') as f:
    w=csv.writer(f)
    fields=[17,18,19,20,28,34,35,36,37,38,40]
    w.writerow(['Player','Card ID (text)','Role','Style 1','Style 2',*[stat_editor.LABELS[i] for i in fields],
                'Weak use','Left','Weak accuracy','Flags 63-69','Dipping','Blitz','Edged',*motion.FIELD_LABELS])
    for pid,donor in motion.donors().items():
        key=str(pid)
        if key not in records or donor['fold'] not in ('kingsley coman','lionel messi','gareth bale','cristiano ronaldo'):
            continue
        p=records[key]
        w.writerow([donor['name'],'ID '+key,tactics.POSITIONS[p[0]],*[tactics.PLAYSTYLES.get(p[i],p[i]) for i in (61,62)],
                    *[p[i] for i in fields],p[42],p[43],p[45],'-'.join(map(str,p[63:70])),p[103],p[120],p[119],*moves[key]])
with (dest/'Tuning.csv').open('w',encoding='utf-8-sig',newline='') as f:
    w=csv.writer(f)
    w.writerow(['Group','Field','Type','Catalogue value','Launcher min (estimated)','Launcher max (estimated)'])
    for group in tune.catalogue():
        for field in group['fields']:
            value=field[3] if len(field)>3 else None
            bounds=tune.edit_range(field,value) or ('','')
            w.writerow([group['key'],field[1],field[2],value,*bounds])
