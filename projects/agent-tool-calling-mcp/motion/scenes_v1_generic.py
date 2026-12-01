"""AI 비서가 도구를 쓰는 법 — 모션그래픽 M01~M16 (메타포: 주방 티켓 레일, template-spec.md)

시각은 편 타임라인 절대 초. 음성: narration-v2/local-short-window-v2/narration_balanced.wav (151.377초).
단어 시각: narration-v2/local-short-window-v1/asr-words.json. 장면 구간: production-plan.json.
렌더(저장소 루트):
  python scripts/motion/render.py projects/agent-tool-calling-mcp/motion/scenes.py projects/agent-tool-calling-mcp/motion/out
"""
import math
from pathlib import Path

FX = (Path(__file__).resolve().parents[3] / 'scripts/motion/effects.js').read_text(encoding='utf-8')
FPS = 24
BG, STEEL, PAPER, INKC = '#1C1F22', '#B9C0C7', '#FAFAF7', '#1A1A1A'
BLU, AMB, GRN, RED, MUT, TXT = '#5AB8FF', '#FFA43A', '#3FCF8E', '#FF4D4D', '#7D868F', '#E9EDF0'
OFF = '#3A4046'

CSS_EXTRA = r"""
body{background:radial-gradient(1500px 700px at 50% -8%,#3A2C1E 0%,#1C1F22 58%);color:#E9EDF0}
body:before{content:'';position:absolute;inset:0;opacity:.07;
 background:repeating-linear-gradient(90deg,#9aa4ad 0 1px,transparent 1px 80px),repeating-linear-gradient(0deg,#9aa4ad 0 1px,transparent 1px 80px)}
.full{left:0;top:0;width:1920px;height:1080px}
.rail{left:0;top:58px;width:1920px;height:26px;background:linear-gradient(180deg,#E3E7EA 0%,#9AA2AA 45%,#6E767E 55%,#B9C0C7 100%);box-shadow:0 8px 18px #0008}
.stag{top:84px;padding:6px 16px 8px;background:linear-gradient(180deg,#C9CED3,#8E969E);color:#22272B;font-weight:900;font-size:22px;letter-spacing:3px;border-radius:0 0 3px 3px;white-space:nowrap}
.tk{position:absolute;background:#FAFAF7;color:#1A1A1A;font-family:'DejaVu Sans Mono',monospace;font-weight:700;padding:18px 22px 20px;box-shadow:0 14px 30px #0009}
.tk:after{content:'';position:absolute;left:0;right:0;bottom:-12px;height:12px;
 background:linear-gradient(-45deg,transparent 8px,#FAFAF7 0) 0 0/16px 12px repeat-x,linear-gradient(45deg,transparent 8px,#FAFAF7 0) 0 0/16px 12px repeat-x}
.tk .hd{font-size:18px;color:#6b6b6b;letter-spacing:2px;border-bottom:2px dashed #b9b9b9;padding-bottom:8px;margin-bottom:10px}
.tk .ln{white-space:nowrap;line-height:1.35}
.kr{font-family:'Noto Sans CJK KR',sans-serif}
.lbl{font-weight:900;white-space:nowrap}
.sub{font-weight:700;color:#7D868F;white-space:nowrap}
.zone{border-radius:6px;border:2px solid}
.lampc{width:54px;height:54px;border-radius:50%;box-shadow:inset 0 3px 8px #0009}
.box{border-radius:6px;background:#262B30;border:2px solid #4A525A}
.mono{font-family:'DejaVu Sans Mono',monospace;font-weight:700}
"""


def F(t):
    return round(t * FPS)


def scene(a, b, html, tag, js=''):
    rail = f'<div class="abs rail"></div><div class="abs stag" style="left:1560px">{tag}</div>'
    script = f'<script>{js}</script>' if js else ''
    return (F(a), F(b), f'<div class="abs full">{rail}{html}</div>{script}<script>{FX}</script>')


def show(t, d=.2):
    """t초에 d초 동안 나타남(위치 이동 없음)."""
    return f'data-kf="{t:.2f}:o=0;{t + d:.2f}:o=1"'


def showhide(t1, t2, d=.2):
    return f'data-kf="{t1:.2f}:o=0;{t1 + d:.2f}:o=1;{t2:.2f}:o=1;{t2 + d:.2f}:o=0"'


def txt(x, y, s, cls='lbl', size=40, color=TXT, attr='', style=''):
    return f'<div class="abs {cls}" {attr} style="left:{x}px;top:{y}px;font-size:{size}px;color:{color};{style}">{s}</div>'


def ticket(x, y, w, lines, times, head=None, size=40, attr='', style=''):
    """감열지 티켓. lines[i]는 times[i]초에 한 줄씩 인쇄(None이면 처음부터 보임)."""
    hd = f'<div class="hd">{head}</div>' if head else ''
    body = ''
    for s, t in zip(lines, times):
        a = show(t, .12) if t is not None else ''
        body += f'<div class="ln" {a}>{s}</div>'
    return f'<div class="tk" {attr} style="left:{x}px;top:{y}px;width:{w}px;font-size:{size}px;{style}">{hd}{body}</div>'


def lamp(x, y, keys, size=54):
    """패스 램프. keys = [(t, color), ...]"""
    kf = ';'.join(f'{t:.2f}:bg={c}' for t, c in keys)
    return f'<div class="abs lampc" data-kf="{kf}" style="left:{x}px;top:{y}px;width:{size}px;height:{size}px"></div>'


def arrow(x1, y1, x2, y2, t, color=TXT, w=4, d=.4, dash=''):
    ang = math.atan2(y2 - y1, x2 - x1)
    hx, hy = x2, y2
    p1 = (hx - 22 * math.cos(ang - .45), hy - 22 * math.sin(ang - .45))
    p2 = (hx - 22 * math.cos(ang + .45), hy - 22 * math.sin(ang + .45))
    da = f' stroke-dasharray="{dash}"' if dash else ''
    return (f'<svg class="abs" style="left:0;top:0;overflow:visible" width="1920" height="1080">'
            f'<path data-draw="{t:.2f}" data-d="{d}" d="M{x1:.0f} {y1:.0f} L{x2:.0f} {y2:.0f}" stroke="{color}" stroke-width="{w}" fill="none" stroke-linecap="round"{da}/>'
            f'<path {show(t + d - .05, .1)} d="M{hx:.0f} {hy:.0f} L{p1[0]:.0f} {p1[1]:.0f} L{p2[0]:.0f} {p2[1]:.0f} Z" fill="{color}"/></svg>')


S = {}

# ───────── M01 7.90–14.43 · 3번 줄: 모델은 글을 만들 뿐, 함수는 실행되지 않음 ─────────
S['M01'] = scene(7.90, 14.43,
    f'<div class="abs zone" {show(7.95)} style="left:120px;top:190px;width:780px;height:660px;border-color:{BLU}66;background:{BLU}0D"></div>'
    + txt(160, 215, '홀 · 언어 모델', size=34, color=BLU, attr=show(7.95))
    + f'<div class="abs zone" {show(8.10)} style="left:1020px;top:190px;width:780px;height:660px;border-color:{OFF};background:#16191C"></div>'
    + txt(1060, 215, '주방 · 계산 함수', size=34, color=MUT, attr=show(8.10))
    # 모델이 만든 글: 말풍선형 티켓 두 장
    + ticket(200, 320, 620, ['계산 결과는 42입니다'], [None], size=40, attr=show(9.02), style='font-family:Noto Sans CJK KR,sans-serif;font-weight:800')
    + txt(200, 300 - 4, '모델이 만든 글', cls='sub', size=24, attr=show(9.02))
    + ticket(200, 540, 620, ['계산하겠습니다'], [None], size=40, attr=show(11.20), style='font-family:Noto Sans CJK KR,sans-serif;font-weight:800')
    + txt(200, 516, '모델이 만든 글', cls='sub', size=24, attr=show(11.20))
    # 꺼진 함수 블록
    + f'<div class="abs box mono" {show(8.25)} style="left:1110px;top:360px;width:600px;height:150px;display:flex;align-items:center;justify-content:center;font-size:46px;color:{MUT}">add_numbers(a, b)</div>'
    + lamp(1383, 560, [(8.25, OFF)])
    + txt(1300, 640, '불 꺼짐', cls='sub', size=26, attr=show(12.66), style='width:220px;text-align:center')
    + f'<div class="abs mono" {show(12.16)} style="left:1110px;top:700px;width:600px;text-align:center;font-size:44px;color:{TXT}">실행 <span data-hl="12.90" data-c="{RED}" style="padding:0 14px;border-radius:4px;color:{RED}">0</span>회</div>'
    + txt(905, 450, '≠', size=120, color=TXT, attr=show(13.10), style='width:110px;text-align:center'),
    '01 주문')

# ───────── M02 14.43–19.50 · 4번 줄: 툴 콜링 = 도구 이름과 입력 형식을 알려 줌 ─────────
rows = [('add_numbers', 'a: 정수,  b: 정수'), ('find_notice', 'query: 문자열')]
board = (f'<div class="abs" {show(15.42, .3)} style="left:700px;top:230px;width:1060px;height:520px;background:#24292E;'
         f'border:6px solid #8E969E;border-radius:6px;box-shadow:inset 0 0 0 3px #3A4046,0 20px 40px #000a"></div>'
         + txt(750, 260, '메뉴판 = 도구 정의', size=44, attr=show(15.64))
         + txt(750, 350, '이름', cls='sub', size=28, attr=show(17.06))
         + txt(1210, 350, '입력 형식', cls='sub', size=28, attr=show(17.98))
         + '<div class="abs" style="left:750px;top:395px;width:960px;height:2px;background:#4A525A"></div>')
for i, (nm, fm) in enumerate(rows):
    y = 430 + i * 130
    board += txt(750, y, nm, cls='mono', size=48, color=AMB, attr=show(17.06 + i * .25))
    board += txt(1210, y + 6, fm, cls='lbl', size=40, color=TXT, attr=show(17.98 + i * .3))
S['M02'] = scene(14.43, 19.50,
    txt(150, 230, '툴 콜링', size=92, color=TXT, attr=show(15.42, .3))
    + txt(150, 360, 'Tool Calling', cls='sub', size=34, attr=show(15.60))
    + f'<div class="abs zone" {show(16.58)} style="left:150px;top:520px;width:300px;height:120px;border-color:{BLU};background:{BLU}1A;display:flex;align-items:center;justify-content:center"><span class="lbl" style="font-size:42px;color:{BLU}">모델</span></div>'
    + arrow(690, 580, 470, 580, 16.70, color=BLU)
    + txt(480, 520, '알려 줌', cls='sub', size=26, attr=show(16.80))
    + board,
    '01 주문')

# ───────── M03 25.70–32.50 · 6번 줄: 주방(파이썬)이 실행 → 42 → 모델이 받아 답함 ─────────
ST = [(250, '① 주문서', BLU), (590, '② 검수', AMB), (930, '③ 조리 · 실행', AMB), (1270, '④ 완성 접시', AMB), (1610, '⑤ 서빙', BLU)]
stations = ''
for x, nm, c in ST:
    stations += (f'<div class="abs" style="left:{x - 150}px;top:150px;width:300px;height:8px;background:{c}"></div>'
                 + txt(x - 150, 175, nm, size=32, color=c, style='width:300px;text-align:center'))
stations += (f'<div class="abs zone" style="left:90px;top:140px;width:330px;height:760px;border-color:{BLU}44;background:{BLU}08"></div>'
             f'<div class="abs zone" style="left:430px;top:140px;width:1010px;height:760px;border-color:{AMB}44;background:{AMB}08"></div>'
             f'<div class="abs zone" style="left:1450px;top:140px;width:330px;height:760px;border-color:{BLU}44;background:{BLU}08"></div>')
S['M03'] = scene(25.70, 32.50,
    stations
    + txt(100, 860 - 0, '모델', size=34, color=BLU, style='width:310px;text-align:center')
    + txt(440, 860, '파이썬 프로그램', size=34, color=AMB, attr=show(27.00), style='width:990px;text-align:center')
    + txt(1460, 860, '모델', size=34, color=BLU, style='width:310px;text-align:center')
    # 주문 티켓이 ①에서 ③으로
    + f'<div class="abs" data-kf="25.70:left=110,top=260;26.30:left=110,top=260;26.90:left=790,top=260" style="left:110px;top:260px">'
    + ticket(0, 0, 280, ['add_numbers', 'a = 12', 'b = 30'], [None, None, None], size=30) + '</div>'
    + lamp(903, 560, [(25.70, OFF), (28.76, OFF), (28.96, AMB)])
    + txt(730, 640, 'add_numbers(12, 30)', cls='mono', size=30, color=AMB, attr=show(28.76), style='width:400px;text-align:center')
    # 결과
    + f'<div class="abs" data-kf="29.62:o=0,left=1140,top=330;29.82:o=1,left=1140,top=330;30.62:o=1,left=1140,top=330;31.10:o=1,left=1480,top=330" style="left:1140px;top:330px;opacity:0">'
    + ticket(0, 0, 260, ['{"sum": 42}'], [None], size=32) + '</div>'
    + f'<div class="abs zone kr" {show(31.36)} style="left:1470px;top:520px;width:290px;height:150px;border-color:{BLU};background:{BLU}22;display:flex;align-items:center;justify-content:center;text-align:center">'
      f'<span class="lbl" style="font-size:32px;color:{TXT};line-height:1.3">계산 결과는<br>42입니다</span></div>',
    '01 주문')

# ───────── M04 39.35–43.45 · 8번 줄 뒤: 목록에 없는 도구는 실행하지 않음 ─────────
card = (f'<div class="abs" style="left:180px;top:250px;width:620px;height:400px;background:#F4F4F1;border-radius:6px;box-shadow:0 16px 34px #000a;border:3px solid #d8d8d4"></div>'
        + txt(180, 280, '허용 목록', size=48, color=INKC, style='width:620px;text-align:center')
        + f'<div class="abs mono" data-kf="40.60:bg=#F4F4F1;40.80:bg=#E2E2DE;41.05:bg=#F4F4F1" style="left:230px;top:380px;width:520px;height:100px;border:2px solid #333;font-size:46px;color:{INKC};display:flex;align-items:center;padding-left:24px">add_numbers</div>'
        + f'<div class="abs mono" data-kf="40.85:bg=#F4F4F1;41.05:bg=#E2E2DE;41.30:bg=#F4F4F1" style="left:230px;top:478px;width:520px;height:100px;border:2px solid #333;font-size:46px;color:{INKC};display:flex;align-items:center;padding-left:24px">find_notice</div>')
S['M04'] = scene(39.35, 43.45,
    card
    + f'<div class="abs" data-kf="39.35:left=1920,top=230;39.68:left=1920,top=230;40.10:left=1180,top=230" style="left:1920px;top:230px">'
    + ticket(0, 0, 520, ['delete_file', '<span style="color:#FF4D4D">✕ 거부</span>', '<span class="kr" style="font-size:30px;color:#FF4D4D">허용되지 않은 도구</span>'], [None, 41.30, 41.42], head='ORDER #0417', size=46)
    + '</div>'
    + f'<div class="abs" data-marker="40.54" data-c="#FF4D4D55" style="left:1202px;top:290px;width:340px;height:60px"></div>'
    + arrow(1170, 420, 820, 420, 40.60, color=MUT, dash='10 10', d=.35)
    + txt(900, 360, '일치 없음', cls='sub', size=28, attr=show(41.10))
    + lamp(1413, 140 + 5, [(39.35, OFF), (41.30, OFF), (41.45, RED)], size=48)
    + txt(1310, 700, '주방', size=40, color=MUT, attr=show(41.98))
    + arrow(1430, 640, 1430, 770, 41.98, color=MUT, d=.3)
    + txt(1395, 650, '✕', size=90, color=RED, attr=show(42.30)),
    '02 검수')

# ───────── M05 43.45–52.10 · 9번 줄: JSON 문법은 정상이어도 타입이 틀리면 거부 ─────────
S['M05'] = scene(43.45, 52.10,
    ticket(160, 210, 700, ['add_numbers', '{', '&nbsp;&nbsp;"a": <span data-kf="46.30:o=0;46.42:o=1" data-hl="46.30" data-c="#FF4D4D" style="padding:0 8px;border-radius:3px;color:#C62828">true</span>,', '&nbsp;&nbsp;"b": 30', '}'],
           [43.50, 43.74, 45.24, 45.30, 45.36], head='ORDER #0418', size=46)
    + f'<div class="abs" {show(45.24)} style="left:362px;top:388px;width:156px;height:72px;border:3px dashed {AMB};border-radius:6px"></div>'
    + txt(330, 632, '↑ 정수가 와야 할 자리', cls='lbl', size=32, color=AMB, attr=show(45.24))
    # 오른쪽 검사 결과(감열 인쇄 줄)
    + f'<div class="abs box" {show(46.80)} style="left:1000px;top:210px;width:780px;height:330px"></div>'
    + txt(1040, 235, '검수', cls='sub', size=26, attr=show(46.80))
    + txt(1040, 290, '제이슨 문법', size=46, attr=show(46.94))
    + txt(1560, 286, '✓ 정상', size=46, color=GRN, attr=show(47.60))
    + txt(1040, 400, 'a: 정수?', size=46, attr=show(48.00))
    + txt(1560, 396, '✕ 거부', size=46, color=RED, attr=show(48.26))
    + lamp(1700, 130, [(43.45, OFF), (48.26, OFF), (48.40, RED)], size=40)
    # 파이썬 보조 패널
    + f'<div class="abs box" {show(49.22)} style="left:1000px;top:600px;width:780px;height:250px;background:#1F2327"></div>'
    + txt(1040, 620, '파이썬', cls='sub', size=26, attr=show(49.22))
    + f'<div class="abs mono" data-type="49.74" data-cps="20" style="left:1040px;top:670px;font-size:42px;color:{TXT};white-space:nowrap">isinstance(True, int)</div>'
    + txt(1040, 745, '→ True', cls='mono', size=46, color=AMB, attr=show(50.86))
    + txt(1300, 755, '정수 검사를 그냥 통과', cls='lbl', size=32, color=AMB, attr=show(51.10)),
    '02 검수')

# ───────── M06 52.10–56.38 · 10번 줄: 요청은 모델, 검증·실행 책임은 프로그램 ─────────
S['M06'] = scene(52.10, 56.38,
    f'<div class="abs zone" {show(52.46)} style="left:150px;top:230px;width:560px;height:560px;border-color:{BLU};background:{BLU}12"></div>'
    + txt(150, 380, '요청', size=110, color=BLU, attr=show(52.46), style='width:560px;text-align:center')
    + txt(150, 560, '모델', size=52, color=TXT, attr=show(53.00), style='width:560px;text-align:center')
    + '<div class="abs" style="left:770px;top:180px;width:22px;height:680px;background:linear-gradient(90deg,#6E767E,#E3E7EA,#8E969E);border-radius:4px"></div>'
    + f'<div class="abs zone" {show(53.66)} data-hl="54.82" data-c="{AMB}" style="left:850px;top:190px;width:920px;height:640px;border-color:{AMB};background:{AMB}12"></div>'
    + txt(850, 340, '검증 · 실행', size=110, color=AMB, attr=show(53.66), style='width:920px;text-align:center')
    + txt(850, 520, '책임은 프로그램', size=58, color=TXT, attr=show(54.82), style='width:920px;text-align:center'),
    '02 검수')

# ───────── M07 63.78–70.98 · 12번 줄: MCP = 같은 규격으로 잇는 표준, 툴 콜링 위에 연결 층 ─────────
TERM = [(520, '제품 검색', '#D8CBA8'), (960, '재고 조회', '#C0392B'), (1400, '배송 조회', '#AEB4BA')]
terms = ''
for x, nm, c in TERM:
    terms += (f'<div class="abs" style="left:{x - 130}px;top:700px;width:260px;height:150px;background:{c};border-radius:10px;box-shadow:inset 0 -10px 0 #0003,0 12px 24px #0008"></div>'
              + f'<div class="abs" style="left:{x - 90}px;top:740px;width:180px;height:56px;background:#FAFAF7;border-radius:3px;display:flex;align-items:center;justify-content:center">'
                f'<span class="lbl" style="font-size:28px;color:{INKC}">{nm}</span></div>')
messy = (f'<svg class="abs" {showhide(63.78, 65.80, .3)} style="left:0;top:0" width="1920" height="1080">'
         f'<path d="M520 700 C 500 640, 560 620, 530 580 S 470 520, 520 470 S 560 420, 600 380" stroke="#222" stroke-width="10" fill="none"/>'
         f'<path d="M520 700 C 500 640, 560 620, 530 580 S 470 520, 520 470 S 560 420, 600 380" stroke="#555" stroke-width="4" fill="none" stroke-dasharray="6 8"/>'
         f'<path d="M960 700 L960 640 L900 600 L1020 540 L940 480 L960 380" stroke="#8E969E" stroke-width="14" fill="none" stroke-linejoin="round"/>'
         f'<path d="M1400 700 C 1400 600, 1330 560, 1300 470 L1260 380" stroke="#3A3F44" stroke-width="18" fill="none"/>'
         f'<rect x="1300" y="520" width="80" height="54" rx="6" fill="#2A2E32" stroke="#555"/>'
         f'<rect x="570" y="352" width="50" height="40" fill="#8E7F5A"/><polygon points="935,350 985,350 975,392 945,392" fill="#8E969E"/><circle cx="1260" cy="370" r="26" fill="#3A3F44"/></svg>')
std = (f'<svg class="abs" style="left:0;top:0" width="1920" height="1080">'
       + ''.join(f'<path data-draw="{65.86 + i * .15:.2f}" data-d=".45" d="M{x} 700 L{x} 470" stroke="{GRN}" stroke-width="10" fill="none" stroke-linecap="round"/>'
                 f'<rect {show(66.10 + i * .15)} x="{x - 40}" y="440" width="80" height="44" rx="10" fill="#E9EDF0" stroke="{GRN}" stroke-width="4"/>' for i, (x, _, _) in enumerate(TERM))
       + '</svg>')
S['M07'] = scene(63.78, 70.98,
    f'<div class="abs" style="left:300px;top:250px;width:1320px;height:110px;border-radius:6px;background:#262B30;border:2px solid #4A525A;display:flex;align-items:center;justify-content:center">'
    f'<span class="lbl" style="font-size:40px;color:{TXT}">AI 비서 (호스트)</span></div>'
    + f'<div class="abs" data-kf="67.78:o=0;68.0:o=1" style="left:300px;top:150px;width:1320px;height:80px;border-radius:6px;background:{BLU}22;border:2px solid {BLU};display:flex;align-items:center;justify-content:center;opacity:0">'
      f'<span class="lbl" style="font-size:34px;color:{BLU}">툴 콜링 · 무엇을 요청할지</span></div>'
    + messy + std + terms
    + f'<div class="abs" data-kf="64.76:o=0,s=.9;65.0:o=1,s=1" style="left:300px;top:395px;width:1320px;height:120px;border-radius:6px;border:3px solid {GRN};background:{GRN}14;opacity:0"></div>'
    + txt(1640, 425, 'MCP', size=62, color=GRN, attr=show(64.76))
    + txt(1640, 500, '같은 규격', cls='sub', size=28, attr=show(66.10))
    + txt(320, 410, '연결 층', size=32, color=GRN, attr=show(68.94)),
    '03 연결')

# ───────── M08 70.98–75.94 · 13번 줄: 호스트 안의 클라이언트가 서버에 묻고 요청 ─────────
S['M08'] = scene(70.98, 75.94,
    f'<div class="abs zone" {show(71.30)} style="left:140px;top:200px;width:820px;height:640px;border-color:{STEEL}88;background:#ffffff06"></div>'
    + txt(180, 225, '호스트 · AI 앱', size=40, attr=show(71.30))
    + txt(180, 280, '홀', cls='sub', size=26, attr=show(71.30))
    + f'<div class="abs box" {show(72.70)} style="left:420px;top:420px;width:420px;height:200px;border-color:{STEEL};display:flex;align-items:center;justify-content:center"><span class="lbl" style="font-size:46px">클라이언트</span></div>'
    + txt(440, 630, '주문 연결 담당', cls='sub', size=24, attr=show(72.70))
    + f'<div class="abs box" {show(73.56)} style="left:1340px;top:380px;width:440px;height:280px;border-color:{AMB};display:flex;align-items:center;justify-content:center"><span class="lbl" style="font-size:52px;color:{AMB}">서버</span></div>'
    + txt(1360, 670, '주방 스테이션', cls='sub', size=24, attr=show(73.56))
    + arrow(860, 460, 1320, 460, 74.06, color=TXT)
    + txt(960, 400, '도구 목록?', size=32, attr=show(74.10))
    + arrow(860, 590, 1320, 590, 75.10, color=AMB)
    + txt(980, 610, '실행 요청', size=32, color=AMB, attr=show(75.14)),
    '03 연결')

# ───────── M09 75.94–81.55 · 14번 줄: 서버가 내놓는 세 가지 ─────────
items = [(78.02, '툴', '실행', '조리 버튼'), (79.02, '리소스', '읽기', '레시피 서랍'), (79.94, '프롬프트', '지시문 양식', '주문서 양식')]
cards = ''
for i, (t, nm, verb, meta) in enumerate(items):
    x = 260 + i * 480
    cards += (f'<div class="abs" data-kf="{t:.2f}:o=0,top=560;{t + .3:.2f}:o=1,top=520" style="left:{x}px;top:560px;width:420px;height:320px;opacity:0">'
              f'<div class="abs box" style="left:0;top:0;width:420px;height:320px;border-color:{AMB}88"></div>'
              f'<div class="abs lbl" style="left:0;top:40px;width:420px;text-align:center;font-size:56px;color:{AMB}">{nm}</div>'
              f'<div class="abs lbl" style="left:0;top:140px;width:420px;text-align:center;font-size:40px;color:{TXT}">{verb}</div>'
              f'<div class="abs sub" style="left:0;top:230px;width:420px;text-align:center;font-size:24px">{meta}</div></div>')
S['M09'] = scene(75.94, 81.55,
    f'<div class="abs box" data-kf="75.94:left=1340,top=380,w=440,h=280;76.50:left=740,top=170,w=440,h=200" style="left:1340px;top:380px;width:440px;height:280px;border-color:{AMB};display:flex;align-items:center;justify-content:center"><span class="lbl" style="font-size:52px;color:{AMB}">서버</span></div>'
    + txt(1220, 230, '세 가지', size=52, attr=show(77.12))
    + f'<svg class="abs" style="left:0;top:0" width="1920" height="1080">'
    + ''.join(f'<path data-draw="{t - .1:.2f}" data-d=".3" d="M960 370 L{470 + i * 480} 520" stroke="{AMB}88" stroke-width="3" fill="none"/>' for i, (t, *_ ) in enumerate(items))
    + '</svg>' + cards,
    '03 연결')

# ───────── M10 81.55–88.30 · 15번 줄: MCP는 모델이 아님, 통신해도 모델 호출 0 ─────────
packets = ''.join(f'<i class="fxp" data-fx="comet" data-t="{85.20 + k * .65:.2f}" data-path="{"700,520 1220,520" if k % 2 == 0 else "1220,560 700,560"}" data-c="{GRN}" data-dur=".6"></i>' for k in range(4))
S['M10'] = scene(81.55, 88.30,
    '<canvas class="abs fx" width="1920" height="1080" style="left:0;top:0"></canvas>'
    + f'<div class="abs box" style="left:300px;top:430px;width:400px;height:220px;border-color:{STEEL};display:flex;align-items:center;justify-content:center"><span class="lbl" style="font-size:44px">클라이언트</span></div>'
    + f'<div class="abs box" style="left:1220px;top:430px;width:400px;height:220px;border-color:{AMB};display:flex;align-items:center;justify-content:center"><span class="lbl" style="font-size:48px;color:{AMB}">서버</span></div>'
    + f'<div class="abs" style="left:700px;top:536px;width:520px;height:8px;background:{GRN}"></div>'
    + txt(700, 465, 'MCP', size=52, color=GRN, attr=show(82.90), style='width:520px;text-align:center')
    + txt(700, 580, '연결 규격 · <span style="color:#FF4D4D">모델 아님</span>', size=34, attr=show(84.58), style='width:520px;text-align:center')
    + f'<div class="abs zone" {show(83.90)} style="left:780px;top:190px;width:360px;height:130px;border-color:{BLU}88;border-style:dashed;background:{BLU}0D;display:flex;align-items:center;justify-content:center"><span class="lbl" style="font-size:40px;color:{BLU}">AI 모델</span></div>'
    + packets
    + f'<div class="abs box" {show(86.22)} style="left:1440px;top:150px;width:360px;height:180px"></div>'
    + txt(1440, 170, '모델 호출', cls='sub', size=28, attr=show(86.22), style='width:360px;text-align:center')
    + f'<div class="abs mono" {show(86.40)} data-glowp="87.10" data-c="{TXT}" style="left:1440px;top:210px;width:360px;text-align:center;font-size:90px;color:{TXT}">0</div>',
    '03 연결')

# ───────── 창고 평면도 (M11·M13 공통 좌표) ─────────
PX0, PY0, PW, PH = 240, 170, 1440, 700
CL = [((470, 330), 7), ((760, 640), 8), ((1080, 300), 6), ((1290, 600), 7), ((560, 520), 5)]


def plan_points():
    pts = []
    k = 0
    for (cx, cy), n in CL:
        for j in range(n):
            a = (k * 137.5) % 360
            r = 30 + (k * 53) % 95
            pts.append((cx + r * math.cos(math.radians(a)), cy + r * 0.75 * math.sin(math.radians(a))))
            k += 1
    return pts


PTS = plan_points()


def plan(t_in, title):
    g = (f'<div class="abs" {show(t_in, .3)} style="left:{PX0}px;top:{PY0}px;width:{PW}px;height:{PH}px;border:2px solid #4A525A;border-radius:6px;'
         f'background:repeating-linear-gradient(90deg,#2A3036 0 2px,transparent 2px 90px),repeating-linear-gradient(0deg,#2A3036 0 2px,transparent 2px 90px),#1F2327"></div>'
         + txt(PX0 + 20, PY0 + 16, title, cls='sub', size=26, attr=show(t_in, .3)))
    for i, (x, y) in enumerate(PTS):
        g += f'<div class="abs" {show(t_in + .2 + i * .012, .15)} style="left:{x - 13:.0f}px;top:{y - 13:.0f}px;width:26px;height:26px;border-radius:4px;background:#E9EDF0;border:2px solid #9AA2AA"></div>'
    g += txt(PX0 + PW - 520, PY0 + PH + 12, '점 하나 = 재료 통(설명서 조각) · 2차원으로 단순화', cls='sub', size=22, attr=show(t_in, .3))
    return g


# ───────── M11 99.19–108.19 · 18번 뒤·19번: 질문만 벡터로, 같은 공간에서, 가까운 3개 ─────────
Q = (650, 470)
near = sorted(PTS, key=lambda p: (p[0] - Q[0]) ** 2 + (p[1] - Q[1]) ** 2)[:3]
lines3 = ''.join(f'<path data-draw="{105.78 + i * .35:.2f}" data-d=".3" d="M{Q[0]} {Q[1]} L{x:.0f} {y:.0f}" stroke="{AMB}" stroke-width="4" fill="none"/>' for i, (x, y) in enumerate(near))
hi3 = ''.join(f'<div class="abs" {show(105.98 + i * .35)} style="left:{x - 19:.0f}px;top:{y - 19:.0f}px;width:38px;height:38px;border-radius:6px;border:4px solid {AMB}"></div>' for i, (x, y) in enumerate(near))
S['M11'] = scene(99.19, 108.19,
    plan(99.19, '창고 평면도 · 미리 저장해 둔 재료 통')
    + f'<div class="abs" data-kf="99.48:o=0,left=1700,top=880;99.70:o=1,left=1700,top=880;100.44:o=1,left=1700,top=880;100.80:o=0,left={Q[0]},top={Q[1]}" style="opacity:0;left:1700px;top:880px">'
    + ticket(-120, -40, 360, ['무선 네트워크 설정 방법'], [None], size=22, style='font-family:Noto Sans CJK KR,sans-serif;font-weight:800') + '</div>'
    + txt(1500, 960 - 70, '질문', cls='sub', size=24, attr=showhide(99.48, 100.40))
    + f'<div class="abs" data-kf="100.70:o=0,s=.3;101.14:o=1,s=1" style="left:{Q[0] - 20}px;top:{Q[1] - 20}px;width:40px;height:40px;border-radius:50%;background:{BLU};box-shadow:0 0 0 8px {BLU}33;opacity:0"></div>'
    + txt(Q[0] - 150, Q[1] - 80, '질문 벡터', size=28, color=BLU, attr=show(101.14), style='width:300px;text-align:center')
    + f'<svg class="abs" style="left:0;top:0" width="1920" height="1080">{lines3}</svg>' + hi3
    + f'<div class="abs box" {show(103.12)} style="left:1720px;top:200px;width:170px;height:250px;border-color:{AMB}"></div>'
    + txt(1720, 225, '리트리버', size=30, color=AMB, attr=show(103.12), style='width:170px;text-align:center')
    + txt(1720, 300, 'k = 3', cls='mono', size=40, color=TXT, attr=show(104.62), style='width:170px;text-align:center')
    + txt(1720, 375, '최대 3개', size=28, color=TXT, attr=show(106.74), style='width:170px;text-align:center'),
    '04 창고')

# ───────── M12 108.19–114.42 · 20번 줄: 유사도는 클수록, 거리는 작을수록 비슷 ─────────
def dial(cx, label, ticks, idn, note, t_note):
    tk = ''
    for v, ang in ticks:
        a = math.radians(ang - 90)
        tk += (f'<line x1="{cx + 230 * math.cos(a):.0f}" y1="{560 + 230 * math.sin(a):.0f}" x2="{cx + 260 * math.cos(a):.0f}" y2="{560 + 260 * math.sin(a):.0f}" stroke="{STEEL}" stroke-width="4"/>'
               f'<text x="{cx + 300 * math.cos(a):.0f}" y="{570 + 300 * math.sin(a):.0f}" fill="{TXT}" font-size="34" font-weight="900" text-anchor="middle" font-family="DejaVu Sans Mono">{v}</text>')
    return (f'<svg class="abs" style="left:0;top:0;overflow:visible" width="1920" height="1080">'
            f'<path d="M{cx - 250} 560 A250 250 0 0 1 {cx + 250} 560" stroke="#3A4046" stroke-width="36" fill="none"/>{tk}'
            f'<g id="{idn}" style="transform-origin:{cx}px 560px"><rect x="{cx - 7}" y="350" width="14" height="215" rx="7" fill="{AMB}"/></g>'
            f'<circle cx="{cx}" cy="560" r="30" fill="#4A525A"/></svg>'
            + txt(cx - 300, 620, label, size=44, style='width:600px;text-align:center')
            + f'<div class="abs mono" id="{idn}v" style="left:{cx - 150}px;top:690px;width:300px;text-align:center;font-size:52px;color:{AMB}">0.00</div>'
            + txt(cx - 300, 775, note, size=34, color=GRN, attr=show(t_note), style='width:600px;text-align:center'))


M12JS = r"""
(function(){const prev=window.extra;window.extra=T=>{if(prev)prev(T);
 const p=Math.max(0,Math.min(1,(T-110.84)/2.6)), e=p<.5?4*p*p*p:1-Math.pow(-2*p+2,3)/2;
 const th=90*(1-e), c=Math.cos(th*Math.PI/180), s=c, d=1-c;
 document.getElementById('gs').style.transform=`rotate(${s*90}deg)`;
 document.getElementById('gd').style.transform=`rotate(${(d-1)*90}deg)`;
 document.getElementById('gsv').textContent=s.toFixed(2); document.getElementById('gdv').textContent=d.toFixed(2);
 const a=document.getElementById('av'); const r=th*Math.PI/180; a.setAttribute('x2',(960+150*Math.cos(-r)).toFixed(1)); a.setAttribute('y2',(300+150*Math.sin(-r)).toFixed(1));
 document.getElementById('ath').textContent=Math.round(th)+'°';};})();
"""
S['M12'] = scene(108.19, 114.42,
    txt(120, 150, '점수를 읽을 때', size=44, attr=show(108.44))
    + f'<svg class="abs" {show(109.64)} style="left:0;top:0;overflow:visible" width="1920" height="1080">'
      f'<line x1="960" y1="300" x2="1110" y2="300" stroke="{TXT}" stroke-width="6" stroke-linecap="round"/>'
      f'<line id="av" x1="960" y1="300" x2="960" y2="150" stroke="{BLU}" stroke-width="6" stroke-linecap="round"/>'
      f'<circle cx="960" cy="300" r="8" fill="{TXT}"/>'
      f'<text id="ath" x="1010" y="285" fill="{TXT}" font-size="30" font-weight="900" font-family="DejaVu Sans Mono">90°</text></svg>'
    + txt(1130, 230, '두 벡터의 각도', cls='sub', size=24, attr=show(109.64))
    + f'<div {show(109.64)}>' + dial(520, '코사인 유사도', [('-1', -90), ('0', 0), ('1', 90)], 'gs', '클수록 비슷', 111.26) + '</div>'
    + f'<div {show(111.98)}>' + dial(1400, '코사인 거리', [('2', -90), ('1', 0), ('0', 90)][::1], 'gd', '작을수록 비슷', 112.82) + '</div>',
    '04 창고', js=M12JS)

# ───────── M13 114.42–118.82 · 21번 줄: 프린터 설명서 창고에 제주도 관광 명소 ─────────
JQ = (1590, 230)
S['M13'] = scene(114.42, 118.82,
    plan(114.42, '프린터 설명서 창고')
    + f'<div class="abs" data-kf="116.84:o=0,left=1740,top=880;117.05:o=1,left=1740,top=880;117.40:o=1,left=1740,top=880;117.80:o=0,left={JQ[0]},top={JQ[1]}" style="opacity:0;left:1740px;top:880px">'
    + ticket(-140, -40, 320, ['제주도 관광 명소'], [None], size=26, style='font-family:Noto Sans CJK KR,sans-serif;font-weight:800') + '</div>'
    + f'<div class="abs" data-kf="117.70:o=0,s=.3;118.05:o=1,s=1" style="left:{JQ[0] - 20}px;top:{JQ[1] - 20}px;width:40px;height:40px;border-radius:50%;background:{BLU};box-shadow:0 0 0 8px {BLU}33;opacity:0"></div>'
    + txt(JQ[0] - 260, JQ[1] + 30, '제주도 관광 명소', size=28, color=BLU, attr=show(118.05), style='width:300px;text-align:right'),
    '04 창고')

# ───────── M14 125.10–134.05 · 23·24번 줄: 거리만으로 단정 불가 → 검색 ≠ 근거 → 보류 ─────────
AX0, AXW = 220, 1600


def ax(v):
    return AX0 + v * AXW


A = [.15, .24, .33]
B = [.30, .38, .46]
dots = ''
for v in A:
    dots += f'<div class="abs" {show(125.15)} style="left:{ax(v) - 16:.0f}px;top:{404:.0f}px;width:32px;height:32px;border-radius:50%;background:{TXT}"></div>'
for i, v in enumerate(B):
    dots += f'<div class="abs" data-kf="125.82:o=0,left={ax(v) - 16 - 120:.0f};126.20:o=1,left={ax(v) - 16:.0f}" style="top:604px;width:32px;height:32px;border-radius:50%;background:{BLU};opacity:0"></div>'
S['M14'] = scene(125.10, 134.05,
    f'<svg class="abs" style="left:0;top:0" width="1920" height="1080">'
    f'<line x1="{AX0}" y1="780" x2="{ax(.6) + 60:.0f}" y2="780" stroke="{STEEL}" stroke-width="3"/>'
    + ''.join(f'<line x1="{ax(v):.0f}" y1="772" x2="{ax(v):.0f}" y2="790" stroke="{STEEL}" stroke-width="3"/><text x="{ax(v):.0f}" y="828" fill="{MUT}" font-size="26" text-anchor="middle" font-family="DejaVu Sans Mono">{v:.1f}</text>' for v in (0, .2, .4, .6))
    + '</svg>'
    + txt(AX0, 850, '코사인 거리 (가상 값 · 상위 3개)', cls='sub', size=26)
    + txt(AX0, 340, '무선 네트워크 설정 방법', size=32)
    + txt(AX0, 540, '제주도 관광 명소', size=32, color=BLU, attr=show(125.82))
    + f'<div class="abs" {show(126.68, .3)} style="left:{ax(.30) - 22:.0f}px;top:392px;width:{(.33 - .30) * AXW + 44:.0f}px;height:280px;border:3px dashed {AMB};border-radius:8px;background:{AMB}14"></div>'
    + txt(ax(.30) - 60, 690, '겹침', cls='lbl', size=28, color=AMB, attr=show(126.80))
    + dots
    # 오른쪽 티켓과 램프
    + lamp(1520, 150 + 6, [(125.10, OFF), (132.94, OFF), (133.10, AMB)], size=50)
    + ticket(1340, 230, 440, ['제주도 관광 명소', '검색 결과 3건', '<span style="color:#FF4D4D">근거 ✕</span>', '<span style="color:#C77700">… 보류</span>'],
             [None, 125.30, 128.88, 132.94], size=34, style='font-family:Noto Sans CJK KR,sans-serif;font-weight:800')
    + txt(1340, 610, '검색됨 ≠ 근거', size=40, attr=show(129.46))
    + txt(1340, 680, '답을 지어내지 않음', size=32, color=MUT, attr=show(131.94)),
    '04 창고')

# ───────── M15 134.05–141.65 · 25번 줄: 42를 계산한 건 파이썬 함수 ─────────
ST2 = [(330, '모델', BLU), (960, '파이썬 함수', AMB), (1590, '모델', BLU)]
S['M15'] = scene(134.05, 141.65,
    ticket(150, 170, 300, ['12 + 30'], [134.29], size=46)
    + f'<div class="abs" style="left:180px;top:560px;width:1560px;height:10px;background:linear-gradient(180deg,#E3E7EA,#8E969E)" {show(135.96, .3)}></div>'
    + ''.join(f'<div class="abs zone" {show(135.96 + i * .12)} style="left:{x - 200}px;top:420px;width:400px;height:290px;border-color:{c}88;background:{c}10"></div>' for i, (x, _, c) in enumerate(ST2))
    + txt(130, 450, '요청', size=40, color=BLU, attr=show(136.10), style='width:400px;text-align:center')
    + txt(130, 610, '모델', size=44, color=BLU, attr=show(136.10), style='width:400px;text-align:center')
    + txt(1390, 450, '답 안내', size=40, color=BLU, attr=show(136.30), style='width:400px;text-align:center')
    + txt(1390, 610, '모델', size=44, color=BLU, attr=show(136.30), style='width:400px;text-align:center')
    + lamp(933, 440, [(134.05, OFF), (137.64, OFF), (137.84, AMB)], size=54)
    + txt(760, 515, 'add_numbers(12, 30)', cls='mono', size=30, color=AMB, attr=show(137.64), style='width:400px;text-align:center')
    + txt(760, 600, '42', cls='mono', size=76, color=TXT, attr=show(138.20), style='width:400px;text-align:center')
    + f'<div class="abs" {show(139.36)} style="left:130px;top:740px;width:400px;text-align:center"><span class="lbl" data-strike="139.50" data-c="{RED}" style="position:relative;font-size:40px;color:{TXT}">계산한 쪽 ✕</span></div>'
    + txt(760, 740, '계산한 쪽', size=40, color=AMB, attr=show(140.12), style='width:400px;text-align:center')
    + f'<div class="abs" data-hl="140.30" data-c="{AMB}" style="left:760px;top:420px;width:400px;height:290px;border-radius:6px"></div>',
    '05 다시 패스')

# ───────── M16 141.65–152.85 · 26번 줄: 세 줄 정리 + 여운 ─────────
three = [(141.82, '요청', '모델', BLU), (143.24, '검증 · 실행', '프로그램', AMB), (145.38, '확인', '결과와 근거', GRN)]
tks = ''
for i, (t, a, b, c) in enumerate(three):
    x = 210 + i * 540
    tks += (f'<div class="abs" data-kf="{t:.2f}:o=0,top=230;{t + .35:.2f}:o=1,top=290" style="left:{x}px;top:230px;opacity:0;width:420px">'
            f'<div class="tk kr" style="left:0;top:0;width:420px;font-family:Noto Sans CJK KR,sans-serif;font-weight:900;padding-top:26px">'
            f'<div style="height:12px;background:{c};margin:-26px -22px 22px"></div>'
            f'<div style="font-size:60px;line-height:1.2">{a}</div><div style="font-size:38px;color:#555;margin-top:18px">{b}</div></div></div>')
S['M16'] = scene(141.65, 152.85,
    tks
    + f'<div class="abs" {show(147.76, .4)} style="left:210px;top:720px;width:1500px;height:6px;background:{STEEL}55;border-radius:3px"></div>'
    + txt(210, 760, '세 가지가 지켜질 때', size=44, color=TXT, attr=show(147.76, .4), style='width:1500px;text-align:center'),
    '05 다시 패스')
