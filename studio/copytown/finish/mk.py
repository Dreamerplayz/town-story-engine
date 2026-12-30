import sys
s=open(sys.argv[1]).read()
def r(a,b):
    global s
    assert a in s,a; s=s.replace(a,b,1)
r("N=2559","N=2480"); r("import cv2,re,sys","from light import source,fix,fr,cut\nimport cv2,re,sys"); r("crop=412:732:40:16","crop=412:732:78:21"); r("ST=309;","ST=137;")
r("f=cv2.resize(np.frombuffer(raw,np.uint8).reshape(732,412,3),","m=ST+3*k; f=np.frombuffer(raw,np.uint8).reshape(732,412,3) if source(m)==m else HOLD\n    f=cv2.resize(fix(f,m),")
r("\nn=0\n","\nHOLD=fr(cut[14]+11); n=0\n"); open("r.py","w").write(s)
