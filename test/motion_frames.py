"""Read every encoded joint in the display rig. No game, renderer, device or save required."""
import base64
from collections import Counter
from pathlib import Path
import json
import sys

import numpy as np


def unpack(raw):
    # The unsigned byte recurrence is modulo 256, including the two hip bytes.
    rows=np.frombuffer(base64.b64decode(raw,validate=True),np.uint8).reshape(-1,291)
    packet=np.cumsum(rows,axis=0,dtype=np.uint8)
    rotations=packet[:,:268].view(np.int8).reshape(-1,67,4).astype(np.float32)
    norms=np.linalg.norm(rotations,axis=2)
    if not np.all((norms>125.95)&(norms<128.05)):
        raise ValueError("Degenerate or invalid quantized rotation")
    hip=packet[:,268:270].copy().view("<i2").ravel()*.1
    if not np.all((-40<=hip)&(hip<=215)):
        raise ValueError("Invalid hip coordinate")
    return rotations/norms[:,:,None],hip


def landmarks(data,q,h):
    xyz=np.zeros((len(q),24,3))
    xyz[:,1,2]=h
    bind=np.array(data["bind"])[:24]
    for i,p in enumerate(data["parent"][:24]):
        if i<2:continue
        axis=q[:,p,:3]
        offset=bind[i]-bind[p]
        tmp=2*np.cross(axis,offset)
        xyz[:,i]=xyz[:,p]+offset+q[:,p,3:4]*tmp+np.cross(axis,tmp)
    return xyz


def audit(path):
    data=json.loads((path/"rc35-model.js").read_text().split("window.RC35Data=")[-1].strip(";\n"))
    action={k:group for group,clips in data["moves"].items() for k,_ in clips}
    sizes={k:n+1 for clips in data["library"].values() for k,n,_ in clips}
    galleries=json.loads((path/"rc34-poses.js").read_text().split("window.RC34Tracks=")[-1].strip(";\n"))
    assert len(galleries)==447
    counters=Counter()
    issues=[]
    for block in sorted(set(data["index"].values())):
        text=(path/f"rc35-rig-{block}.js").read_text()
        rows=json.loads(text.split(",",1)[1].removesuffix(");\n"))
        for key,raw in rows.items():
            q,h=unpack(raw)
            assert data["index"][key]==block and sizes.pop(key)==len(h),key
            counters["frames"]+=len(h)
            counters["tracks"]+=1
            if key in galleries:
                assert galleries[key][0]==len(h)-1,key
                counters["celebrations"]+=1
                counters["celebration frames"]+=len(h)
                begin,end=0,len(h)-1
            elif key in action:
                counters["actions"]+=1
                begin,end=data.get("windows",{}).get(key,(0,len(h)-1))
                assert 0<=begin<end<len(h),key
            else:continue
            # q and -q are the same orientation. Only flag possible edits for
            # review. A somersault or an intentional camera cut is not a failure.
            q=q[begin:end+1]
            dots=np.abs(np.einsum("ijk,ijk->ij",q[:-1],q[1:]))
            moving=dots[:,1:24]
            jump=np.abs(np.diff(h[begin:end+1]))
            peak=np.unravel_index(np.argmin(moving),moving.shape)
            angle=2*np.degrees(np.arccos(moving[peak].clip(0,1)))
            xyz=landmarks(data,q,h[begin:end+1])
            foot=np.minimum(xyz[:,20,2],xyz[:,23,2])
            bad=np.flatnonzero((foot<-17)|(xyz[:,7,2]<-9))
            if len(bad):
                print("Clipped",key,"frames",len(bad),"range",bad[0],bad[-1],"min",round(foot.min()))
            if angle>110 or jump.max()>40:
                cut=np.flatnonzero((moving.min(axis=1)<.57)|(jump>40))+1
                parts=[]
                for lo,hi in zip([0,*cut],[*cut,len(q)]):
                    poses=np.rint(q[lo:hi,1:24]*127).astype("i1")
                    still=len(np.unique(poses.reshape(len(poses),-1),axis=0))
                    height=h[begin+lo:begin+hi]
                    ref=int((np.abs(q[lo,1:24,3])>.9999).sum())
                    import hashlib
                    digest=hashlib.sha256(poses[0].tobytes()).hexdigest()[:6]
                    parts.append("%d-%d/%d/%d:%d/%d/%s"%(lo+begin,hi-1+begin,still,height.min(),height.max(),ref,digest))
                if key in ("0077","9004","0159","0134","0092","0082","0244"):
                    for i in np.unique(np.clip((cut[:,None]+np.arange(-4,5)).flatten(),0,len(q)-1)):
                        j=max(i-1,0)
                        print("Frame",key,i,"hip/head/ankle",*[round(x) for x in [h[i+begin],xyz[i,7,2],foot[i]]],"root xyzw",*(q[i,0]*100).round().astype(int),"large turns",int((moving[j,:]<.8).sum()))
                print("Take",key," ".join(parts[:20]))
                issues.append((key,int(begin+peak[0]+1),int(peak[1]+1),round(float(angle)),round(float(jump.max()))))
    assert not sizes and counters["frames"]==961137 and counters["celebrations"]==447
    print("All frames decoded",dict(counters))
    print("Possible cuts (clip, frame, joint, degrees, maximum hip change in cm)",len(issues))
    for item in issues[:40]:print("Review",*item)


if __name__=="__main__":audit(Path(sys.argv[1]))
