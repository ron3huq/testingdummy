"""Report the display model's joint axes and material bounds in centimetres."""
import json,base64,struct
from pathlib import Path
root=Path('assets/launcher')
data=json.loads((root/'rc35-model.js').read_text().split('window.RC35Data=')[-1].strip(';\n'))
print('Axes',json.dumps([[round(x,2) for x in point] for point in data['bind'][:54]+data['facebind']]))
print('Tree',data['parent'])
for part in data['parts']:
    if part['name']=='base':continue
    slots=base64.b64decode(part['slot'])
    coords=list(struct.iter_unpack('<hhh',base64.b64decode(part['pos'])))
    for slot in sorted(set(slots)):
        points=[v for s,v in zip(slots,coords) if s==slot]
        print('Bounds',part['name'],slot,len(points),[(min(a)/100,max(a)/100) for a in zip(*points)])
