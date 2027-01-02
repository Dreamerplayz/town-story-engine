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
H=[15214479618,16103497571,83483811060915,98986249321859,105815102574582,16188665893,95060019567687,81345323348471,86140986607619,74692916709346,119537025570923,6187500468,85503193369415,76212244578392,16168990105,81459382297405,113453233484711,131345323348471]
for i in H:
    try: p=acc(i); a=np.load(p); print(i,len(a["f"]),str(a["at"]),np.round(a["v"].min(0),2),np.round(a["v"].max(0),2),str(a["t"])[-22:])
    except Exception as e: print(i,"no",repr(e)[:90])
