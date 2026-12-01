"""화면용 SRT 초안: 낭독 대본(narration-v2 source) + 보정 음성의 단어 시각(transcription.json) → captions.ko.srt.
표기 사전 caption-terms.ko.json 적용, 문장부호·호흡 쉼표 제거. 생성 뒤 모든 큐를 사람이(에이전트가) 대조·수정한다."""
import json, re, difflib, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
T = json.loads((HERE / 'narration-v2/local-short-window-v2/transcription.json').read_text(encoding='utf-8'))
terms = json.loads((HERE / 'caption-terms.ko.json').read_text(encoding='utf-8'))
pat = re.compile('|'.join(map(re.escape, sorted(terms, key=len, reverse=True))))
disp = lambda s: pat.sub(lambda m: terms[m[0]], s)
norm = lambda s: re.sub(r'[^0-9A-Za-z가-힣]', '', s)
END = 152.85
MAXC = 26
def chunks(line):
    parts = [p for p in re.split(r'(?<=[,.?!])\s+', line) if p]
    out = []
    for p in parts:
        if out and not re.search(r'[.?!]$', out[-1]) and len(disp(out[-1] + ' ' + p)) <= MAXC: out[-1] += ' ' + p
        else: out.append(p)
    res = []
    for p in out:
        while len(disp(p)) > MAXC:
            w = p.split(' '); best = None
            for i in range(1, len(w)):
                a = ' '.join(w[:i]); d = abs(len(disp(a)) - len(disp(p)) / 2)
                if len(disp(a)) <= MAXC and (best is None or d < best[0]): best = (d, i)
            i = best[1]; res.append(' '.join(w[:i])); p = ' '.join(w[i:])
        res.append(p)
    return res
def clean(s):
    s = disp(s)
    s = re.sub(r',(?=\s|$)', '', s); s = re.sub(r'[.!?…]+(?=\s|$)', '', s)
    return re.sub(r'\s+', ' ', s).strip()
# 검수 후 손으로 정한 끊기(줄 번호 → 큐 문구). 이어 붙이면 원문과 같아야 한다.
MANUAL = {
 4: ['그래서 쓰는 게 툴 콜링입니다.', '모델에게 도구의 이름과', '입력 형식을 알려 주는 거죠.'],
 9: ['인자도 따집니다.', '정수가 와야 할 자리에 트루가 오면,', '제이슨 문법은 멀쩡해도 거부합니다.', '파이썬에선 트루가', '정수 검사를 통과할 수 있거든요.'],
 11: ['도구가 늘어나면요?', '제품 검색, 재고 조회, 배송 조회.', '시스템마다 연결 코드를', '따로 짜야 할 수 있습니다.'],
 12: ['그래서 나온 게 엠씨피,', '도구를 같은 규격으로 잇는 표준입니다.', '툴 콜링을 대신하는 게 아니라,', '연결 층을 하나 더하는 거죠.'],
 13: ['AI 앱인 호스트 안에서,', '클라이언트가 서버에', '도구 목록을 묻고 실행을 요청하죠.'],
 25: ['다시 처음 질문.', '도구를 연결한 AI 비서라면,', '사십이를 계산한 건', '모델이 아니라 파이썬 함수입니다.'],
 26: ['모델은 요청하고,', '프로그램은 검증해서 실행하고,', '결과와 근거는 따로 확인한다.', '이 세 가지가 지켜질 때,', 'AI 비서는 도구를 믿고 쓸 수 있습니다.'],
}
START_FIX = {'도구를 같은 규격으로 잇는 표준입니다': 65.52}  # ASR이 "MCP"를 다음 큐 첫 단어로 붙임
cues = []
for li, seg in enumerate(T['segments'], 1):
    W = seg['words']; line = seg['script']; cs = MANUAL.get(li) or chunks(line)
    assert norm(''.join(cs)) == norm(line), li
    S = norm(line); R = ''; own = []
    for i, w in enumerate(W):
        t = norm(w['text']); R += t; own += [i] * len(t)
    m = {}
    for a0, b0, n in difflib.SequenceMatcher(None, S, R, autojunk=False).get_matching_blocks():
        for q in range(n): m[a0 + q] = b0 + q
    pos = 0; starts = []
    for ch in cs:
        q = pos - 1
        while q >= 0 and q not in m: q -= 1
        idx = own[m[q]] + 1 if q >= 0 else 0
        idx = min(idx, len(W) - 1)
        if starts and idx <= starts[-1]: idx = min(starts[-1] + 1, len(W) - 1)
        starts.append(0 if pos == 0 else idx); pos += len(norm(ch))
    for k, ch in enumerate(cs):
        a = starts[k]; b = (starts[k + 1] - 1) if k + 1 < len(cs) else len(W) - 1
        b = max(a, b)
        st = seg['start'] if k == 0 else W[a]['start']
        cues.append([st, W[b]['end'] + 0.25, clean(ch), ''.join(w['text'] for w in W[a:b + 1]).strip()])
for c in cues:
    if c[2] in START_FIX: c[0] = START_FIX[c[2]]
for i in range(len(cues) - 1): cues[i][1] = min(cues[i][1], cues[i + 1][0] - 0.02)
cues[-1][1] = min(cues[-1][1] + 0.6, END)
def ts(x):
    ms = round(x * 1000); h, ms = divmod(ms, 3600000); m_, ms = divmod(ms, 60000); s, ms = divmod(ms, 1000); return f"{h:02}:{m_:02}:{s:02},{ms:03}"
out = sys.argv[1] if len(sys.argv) > 1 else str(HERE / 'captions.draft.srt')
Path(out).write_text('\n'.join(f"{i}\n{ts(a)} --> {ts(b)}\n{t}\n" for i, (a, b, t, _) in enumerate(cues, 1)), encoding='utf-8')
for i, (a, b, t, r) in enumerate(cues, 1): print(f'{i:2} {a:7.2f}-{b:7.2f} {b-a:4.1f}s | {t} || {r}')
