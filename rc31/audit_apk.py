"""Offline check. Arguments: unpacked gateway tools folder, V19.1 APK, V32-r2 APK, V9+ resource APK."""
import csv, hashlib, json, pathlib, struct, sys, tempfile, zipfile, zlib
tools, v19, v32, resources = map(pathlib.Path,sys.argv[1:])
sys.path.insert(0,str(tools.resolve()))
import rc30_cpk
with zipfile.ZipFile(resources) as z:
    manifest=z.read('assets/resource-bootstrap/manifest.tsv').decode().splitlines()[1:]
    with z.open('assets/resource-bootstrap/resources.zip') as stream, zipfile.ZipFile(stream) as nested:
        assert len(manifest)==len(nested.namelist())==183
        for line in manifest:
            size,h,key=line.split('\t')
            data=nested.read(key)
            assert len(data)==int(size) and hashlib.sha256(data).hexdigest()==h,key
with zipfile.ZipFile(v19) as a, zipfile.ZipFile(v32) as b:
    for name in ['lib/arm64-v8a/libUE4.so','assets/dt270_mobile_all.cpk']:
        with a.open(name) as x,b.open(name) as y:
            h=hashlib.file_digest(x,'sha256').hexdigest()
            assert h==hashlib.file_digest(y,'sha256').hexdigest()
            print(name,h)
    with tempfile.TemporaryDirectory() as tmp:
        _,rows,content=rc30_cpk.read(a.extract(name,tmp))
tables={}
for entry in rows:
    if pathlib.Path(entry['name']).name not in ('constant_player.bin','constant_team.bin','constant_match.bin'):
        continue
    start=entry['off']
    b=content[start:start+entry['size']]
    if b[3:8]==b'WESYS':
        b=zlib.decompress(b[16:])
    for i in range(struct.unpack_from('<I',b)[0]):
        pos,size,name=struct.unpack_from('<III',b,8+i*12)
        name=b[name:b.index(b'\x00',name)].decode()
        tables[name]=b[pos:pos+size]
import csv
cat={g['key']:g for g in json.load(open(tools/"rc30_tune_all.json"))}
out=[]
def match(k,object_name,locations):
 b=tables[object_name+'.o']
 for f,offset in zip(cat[k]['fields'],locations,strict=True):
  if offset is None:continue
  val=struct.unpack_from('<'+('B' if f[2]=='b' else f[2]),b,offset)[0]
  ok=abs(val-f[3])<1e-4
  out.append([k,object_name,f[1],val,f[3],ok])
  if not ok:print(out[-1])
def direct(k,name):
 match(k,name,[f[0]-8 for f in cat[k]['fields']])
direct('team','basePosition')
direct('act','userPlayTendencyTest')
sizes=[6]*7+[3,4]+[6]*6+[3]+[6]*6
match('shoot','shoot',[struct.unpack_from('<I',tables['shoot.o'],4*i)[0]+4*j for i,n in enumerate(sizes) for j in range(n)])
for k,name,d in [('trap','trap',{452:976,460:992,464:996,468:1000,472:1004,476:1008,484:1024,488:1028}),('ball','ball',{732:244,736:248,740:252,744:256}),('cross','centering',{8:0,12:4,16:8,20:12}),('feint','ballplayer',{8:16,12:20,16:24})]:
 match(k,name,[d.get(f[0]) for f in cat[k]['fields']])
print(len(out),sum(v[-1]for v in out))
with open('verified.csv','w')as f:
 w=csv.writer(f);w.writerow(['group','object','field','apk','catalogue','match']);w.writerows(out)
assert len(out)==384 and all(v[-1] for v in out)
