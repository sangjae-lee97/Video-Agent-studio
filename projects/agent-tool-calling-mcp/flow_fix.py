"""Flow 채택본 편집 보정(원본 보존 → flowfix/Fxx_1080p.mp4, 영상만).
공통: 우하단 반짝이 워터마크 delogo(x1696 y856 w86 h88).
F01 샷1(0-70): 티켓의 중복 "12 + 30"·의미 없는 작은 글자 제거(아래 "12 + 30"만 남김, fix_f01b.py 결과)
F02 샷1(0-58): 왼쪽 위 얼굴 일부 → 1.18배 확대(오른쪽 아래 기준)
F07 샷3(103-189): 티켓 아래 작은 의미 없는 글자 흐림"""
import subprocess, numpy as np, cv2
W,H=1920,1080
def read(p):
    raw=subprocess.run(['ffmpeg','-v','error','-i',p,'-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    return np.frombuffer(raw,np.uint8).reshape(-1,H,W,3).copy()
def write(fr,out,extra=''):
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-',
        '-vf','delogo=x=1696:y=856:w=86:h=88'+extra,'-c:v','libx264','-crf','14','-preset','slow','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
    for f in fr: p.stdin.write(f.tobytes())
    p.stdin.close(); assert p.wait()==0
import sys
for k in (sys.argv[1:] or ['F01','F02','F03','F04','F05','F06','F07']):
    fr=read(f'/home/claude/flow/{k}.mp4')
    if k=='F01':
        fr[:71]=np.load('/home/claude/ff/f01_fixed_frames.npy')
    if k=='F02':
        for i in range(0,59):
            fr[i]=cv2.resize(fr[i][165:1080,293:1920],(W,H),interpolation=cv2.INTER_CUBIC)
    if k=='F07':
        for i in range(103,len(fr)):
            r=fr[i][350:416,1104:1334]; fr[i][350:416,1104:1334]=cv2.GaussianBlur(r,(0,0),7)
    write(fr,f'/home/claude/flowfix/{k}_1080p.mp4',",delogo=x=1652:y=812:w=108:h=108:enable='lt(n\\,59)'" if k=='F02' else ''); print('ok',k,len(fr))
