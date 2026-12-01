import subprocess, numpy as np, cv2
W,H=1920,1080
def read(p):
    raw=subprocess.run(['ffmpeg','-v','error','-i',p,'-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    return np.frombuffer(raw,np.uint8).reshape(-1,H,W,3).copy()
fr=read('/home/claude/flow/F01.mp4')
tpl=cv2.cvtColor(fr[35][707:802,529:776],cv2.COLOR_RGB2GRAY)
boxes={}
for i in range(0,71):
    g=cv2.cvtColor(fr[i],cv2.COLOR_RGB2GRAY)
    best=None
    for s in np.linspace(.8,1.25,19):
        t=cv2.resize(tpl,None,fx=s,fy=s)
        win=g[450:1000,380:1000]
        r=cv2.matchTemplate(win,t,cv2.TM_CCOEFF_NORMED); _,sc,_,loc=cv2.minMaxLoc(r)
        if best is None or sc>best[0]: best=(sc,380+loc[0],450+loc[1],t.shape[1],t.shape[0])
    boxes[i]=best
for i in (0,10,20,35,50,70): print(i,[round(v,2) if isinstance(v,float) else v for v in boxes[i]])
import json; json.dump({k:[float(v[0])]+list(map(int,v[1:])) for k,v in boxes.items()},open('f01_boxes.json','w'))
