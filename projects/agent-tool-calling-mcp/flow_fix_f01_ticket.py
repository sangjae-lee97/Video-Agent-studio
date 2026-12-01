import subprocess, numpy as np, cv2, json
W,H=1920,1080
def read(p):
    raw=subprocess.run(['ffmpeg','-v','error','-i',p,'-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    return np.frombuffer(raw,np.uint8).reshape(-1,H,W,3).copy()
fr=read('/home/claude/flow/F01.mp4')
B={int(k):v for k,v in json.load(open('f01_boxes.json')).items()}; B[0]=B[1]
X0,Y0,X1,Y1=380,450,1000,1080
for i in [j for j in range(0,71) for _ in range(2)]:
    f=fr[i]; reg=f[Y0:Y1,X0:X1].copy()
    hsv=cv2.cvtColor(reg,cv2.COLOR_RGB2HSV); g=cv2.cvtColor(reg,cv2.COLOR_RGB2GRAY)
    med=cv2.medianBlur(g,41); smed=cv2.medianBlur(hsv[...,1],41)
    paper=((med>90)&(smed<42)).astype(np.uint8)
    _,x,y,w,h=B[i]
    n,lab,st,_=cv2.connectedComponentsWithStats(paper)
    cx,cy=x+w//2-X0,y+h//2-Y0
    paper=(lab==lab[min(cy,lab.shape[0]-1),min(cx,lab.shape[1]-1)]).astype(np.uint8)
    paper=cv2.erode(paper,np.ones((15,15),np.uint8))
    text=(paper>0)&(g.astype(int)<med.astype(int)-16)
    _,x,y,w,h=B[i]; p=14
    kx0,ky0=x-p-X0,y-p-Y0
    text[max(0,ky0):ky0+h+2*p, max(0,kx0):kx0+w+2*p]=False
    m=cv2.dilate(text.astype(np.uint8)*255,np.ones((9,9),np.uint8))
    fr[i][Y0:Y1,X0:X1]=cv2.inpaint(reg,m,6,cv2.INPAINT_TELEA)
np.save('/home/claude/ff/f01_fixed_frames.npy',fr[:71])
for i in (3,35,69):
    cv2.imwrite(f'chk_{i}.png',cv2.cvtColor(fr[i][450:1080,300:1000],cv2.COLOR_RGB2BGR))
