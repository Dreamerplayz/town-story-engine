import json,sys,os,io
R="/home/user/cocajolaoffical/town-story-engine"; sys.path[:0]=[R,"/tmp/claude-0/s/579139748297/scratchpad/ref3"]; os.chdir("/tmp/claude-0/s/579139748297/scratchpad/ref3")
from q import raw,tex,P
from rbx import rbxm; from rbx.mesh import parse_mesh
import numpy as np, re
from PIL import Image
D="/tmp/claude-0/s/579139748297/scratchpad/cast/"
C=json.load(open(D+"cast.json"))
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
def one(n):
    c=C[n]; o={"skin":c["skin"],"acc":[]}
    for k in ("shirt","pants"):
        try: o[k]=png(tex(c[k]))
        except Exception as e: o[k]=""; print(n,k,repr(e)[:90])
    for a in c["acc"]:
        try: o["acc"].append(acc(a))
        except Exception as e: print(n,a,repr(e)[:120])
    return n,o
json.dump(dict(P(5).map(one,C)),open(D+"ready.json","w"))
