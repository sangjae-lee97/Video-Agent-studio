"""agent-tool-calling-mcp 본편 조립(자막 전): Flow 7개(편집 보정본 flowfix/) + 모션 16개(motion/out), narration-v2 보정 음성 + 끝 여운,
최종 마스터 alimiter(-1 dBFS). 클라우드 작업 공간 경로 기준(저장소에서는 FL/M/WAV만 바꾼다). Flow 소스는 모두 0프레임부터 사용."""
import json, subprocess, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'motion')); import scenes
FL = '/home/claude/flowfix/'; M = '/home/claude/mout/full/'
WAV = str(HERE / 'narration-v2/local-short-window-v2/narration_balanced.wav')
F = lambda t: round(t * 24)
plan = json.loads((HERE / 'production-plan.json').read_text(encoding='utf-8'))
seq = [(x['id'], FL + f"{x['id']}_1080p.mp4", F(x['start']), F(x['end']) - F(x['start']), 0) for x in plan['timeline'] if x['kind'] == 'flow']
seq += [(k, M + k + '.mp4', s, e - s, 0) for k, (s, e, _) in scenes.S.items()]
seq.sort(key=lambda x: x[2])
t = 0
for k, p, a, n, s in seq:
    assert a == t, (k, a, t); t += n
END = t; print('frames', END, END / 24)
args = ['ffmpeg', '-v', 'error', '-y']
for s in seq: args += ['-i', s[1]]
args += ['-i', WAV]; fl = []
for i, (k, p, a, n, s) in enumerate(seq):
    fl.append(f"[{i}:v]setpts=N/24/TB,fps=24,scale=1920:1080,setsar=1,format=yuv420p,tpad=stop_mode=clone:stop=2,trim=start_frame={s}:end_frame={s+n},setpts=PTS-STARTPTS[v{i}]")
fl.append(''.join(f'[v{i}]' for i in range(len(seq))) + f"concat=n={len(seq)}:v=1:a=0[v]")
fl.append(f"[{len(seq)}:a]alimiter=limit=0.891:level=false:attack=1:release=50,apad,atrim=end={END/24}[a]")
args += ['-filter_complex', ';'.join(fl), '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-r', '24',
         '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart', str(HERE / 'asm/nocap.mp4')]
subprocess.run(args, check=True)
with open(HERE / 'asm/edl.txt', 'w') as f:
    for k, p, a, n, s in seq: f.write(f"{k} {a/24:8.3f} {(a+n)/24:8.3f} {n} src+{s}\n")
