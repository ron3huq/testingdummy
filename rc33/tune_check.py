"""Run production tuning logic on synthetic, local byte buffers with no Android process."""
import io, json, sys, tempfile, types
from pathlib import Path
from unittest.mock import patch

tools = Path(sys.argv[1]).resolve()
sys.path.insert(0,str(tools))
import rc30_tune as tune, rc30_tactics as tactics

class Memory(io.BytesIO):
    def __exit__(self,*args):
        return False

def test(root):
    tune.CFG=root/'tune.json'
    tune.SEEN=root/'seen.json'
    tune.SEEN_ALL=root/'all.json'
    tactics.CFG=root/'tactics.json'
    def save(**kw):
        return tune.handle(dict(rc30tune='batch',**kw))
    def reset():
        assert set(tune.handle(dict(rc30tune='reset'))['values'].values())=={1}
    reset()
    for g in tune.spec():
        for key in ['lo','hi']:
            assert save(quick={g['key']:g[key]})['values'][g['key']]==g[key]
            reset()
    cat={t['key']:t for t in tune.catalogue()}
    def table(k):return cat[k]['vt']
    def key(k):return int(table(k),16)
    assert len(cat)==19
    values={t['vt']:{str(f[0]):f[3] for f in t['fields'] if len(f)>3} for t in cat.values()}
    assert sum(map(len,values.values()))==1464
    save(tables=values)
    reset()
    original=tune.CFG.read_bytes()
    for bad in [{table('trap'):{'456':1}}, {table('shoot'):{'352':8,'348':7}},
                {table('ball'):{'740':float('nan')}}, {'bad':{'1':1}}]:
        try:save(quick={'press':1.25},tables={table('trap'):{'460':0.18},**bad})
        except ValueError:pass
        else:raise AssertionError(bad)
        assert tune.CFG.read_bytes()==original
    print('19 tables, 1464 catalogue values, 112 slider endpoints, atomic rejection OK')
    mem=Memory()
    base=4096
    for n,t in enumerate(cat.values(),1):
        vt=int(t['vt'],16)
        address=n*100000
        tune.OBJS[vt]=[address]
        mem.seek(address)
        mem.write((base+vt).to_bytes(8,'little')+bytes(t['size']-8))
        for f in t['fields']:
            mem.seek(address+f[0])
            mem.write(tune._pack(f[3] if len(f)>3 else 0,f[2]))
    def read(k,off):
        mem.seek(tune.OBJS[key(k)][0]+off)
        return tune._unpack(mem.read(4),0,'f')
    allowed,extra=tune._allowed()
    wanted=allowed|extra
    plan={}
    expected={}
    for t in cat.values():
        vt=t['vt']
        for f in t['fields']:
            if (vt,str(f[0])) not in wanted:continue
            o,n,k,g=f[:4]
            lo,hi=tune.edit_range(f,g,t.get('info',{}).get(str(o),''))
            if (vt,str(o)) in extra:lo,hi=g*.9,g*1.1
            # Per-frame friction is already close to 1. Scale both ends down
            # together to preserve ordering, even when Max is near its ceiling.
            if k=='f':
                val=g*(.999 if lo==.9 else 1.01) if g else min(.01,hi)
                if val>hi:val=max(lo,g*.99)
                val=max(lo,min(val,hi))
            else:
                val=g+1 if g+1<=hi else g-1
            assert val!=g and lo<=val<=hi,(n,k,g,val,lo,hi)
            plan.setdefault(vt,{})[str(o)]=val
            expected[t['key'],o]=(g,val,k)

    assert len(expected)==941
    maxima={str(f[0]):f[3] for f in cat['shoot']['fields'] if 'powerfullShootGageMax' in f[1]}
    assert len(maxima)==12
    adjusted={off:round(v*1.05,4) for off,v in maxima.items()}
    save(quick={'shot_dy':1.1,'touchgap':0.94,'ball_dip_drop':1.25,'cross_curve':1.12},
         tables={table('shoot'):{'348':27.5,**adjusted}})
    def expect(k,off,v):
        assert abs(read(k,off)-v)<1e-4,(k,off,read(k,off),v)
    class Done(BaseException):pass
    steps=[]
    def cycle(_):
        assert tune._status['state']=='APPLIED',tune._status
        steps.append(tune._status['checked'])
        if len(steps)==1:
            for off,v in adjusted.items():expect('shoot',int(off),v)
            expect('shoot',348,27.5)
            expect('shoot',176,29.15)
            expect('ball',740,0.8)
            expect('trap',460,0.141)
            reset()
        elif len(steps)==2:
            for off,v in maxima.items():expect('shoot',int(off),v)
            expect('shoot',348,28)
            expect('shoot',176,26.5)
            expect('ball',740,1)
            expect('trap',460,0.15)
            save(tables=plan)
        else:
            for (k,off),(g,v,kind) in expected.items():
                mem.seek(tune.OBJS[key(k)][0]+off)
                got=tune._unpack(mem.read(4),0,kind)
                target=v if len(steps)==3 else g
                assert abs(got-target)<max(1e-6,1e-6*abs(target)),(k,off,got,target)
            if len(steps)==3:reset()
            else:raise Done()
    with patch.dict(sys.modules,{'rc30_ball':types.SimpleNamespace(_mod_ready=lambda:True)}), \
         patch.object(tune,'_base',lambda:base), patch.object(tune,'_match_hint',lambda:False), \
         patch.object(tactics,'_open_mem',lambda:mem), patch.object(tactics,'lowprio',lambda:None), \
         patch.object(tune,'_wait',cycle):
        try:tune._worker()
        except Done:pass
    assert len(steps)==4 and min(steps)>0,tune._status
    print('941 editable fields, simulated readback and reset OK',steps)

with tempfile.TemporaryDirectory() as tmp:
    test(Path(tmp))
