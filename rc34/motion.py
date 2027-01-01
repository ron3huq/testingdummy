"""Read primary V19.1 animation tracks into a small anonymous joint preview.

Local generation only. Requires the user's APK and the matching rc30_iostore reader
on PYTHONPATH. No APK, textures, faces or raw animation assets in the output.
"""
import base64
import json
import re
import zlib
import struct
import sys
import tempfile
import zipfile
from pathlib import Path

import numpy as np

# First 24 bones on SKEL_Body. Missing animation components default to identity.
PARENT = [-1,0,1,2,3,4,5,6,4,8,9,10,4,12,13,14,1,16,17,18,19,17,21,22]


def read_track(body, offset, frames, rotation, linear_count=None):
    result = np.zeros((frames, 3))
    if offset < 0:
        return result
    if linear_count is None:
        h, = struct.unpack_from('<I', body, offset)
        fmt, flags, count = h >> 28, (h >> 24) & 15, h & 0xffffff
        timed = flags & 8
        axes = [i for i in range(3) if flags & (1 << i)]
        offset += 4
    else:
        count, axes, fmt, timed = linear_count, [0,1,2], 1, linear_count > 1
    assert 0 < count <= frames and axes
    if fmt == 3 and not rotation:
        # IntervalFixed32NoW, stored min/range pairs, packed X10 Y11 Z11.
        bounds = np.frombuffer(body,'<f4',2*len(axes),offset).reshape(-1,2)
        offset += bounds.nbytes
        packed = np.frombuffer(body,'<u4',count,offset)
        q = np.column_stack([packed & 1023, (packed >> 10)&2047, packed >> 21])
        norm = (q - [511,1023,1023]) / [511,1023,1023]
        v = bounds[:,0] + bounds[:,1]*norm[:,axes]
        offset += packed.nbytes
    else:
        assert fmt in (1,2)
        v = np.frombuffer(body, '<f4' if fmt == 1 else '<u2', count*len(axes),offset).reshape(count,-1)
        offset += v.nbytes
        if fmt == 2:
            v = (v.astype(float)-32767)/32767 if rotation else v.astype(float)-255
    if count == 1 or count == frames:
        result[:,axes] = v
    else:
        times = (np.frombuffer(body, 'u1' if frames <= 255 else '<u2', count, (offset+3)&~3)
                 if timed else np.linspace(0,frames-1,count))
        assert (np.diff(times.astype(int))>0).all() and times[-1] < frames
        ticks = np.arange(frames)
        for j,axis in enumerate(axes):
            result[:,axis] = np.interp(ticks,times,v[:,j])
    return result


def decode(data, rig=None, parents=PARENT):
    frames, fmt, size, num, sc, strip, extra = struct.unpack_from('<7I', data, len(data)-28)
    assert fmt in (0x06060602,0x10001) and not sc and not extra
    stride = 2 if fmt == 0x06060602 else 4
    pos = data.rfind(b'AnimCompress_')-4
    start = pos-size-num*4
    assert 0 < start < pos and 1 < frames <= 1988
    n = num//stride
    # Some tracks have up to four extra curve names after the bone table.
    table = data.rfind(struct.pack('<5I',n,0,1,2,3),0,start)
    assert table > 0 and start-table-4-4*n in (12,20,28,36,44)
    tracks = struct.unpack_from('<%di'%n,data,table+4)
    assert len(set(tracks)) == n and set(range(len(parents))) <= set(tracks)
    offsets = struct.unpack_from('<%di'%num,data,start)
    body = data[start+num*4:pos]
    xyz = np.zeros((len(parents),frames,3))
    matrices = []
    for index,parent in enumerate(parents):
        p = tracks.index(index)*stride
        if stride==2:
            shift = read_track(body,offsets[p],frames,False)
            xyzq = read_track(body,offsets[p+1],frames,True)
        else:
            shift = read_track(body,offsets[p],frames,False,offsets[p+1])
            xyzq = read_track(body,offsets[p+2],frames,True,offsets[p+3])
        x,y,z = xyzq.T
        w = np.sqrt(np.maximum(0,1-(xyzq**2).sum(axis=1)))
        rot = np.array([[1-2*(y*y+z*z),2*(x*y-w*z),2*(x*z+w*y)],
                        [2*(x*y+w*z),1-2*(x*x+z*z),2*(y*z-w*x)],
                        [2*(x*z-w*y),2*(y*z+w*x),1-2*(x*x+y*y)]]).transpose(2,0,1)
        if parent >= 0:
            xyz[index] = xyz[parent] + np.einsum('ijk,ik->ij',matrices[parent],shift)
            rot = matrices[parent] @ rot
        else:
            xyz[index] = shift
        matrices.append(rot)
    # Follow the pelvis on the pitch, retaining jump height and body rotation.
    xyz[:,:,:2] -= xyz[1:2,:,:2].copy()
    if rig is not None:
        rig(np.asarray(matrices).transpose(1,0,2,3), xyz.transpose(1,0,2))
    # Retain major landmarks and a direction for each boot and glove.
    tips = [xyz[i]+matrices[i][:,:,0]*length for i,length in ((20,15),(23,15),(11,10),(15,10))]
    return np.concatenate((xyz[:24],np.array(tips)),axis=0).transpose(1,0,2)


JOINTS = [1,4,5,7,9,10,11,13,14,15,18,19,20,21,22,23,24,25,26,27]
CHAIN = [0,0,1,2,2,4,5,2,7,8,0,10,11,0,13,14,12,15,6,9]


def pack(data, rig=None):
    a = decode(data, rig.capture if rig else None, rig.parents if rig else PARENT)[:,JOINTS,:]
    frames = len(a)
    # The V19.1 source sequences use 30 FPS. Sample every other frame including the end.
    times = np.linspace(0,frames-1,(frames+2)//2)
    left = np.floor(times).astype(int)
    u = (times-left)[:,None,None]
    xyz = a[left]*(1-u)+a[np.ceil(times).astype(int)]*u
    xyz = np.round(xyz*100)/100
    delta = np.rint((xyz-xyz[:,CHAIN,:])*2)
    assert np.isfinite(delta).all() and abs(delta).max()<=127
    # Pelvis vertical position in cm. X/Y followed by the camera.
    h = np.rint(xyz[:,0,2])
    # For extreme stage effects keep a usable camera by following excess vertical travel.
    if h.min() < -40 or h.max() > 215:
        h = np.clip(h,0,215)
    raw = np.column_stack([h+40,delta[:,1:].reshape(len(h),-1)]).astype('i1').tobytes()
    return [frames-1,base64.b64encode(raw).decode('ascii')]


def read_strings(data):
    header=struct.unpack_from('<15I',data)
    ends=(0,)+struct.unpack_from('<%dI'%header[1],data,header[8])
    base=header[13]
    assert ends[-1]+base==len(data)
    return [data[base+a:base+b].decode('utf-8') for a,b in zip(ends,ends[1:])]


def scene_links(cpk,previews,choices):
    """Follow the V19.1 player field lookup, not the order of the string lists."""
    import rc30_cpk
    _,files,blob=rc30_cpk.read(str(cpk))

    def get(name):
        entry,=[item for item in files if item['name'].endswith('/'+name)]
        raw=blob[entry['off']:entry['off']+entry['size']]
        return zlib.decompress(raw[16:]) if raw[4:8]==b'WESYS' else raw

    data=get('table_seamlessGoal.bin')
    fixed=read_strings(get('table_goal.bin'))
    names=read_strings(data)
    header=struct.unpack_from('<15I',data)
    count,=struct.unpack_from('<H',data,header[11])
    max_goal,max_special=struct.unpack_from('<2H',data,header[11]+2*(count+1))
    assert (count,max_goal,max_special)==(522,342,50)
    # Each of 522 scenes has two names and six 32-bit fields. The next
    # array maps Goal IDs 0..342, then Special 1..50 to one-based scene rows.
    base=header[10]
    lookup=struct.unpack_from('<%dI'%(max_goal+max_special+1),data,base+count*24)
    assert lookup[0]==0
    fixed_refs={}
    for row in range(count):
        ref,=struct.unpack_from('<I',data,base+row*24+8)
        fixed_refs.setdefault(ref,[]).append(row)
    out={}
    for field,items in choices.items():
        out[field]={}
        for item in items:
            index=item['id']
            if index==0:
                continue
            row=lookup[index+(max_goal if field=='60' else 0)]-1
            assert 0<=row<count
            name=names[row*2]
            assert re.fullmatch('GOAL_CELEBRATE_[0-9]{4}',name)
            code=name[-4:]
            ref,=struct.unpack_from('<I',data,base+row*24+8)
            variants=sorted(k for k in previews if k[:4]==code)
            # Two memorial names have no primary file. Retain their distinct
            # scene name, with a reference preview of the shared fixed demo.
            if not variants and len(fixed_refs[ref])==2:
                other,=[r for r in fixed_refs[ref] if r!=row]
                sibling=names[other*2][-4:]
                variants=sorted(k for k in previews if k[:4]==sibling)
            out[field][index]=dict(scene=code,clips=variants)
            if field=='59' and index==212:
                assert row==211 and name=='GOAL_CELEBRATE_0460' and ref==0x300e1
                assert fixed[(ref&0xffff)-1]==name+'_FIX'
    assert out['59'][109]['clips']==['0279']
    assert out['59'][212]['clips']==['0460']
    assert out['59'][220]['clips']==['0574']
    assert out['60'][14]['scene']=='0401'
    missing=[(k,i) for k,items in out.items() for i,x in items.items() if not x['clips']]
    assert missing==[('59',128)],missing
    print('Scene lookup',[(k,len(items)) for k,items in out.items()],'without a clip',missing)
    return out


def generate(apk,output,rig=None):
    import rc30_cpk
    choices=json.loads(Path(rc30_cpk.__file__).with_name('celebration_choices.json').read_text())
    from rc30_iostore import Toc
    with tempfile.TemporaryDirectory() as tmp:
        with zipfile.ZipFile(apk) as z:
            cpk=z.extract('assets/dt220_mobile_all.cpk',tmp)
            for ext in ['utoc','ucas']:
                z.extract('assets/pc0010_mobile_and.'+ext,tmp)
        toc=Toc(str(Path(tmp)/'assets/pc0010_mobile_and.utoc'))
        previews={}
        for name,i in toc.files.items():
            m=re.search(r'/A_dml_goal_celebrate_(\d{4}(?:_[A-F1-4])?)\.uasset$',name,re.I)
            if not m:
                continue
            code=m[1].replace('_','')
            assert code not in previews
            try:
                previews[code]=pack(toc.read(i),rig)
                if rig:rig.save(code)
            except Exception as exc:
                raise ValueError(code) from exc
        links=scene_links(cpk,previews,choices)
        if rig:rig.references(toc,decode)
    print('Preview tracks',len(previews),'scenes',len({k[:4] for k in previews}))
    assert len(previews)>=407 and '0109' in previews
    output.write_text('window.RC34Links='+json.dumps(links,sort_keys=True,separators=(',',':'))+
                      ';\nwindow.RC34Tracks='+json.dumps(previews,sort_keys=True,separators=(',',':'))+';\n')


if __name__=='__main__':
    generate(Path(sys.argv[1]),Path(sys.argv[2]))
