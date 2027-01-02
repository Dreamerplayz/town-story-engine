import json,sys,os,io
R="/home/user/cocajolaoffical/town-story-engine"; sys.path[:0]=[R,"/tmp/claude-0/s/579139748297/scratchpad/ref3"]; os.chdir("/tmp/claude-0/s/579139748297/scratchpad/ref3")
from q import raw,tex,P
from rbx import rbxm; from rbx.mesh import parse_mesh
import numpy as np, re
from PIL import Image
D="/tmp/claude-0/s/579139748297/scratchpad/hair/"
num=lambda s:int(re.findall(r"\d{4,}",str(s))[-1])
def png(i):
    p=D+"t%d.png"%i
    if not os.path.exists(p): Image.open(io.BytesIO(raw(i))).convert("RGBA").save(p)
    return p
def acc(i):
    p=D+"a%d.npz"%i
    if not os.path.exists(p):
        h=rbxm.load(raw(i))[0].find(name="Handle"); a=next(c for c in h.children if c.class_name=="Attachment")
        pos,rot=a.props.get("CFrame",((0,0,0),rbxm.IDENT)); sm=h.find("SpecialMesh")
        pr=sm.props if sm is not None else h.props
        m=parse_mesh(raw(num(pr["MeshId"]))); v=np.array(m["verts"],float)[:,:3]
        if sm is not None: v=v*np.array(pr.get("Scale",(1,1,1)))+np.array(pr.get("Offset",(0,0,0)))
        else:
            sz=np.array(h.props.get("size",h.props.get("Size",(1,1,1)))); ini=h.props.get("InitialSize"); v=v*(sz/np.array(ini)) if ini else v
        ro=np.array(rot).reshape(3,3); v=(v-np.array(pos))@ro          # handle -> attachment
        t=pr.get("TextureId") or pr.get("TextureID"); 
        try: t=png(num(t))
        except Exception: t=""
        np.savez(p,v=v,f=np.array(m["faces"])[:,:3],u=np.array(m["uvs"],float)[:,:2],t=t,at=a.name)
    return p

from cat import raw as raw

import struct,DracoPy
_pm=parse_mesh
def parse_mesh(b):
    try: return _pm(b)
    except Exception: pass
    assert b[:12] in (b"version 6.00",b"version 7.00"),b[:12]; p=13
    while p<len(b):
        n,ver,size=b[p:p+8],*struct.unpack("<II",b[p+8:p+16]); d=b[p+16:p+16+size]; p+=16+size
        if n==b"COREMESH" and ver==2:
            k=struct.unpack("<I",d[:4])[0]; m=DracoPy.decode(d[4:4+k]); uv=m.tex_coord; return dict(verts=np.asarray(m.points),faces=np.asarray(m.faces).reshape(-1,3),uvs=np.asarray(uv)[:,:2])
        if n==b"COREMESH": nv=struct.unpack("<I",d[:4])[0]; V=np.frombuffer(d[4:4+40*nv],dtype="<f4").reshape(nv,10); nf=struct.unpack("<I",d[4+40*nv:8+40*nv])[0]; return dict(verts=V[:,:3],faces=np.frombuffer(d[8+40*nv:8+40*nv+12*nf],dtype="<u4").reshape(-1,3),uvs=V[:,6:8])
    raise Exception("no mesh")
H=[83483811060915,98986249321859,81345323348471,86140986607619,76212244578392,81459382297405]
for i in H:
    try: p=acc(i); a=np.load(p); print(i,len(a["f"]),str(a["at"]),np.round(a["v"].min(0),2),np.round(a["v"].max(0),2),str(a["t"])[-22:])
    except Exception as e: print(i,"no",repr(e)[:90])
