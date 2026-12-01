"""AI 비서가 도구를 쓰는 법 — 모션그래픽 M01~M16 v2 (메타포: 주방 티켓 레일, template-spec.md)

v2(2026-12-01, 사용자 지적 "모션그래픽에 메타포가 안 보임" 반영): 모든 장면을 Flow와 같은 주방 세트 안에서 만든다.
  무대 = 짙은 타일 벽 + 구리 히트 램프 + 티켓 레일 + 스테인리스 패스. 상태 = 램프 전구 색(앰버 실행·초록 허용·빨강 거부/오류·앰버 고정 보류).
  소품: 감열지 티켓, 화구(불 = 실행), 접시+카드(결과), 반려 꽂이(거부), 감열 프린터(검수 영수증), 메뉴판(도구 정의),
  표준 콘센트 줄(MCP), 화구 손잡이·레시피 서랍·주문서 양식 패드(툴·리소스·프롬프트), 창고 선반 평면도·쟁반(검색), 오븐 다이얼(점수).
v1(일반 상자·도표)은 scenes_v1_generic.py에 보관.

시각은 편 타임라인 절대 초. 음성: narration-v2/local-short-window-v2/narration_balanced.wav. 단어 시각: narration-v2/local-short-window-v1/asr-words.json.
렌더(저장소 루트): python scripts/motion/render.py projects/agent-tool-calling-mcp/motion/scenes.py projects/agent-tool-calling-mcp/motion/out
"""
import math
from pathlib import Path

FX = (Path(__file__).resolve().parents[3] / 'scripts/motion/effects.js').read_text(encoding='utf-8')
FPS = 24
STEEL, PAPER, INKC = '#B9C0C7', '#FAFAF7', '#1A1A1A'
BLU, AMB, GRN, RED, MUT, TXT = '#5AB8FF', '#FFA43A', '#3FCF8E', '#FF4D4D', '#8A949D', '#E9EDF0'
WARM, OFF = '#FFD08A', '#3A4046'
RAIL_Y, PASS_Y = 178, 700

CSS_EXTRA = r"""
body{color:#E9EDF0;background:
 radial-gradient(1400px 520px at 50% 0%,rgba(255,170,80,.20) 0%,transparent 70%),
 radial-gradient(1800px 900px at 50% 45%,transparent 55%,rgba(0,0,0,.55) 100%),
 repeating-linear-gradient(90deg,#1A2124 0 3px,transparent 3px 96px),
 repeating-linear-gradient(0deg,#1A2124 0 3px,transparent 3px 96px),
 linear-gradient(180deg,#2A3337 0%,#232B2E 100%)}
.full{left:0;top:0;width:1920px;height:1080px}
.rail{left:60px;width:1800px;height:22px;background:linear-gradient(180deg,#EEF1F3 0%,#A3ABB3 45%,#6E767E 60%,#C3C9CE 100%);border-radius:4px;box-shadow:0 8px 16px #0009}
.stag{padding:5px 14px 7px;background:linear-gradient(180deg,#D3D8DC,#8E969E);color:#22272B;font-weight:900;font-size:21px;letter-spacing:3px;border-radius:0 0 3px 3px;white-space:nowrap;box-shadow:0 4px 8px #0007}
.tk{position:absolute;background:#FAFAF7;color:#1A1A1A;font-family:'DejaVu Sans Mono',monospace;font-weight:700;padding:16px 20px 18px;box-shadow:0 12px 26px #000a}
.tk:before{content:'';position:absolute;left:50%;top:-14px;width:34px;height:16px;margin-left:-17px;background:linear-gradient(180deg,#D8DDE1,#8E969E);border-radius:3px}
.tk:after{content:'';position:absolute;left:0;right:0;bottom:-12px;height:12px;
 background:linear-gradient(-45deg,transparent 8px,#FAFAF7 0) 0 0/16px 12px repeat-x,linear-gradient(45deg,transparent 8px,#FAFAF7 0) 0 0/16px 12px repeat-x}
.tk.free:before{display:none}
.tk .hd{font-size:16px;color:#777;letter-spacing:2px;border-bottom:2px dashed #bbb;padding-bottom:6px;margin-bottom:8px}
.tk .ln{white-space:nowrap;line-height:1.35}
.kr{font-family:'Noto Sans CJK KR',sans-serif}
.lbl{font-weight:900;white-space:nowrap}
.sub{font-weight:700;color:#8A949D;white-space:nowrap}
.mono{font-family:'DejaVu Sans Mono',monospace;font-weight:700}
.passtop{left:0;width:1920px;height:36px;background:linear-gradient(180deg,#F2F4F5 0%,#BFC6CC 40%,#8F979F 100%);box-shadow:0 -2px 0 #ffffff55 inset}
.passfront{left:0;width:1920px;height:190px;background:repeating-linear-gradient(90deg,rgba(255,255,255,.035) 0 2px,transparent 2px 7px),linear-gradient(180deg,#6F777F 0%,#4E555C 55%,#3B4147 100%)}
.engr{font-weight:900;white-space:nowrap;color:#20262B;text-shadow:0 1px 0 #ffffff40}
.plaque{background:linear-gradient(180deg,#D3D8DC,#9AA2AA);color:#22272B;border-radius:4px;font-weight:900;white-space:nowrap;box-shadow:0 4px 10px #0008;padding:6px 14px}
"""


def F(t):
    return round(t * FPS)


def show(t, d=.2):
    return f'data-kf="{t:.2f}:o=0;{t + d:.2f}:o=1"'


def showhide(t1, t2, d=.2):
    return f'data-kf="{t1:.2f}:o=0;{t1 + d:.2f}:o=1;{t2:.2f}:o=1;{t2 + d:.2f}:o=0"'


def txt(x, y, s, cls='lbl', size=40, color=TXT, attr='', style=''):
    return f'<div class="abs {cls}" {attr} style="left:{x}px;top:{y}px;font-size:{size}px;color:{color};{style}">{s}</div>'


def ticket(x, y, w, lines, times=None, head=None, size=36, attr='', style='', cls=''):
    times = times or [None] * len(lines)
    hd = f'<div class="hd">{head}</div>' if head else ''
    body = ''.join(f'<div class="ln" {show(t, .12) if t is not None else ""}>{s}</div>' for s, t in zip(lines, times))
    return f'<div class="tk {cls}" {attr} style="left:{x}px;top:{y}px;width:{w}px;font-size:{size}px;{style}">{hd}{body}</div>'


def lamp(x, keys=None, glow=True):
    """구리 히트 램프 하나(중심 x). keys = [(t, 전구색)] — 색이 상태 표시. 없으면 켜진 따뜻한 빛."""
    keys = keys or [(0, WARM)]
    kf = ';'.join(f'{t:.2f}:bg={c}' for t, c in keys)
    g = (f'<div class="abs" data-kf="{kf}" style="left:{x - 170}px;top:120px;width:340px;height:340px;border-radius:50%;'
         f'background:{keys[0][1]};opacity:.16;filter:blur(40px)"></div>') if glow else ''
    return (g + f'<div class="abs" style="left:{x - 2}px;top:0;width:4px;height:44px;background:#14181B"></div>'
            f'<div class="abs" style="left:{x - 85}px;top:40px;width:170px;height:88px;border-radius:85px 85px 12px 12px;'
            f'background:linear-gradient(100deg,#7A3E1C 0%,#D98A4E 30%,#F6C08A 42%,#B8672F 60%,#6A3214 100%);box-shadow:0 10px 20px #0008"></div>'
            f'<div class="abs" style="left:{x - 92}px;top:120px;width:184px;height:14px;border-radius:7px;background:linear-gradient(180deg,#E7A26A,#7A3E1C)"></div>'
            f'<div class="abs" data-kf="{kf}" style="left:{x - 46}px;top:126px;width:92px;height:30px;border-radius:0 0 46px 46px;background:{keys[0][1]};'
            f'box-shadow:0 0 30px 6px rgba(255,200,120,.25)"></div>')


def stage(tag, lamps_x=(330, 730, 1130, 1530), lamp_keys=None, rail=True, passc=True):
    lamp_keys = lamp_keys or {}
    out = ''.join(lamp(x, lamp_keys.get(i)) for i, x in enumerate(lamps_x))
    if rail:
        out += f'<div class="abs rail" style="top:{RAIL_Y}px"></div>'
    out += f'<div class="abs stag" style="left:1640px;top:{RAIL_Y + 22}px">{tag}</div>'
    if passc:
        out += f'<div class="abs passtop" style="top:{PASS_Y}px"></div><div class="abs passfront" style="top:{PASS_Y + 36}px"></div>'
    return out


def scene(a, b, html, js=''):
    script = f'<script>{js}</script>' if js else ''
    return (F(a), F(b), f'<div class="abs full">{html}</div>{script}<script>{FX}</script>')


def printer(x, attr=''):
    return (f'<div class="abs" {attr} style="left:{x}px;top:{PASS_Y - 104}px;width:180px;height:108px;border-radius:10px 10px 4px 4px;'
            f'background:linear-gradient(180deg,#3A3F44,#16191C);box-shadow:0 10px 18px #000a">'
            f'<div style="position:absolute;left:24px;top:14px;width:132px;height:10px;border-radius:5px;background:#050607"></div></div>')


def burner(x, on_t=None, label=None, label_t=None):
    """패스 위 화구(옆에서 본 모양). on_t에 불이 붙는다(= 함수 실행)."""
    flames = ''
    if on_t is not None:
        kf = f'{on_t:.2f}:o=0,s=.2;{on_t + .35:.2f}:o=1,s=1'
        flames = (f'<svg class="abs" data-kf="{kf}" style="left:{x - 110}px;top:{PASS_Y - 166}px;opacity:0;transform-origin:110px 120px" width="220" height="130">'
                  + '<defs><linearGradient id="fl" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#3B7BFF"/><stop offset=".45" stop-color="#FFA43A"/><stop offset="1" stop-color="#FFE3A0" stop-opacity=".7"/></linearGradient></defs>'
                  + ''.join(f'<path d="M{50 + i * 30} 118 C {40 + i * 30} 90, {62 + i * 30} 70, {52 + i * 30 + (8 if i % 2 else -6)} {38 + (i % 2) * 14} '
                            f'C {72 + i * 30} 70, {80 + i * 30} 92, {68 + i * 30} 118 Z" fill="url(#fl)"/>' for i in range(5)) + '</svg>')
    grate = (f'<div class="abs" style="left:{x - 120}px;top:{PASS_Y - 34}px;width:240px;height:34px;border-radius:6px 6px 0 0;background:linear-gradient(180deg,#2A2E32,#121416)"></div>'
             f'<div class="abs" style="left:{x - 100}px;top:{PASS_Y - 46}px;width:200px;height:14px;background:repeating-linear-gradient(90deg,#0D0F11 0 10px,#3A3F44 10px 22px);border-radius:3px"></div>')
    knob = (f'<div class="abs" style="left:{x - 26}px;top:{PASS_Y + 70}px;width:52px;height:52px;border-radius:50%;background:radial-gradient(circle at 40% 35%,#55595E,#111);box-shadow:0 0 0 6px #9AA2AA,0 6px 10px #000a"></div>')
    lab = txt(x - 250, PASS_Y + 140, label, cls='mono', size=28, color=AMB if on_t else MUT, attr=show(label_t) if label_t else '', style='width:500px;text-align:center') if label else ''
    return grate + flames + knob + lab


def plate(x, y, card, attr='', w=260, cardsize=34):
    return (f'<div class="abs" {attr} style="left:{x - w // 2}px;top:{y - 30}px;width:{w}px;height:60px">'
            f'<div style="position:absolute;left:0;top:18px;width:{w}px;height:42px;border-radius:50%;background:radial-gradient(ellipse at 50% 40%,#FFFFFF 0%,#E9E9E6 55%,#BDBDB8 100%);box-shadow:0 8px 14px #0009"></div>'
            f'<div class="mono" style="position:absolute;left:50%;bottom:30px;transform:translateX(-50%);background:#FAFAF7;color:#1A1A1A;padding:8px 14px;font-size:{cardsize}px;white-space:nowrap;box-shadow:0 6px 10px #0006;border-bottom:3px solid #d4d4cf">{card}</div></div>')


def spike(x):
    return (f'<div class="abs" style="left:{x - 4}px;top:{PASS_Y - 150}px;width:8px;height:150px;background:linear-gradient(90deg,#8E969E,#F1F3F4,#8E969E);border-radius:4px 4px 0 0"></div>'
            f'<div class="abs" style="left:{x - 50}px;top:{PASS_Y - 14}px;width:100px;height:16px;border-radius:50%;background:#2A2E32"></div>')


def apron(x, y, c=BLU, scale=1.25, attr=''):
    """홀 직원(모델) — 검은 앞치마 실루엣에 파란 끈."""
    return (f'<svg class="abs" {attr} style="left:{x}px;top:{y}px" width="{140 * scale:.0f}" height="{170 * scale:.0f}" viewBox="0 0 140 170">'
            f'<path d="M30 20 Q70 0 110 20 L130 60 L110 70 L110 170 L30 170 L30 70 L10 60 Z" fill="#3A4046"/>'
            f'<path d="M45 30 L95 30 L102 170 L38 170 Z" fill="#14171A"/><rect x="20" y="78" width="100" height="8" fill="{c}"/>'
            f'<path d="M45 30 Q70 50 95 30" stroke="{c}" stroke-width="6" fill="none"/></svg>')


def chef(x, y, c=AMB, scale=1.25, attr=''):
    """주방(프로그램) — 흰 조리복 실루엣."""
    return (f'<svg class="abs" {attr} style="left:{x}px;top:{y}px" width="{140 * scale:.0f}" height="{170 * scale:.0f}" viewBox="0 0 140 170">'
            f'<path d="M30 20 Q70 0 110 20 L130 60 L110 70 L110 170 L30 170 L30 70 L10 60 Z" fill="#E9EDF0"/>'
            f'<path d="M70 20 L70 170" stroke="#C3C9CE" stroke-width="3"/>'
            + ''.join(f'<circle cx="{58 if k % 2 else 82}" cy="{50 + (k // 2) * 26}" r="4" fill="#8E969E"/>' for k in range(8))
            + f'<rect x="20" y="150" width="100" height="8" fill="{c}"/></svg>')


def taped_card(x, y, w, h, inner, attr=''):
    return (f'<div class="abs" {attr} style="left:{x}px;top:{y}px;width:{w}px;height:{h}px">'
            f'<div style="position:absolute;inset:0;background:#F4F4F1;border:3px solid #dcdcd7;border-radius:6px;box-shadow:0 12px 24px #000a"></div>'
            f'<div style="position:absolute;left:{w // 2 - 50}px;top:-14px;width:100px;height:28px;background:rgba(235,235,225,.65)"></div>'
            f'{inner}</div>')


def terminal(x, color, label, attr=''):
    return (f'<div class="abs" {attr} style="left:{x - 110}px;top:{PASS_Y - 130}px;width:220px;height:130px">'
            f'<div style="position:absolute;inset:0;background:{color};border-radius:12px 12px 4px 4px;box-shadow:inset 0 -12px 0 #0003,0 12px 22px #000a"></div>'
            f'<div style="position:absolute;left:30px;top:14px;width:160px;height:26px;border-radius:4px;background:#1A1D20"></div>'
            f'<div class="lbl" style="position:absolute;left:28px;top:60px;width:164px;padding:6px 0;background:#FAFAF7;color:#1A1A1A;font-size:26px;text-align:center;border-radius:3px">{label}</div></div>')


def engr(x, y, s, size=34, attr='', style=''):
    return f'<div class="abs engr" {attr} style="left:{x}px;top:{y}px;font-size:{size}px;{style}">{s}</div>'


def arrow(x1, y1, x2, y2, t, color=TXT, w=4, d=.4, dash=''):
    ang = math.atan2(y2 - y1, x2 - x1)
    p1 = (x2 - 22 * math.cos(ang - .45), y2 - 22 * math.sin(ang - .45))
    p2 = (x2 - 22 * math.cos(ang + .45), y2 - 22 * math.sin(ang + .45))
    da = f' stroke-dasharray="{dash}"' if dash else ''
    return (f'<svg class="abs" style="left:0;top:0;overflow:visible" width="1920" height="1080">'
            f'<path data-draw="{t:.2f}" data-d="{d}" d="M{x1:.0f} {y1:.0f} L{x2:.0f} {y2:.0f}" stroke="{color}" stroke-width="{w}" fill="none" stroke-linecap="round"{da}/>'
            f'<path {show(t + d - .05, .1)} d="M{x2:.0f} {y2:.0f} L{p1[0]:.0f} {p1[1]:.0f} L{p2[0]:.0f} {p2[1]:.0f} Z" fill="{color}"/></svg>')


def slide(t0, t1, x0, x1, y=RAIL_Y + 14):
    return f'data-kf="{t0:.2f}:left={x0},top={y},o=0;{t0 + .08:.2f}:left={x0},top={y},o=1;{t1:.2f}:left={x1},top={y},o=1" style="opacity:0"'


BLUE_TK = 'font-family:Noto Sans CJK KR,sans-serif;font-weight:800;border-top:6px solid #5AB8FF'
S = {}

# ───────── M01 7.90–14.43 · 3번: 모델은 글을 만들 뿐, 주방(함수)은 불이 꺼진 채 ─────────
S['M01'] = scene(7.90, 14.43,
    stage('01 주문', lamp_keys={2: [(0, OFF)], 3: [(0, OFF)]})
    + engr(140, PASS_Y + 70, '홀 · 언어 모델', 40, style=f'color:{BLU};text-shadow:none')
    + engr(1400, PASS_Y + 70, '주방 · 계산 함수', 40, style=f'color:{MUT};text-shadow:none')
    + apron(470, PASS_Y - 212, attr=show(7.95))
    + f'<div class="abs" {show(9.02)} style="left:110px;top:{RAIL_Y + 14}px">' + ticket(0, 0, 300, ['계산 결과는', '42입니다'], size=34, style=BLUE_TK) + '</div>'
    + f'<div class="abs" {show(11.20)} style="left:620px;top:{RAIL_Y + 14}px">' + ticket(0, 0, 300, ['계산하겠습니다'], size=34, style=BLUE_TK) + '</div>'
    + txt(110, RAIL_Y + 175, '모델이 쓴 글', cls='sub', size=24, attr=show(9.10))
    + burner(1330, label='add_numbers(a, b)', label_t=8.2)
    + f'<div class="abs mono" {show(12.16)} style="left:1160px;top:{PASS_Y - 260}px;width:340px;padding:10px 0;text-align:center;font-size:40px;background:#101315;border:3px solid #3A4046;border-radius:6px;color:{TXT}">'
      f'실행 <span data-hl="12.90" data-c="{RED}" style="padding:0 10px;border-radius:4px;color:{RED}">0</span>회</div>'
    + arrow(950, 330, 1150, 470, 12.70, color=MUT, dash='10 10', d=.35)
    + txt(1010, 350, '✕', size=72, color=RED, attr=show(13.10)))

# ───────── M02 14.43–19.50 · 4번: 툴 콜링 = 벽의 메뉴판(도구 이름 + 입력 형식)을 모델에게 ─────────
rows = [('add_numbers', 'a: 정수 · b: 정수'), ('find_notice', 'query: 문자열')]
menu = (f'<div class="abs" {show(15.42, .3)} style="left:760px;top:240px;width:1000px;height:400px;background:#14181B;border:10px solid #9AA2AA;border-radius:8px;box-shadow:0 18px 36px #000b"></div>'
        + txt(810, 262, 'MENU · 도구 정의', size=40, attr=show(15.64))
        + txt(810, 330, '이름', cls='sub', size=26, attr=show(17.06)) + txt(1230, 330, '입력 형식', cls='sub', size=26, attr=show(17.98))
        + f'<div class="abs" {show(17.06)} style="left:810px;top:372px;width:900px;height:0;border-top:3px dotted #4A525A"></div>')
for i, (nm, fm) in enumerate(rows):
    y = 400 + i * 110
    menu += txt(810, y, nm, cls='mono', size=46, color=AMB, attr=show(17.06 + i * .25))
    menu += txt(1230, y + 4, fm, size=40, attr=show(17.98 + i * .3))
S['M02'] = scene(14.43, 19.50,
    stage('01 주문', rail=False)
    + txt(150, 250, '툴 콜링', size=96, attr=show(15.42, .3)) + txt(156, 380, 'Tool Calling', cls='sub', size=32, attr=show(15.6))
    + menu
    + apron(250, PASS_Y - 212, attr=show(16.58))
    + engr(200, PASS_Y + 70, '모델 (홀)', 40, style=f'color:{BLU};text-shadow:none', attr=show(16.58))
    + arrow(740, 560, 420, 600, 16.70, color=BLU) + txt(470, 520, '알려 줌', cls='sub', size=26, attr=show(16.80))
    + printer(1500))

# ───────── M03 25.70–32.50 · 6번: 레일 위 다섯 칸 — 주방이 불을 켜서 42 → 홀이 받아 답함 ─────────
STX = [(260, '① 주문서', BLU), (590, '② 검수', AMB), (930, '③ 화구 · 실행', AMB), (1270, '④ 접시', AMB), (1600, '⑤ 서빙', BLU)]
S['M03'] = scene(25.70, 32.50,
    stage('01 주문', lamps_x=(590, 930, 1270), lamp_keys={1: [(25.7, WARM), (28.76, WARM), (28.96, AMB)]})
    + ''.join(f'<div class="abs plaque" style="left:{x - 95}px;top:{RAIL_Y + 30}px;width:190px;text-align:center;font-size:22px;border-top:5px solid {c}">{nm}</div>' for x, nm, c in STX)
    + f'<div class="abs" style="left:0;top:{PASS_Y + 36}px;width:430px;height:190px;background:{BLU}22"></div>'
    + f'<div class="abs" style="left:430px;top:{PASS_Y + 36}px;width:1010px;height:190px;background:{AMB}1C"></div>'
    + f'<div class="abs" style="left:1440px;top:{PASS_Y + 36}px;width:480px;height:190px;background:{BLU}22"></div>'
    + engr(80, PASS_Y + 60, '모델 (홀)', 34, style=f'color:{BLU};text-shadow:none')
    + engr(1080, PASS_Y + 60, '파이썬 프로그램 (주방)', 34, style=f'color:{AMB};text-shadow:none', attr=show(27.0))
    + engr(1520, PASS_Y + 60, '모델 (홀)', 34, style=f'color:{BLU};text-shadow:none')
    + printer(170)
    + f'<div class="abs" data-kf="25.70:left=140,top={RAIL_Y + 90};26.30:left=140,top={RAIL_Y + 90};26.90:left=805,top={RAIL_Y + 90}" style="left:140px;top:{RAIL_Y + 90}px">'
    + ticket(0, 0, 250, ['add_numbers', 'a = 12', 'b = 30'], size=28, cls='free') + '</div>'
    + burner(930, on_t=28.76, label='add_numbers(12, 30)', label_t=28.76)
    + plate(1270, PASS_Y - 30, '{"sum": 42}', attr='data-kf="29.62:o=0,left=1020;29.90:o=1,left=1140;30.62:o=1,left=1140;31.10:o=1,left=1470"', cardsize=28)
    + f'<div class="abs" {show(31.36)} style="left:1480px;top:{RAIL_Y + 90}px">' + ticket(0, 0, 280, ['계산 결과는', '42입니다'], size=32, cls='free', style=BLUE_TK) + '</div>')

# ───────── M04 39.35–43.45 · 8번 뒤: 목록에 없는 주문 → 빨간 램프, 반려 꽂이로 ─────────
card_in = (txt(0, 26, '허용 목록', size=44, color=INKC, style='width:520px;text-align:center')
           + f'<div class="abs mono" data-kf="40.60:bg=#F4F4F1;40.80:bg=#E2E2DE;41.05:bg=#F4F4F1" style="left:40px;top:110px;width:440px;height:84px;border:2px solid #333;font-size:42px;color:{INKC};display:flex;align-items:center;padding-left:20px">add_numbers</div>'
           + f'<div class="abs mono" data-kf="40.85:bg=#F4F4F1;41.05:bg=#E2E2DE;41.30:bg=#F4F4F1" style="left:40px;top:192px;width:440px;height:84px;border:2px solid #333;font-size:42px;color:{INKC};display:flex;align-items:center;padding-left:20px">find_notice</div>')
S['M04'] = scene(39.35, 43.45,
    stage('02 검수', lamp_keys={2: [(39.35, WARM), (41.30, WARM), (41.45, RED)]})
    + taped_card(170, 330, 520, 310, card_in)
    + f'<div class="abs" data-kf="39.35:left=1920,top={RAIL_Y + 14};39.68:left=1920,top={RAIL_Y + 14};40.10:left=930,top={RAIL_Y + 14};41.98:left=930,top={RAIL_Y + 14};42.45:left=1430,top={PASS_Y - 330}" style="left:1920px;top:{RAIL_Y + 14}px">'
    + ticket(0, 0, 400, ['delete_file', '<span style="color:#FF4D4D">✕ 거부</span>', '<span class="kr" style="font-size:26px;color:#FF4D4D">허용되지 않은 도구</span>'], [None, 41.30, 41.42], head='ORDER #0417', size=40)
    + '</div>'
    + arrow(920, 300, 710, 420, 40.60, color=MUT, dash='10 10', d=.35)
    + txt(730, 300, '일치 없음', cls='sub', size=28, attr=show(41.10))
    + spike(1630)
    + engr(1540, PASS_Y + 70, '반려 꽂이', 34, attr=show(41.98))
    + burner(1130) + engr(1190, PASS_Y + 76, '주방엔 안 감', 30, attr=show(42.3), style=f'color:{RED};text-shadow:none'))

# ───────── M05 43.45–52.10 · 9번: JSON 문법은 정상 → 타입 검사 거부(프린터가 검수 영수증 출력) ─────────
S['M05'] = scene(43.45, 52.10,
    stage('02 검수', lamps_x=(330, 730, 1330, 1630), lamp_keys={2: [(43.45, WARM), (48.26, WARM), (48.40, RED)], 3: [(43.45, WARM), (48.26, WARM), (48.40, RED)]})
    + f'<div class="abs" style="left:150px;top:{RAIL_Y + 14}px">'
    + ticket(0, 0, 640, ['add_numbers', '{', '&nbsp;&nbsp;"a": <span style="position:relative;display:inline-block"><span data-kf="45.24:o=0;45.44:o=1" style="position:absolute;left:-6px;right:-6px;top:-4px;bottom:-4px;border:3px dashed #FFA43A;border-radius:6px;opacity:0"></span><span data-kf="46.30:o=0;46.42:o=1" data-hl="46.30" data-c="#FF4D4D" style="display:inline-block;padding:0 8px;border-radius:3px;color:#C62828">true</span></span>,', '&nbsp;&nbsp;"b": 30', '}'],
             [43.50, 43.74, 45.24, 45.30, 45.36], head='ORDER #0418', size=44) + '</div>'
    + txt(180, RAIL_Y + 470, '↑ 정수가 와야 할 자리', size=30, color=AMB, attr=show(45.24))
    + printer(1300)
    + f'<div class="abs" data-kf="46.80:top={PASS_Y - 100},h=0;47.10:top={PASS_Y - 330},h=230" style="left:1080px;top:{PASS_Y - 100}px;width:620px;height:0;overflow:hidden">'
    + ticket(0, 0, 580, ['검수', 'JSON 문법 <span style="color:#1E9E5A">✓ 정상</span>', 'a: 정수?  <span style="color:#D32F2F">✕ 거부</span>'], [46.80, 47.60, 48.26], size=40, cls='free kr', style='font-family:Noto Sans CJK KR,sans-serif;font-weight:900') + '</div>'
    + taped_card(1050, 196, 640, 150,
                 txt(24, 18, '파이썬 메모', cls='sub', size=22, style='color:#666')
                 + f'<div class="abs mono" data-type="49.74" data-cps="20" style="left:24px;top:52px;font-size:36px;color:{INKC};white-space:nowrap">isinstance(True, int)</div>'
                 + txt(24, 100, '→ True · 정수 검사를 그냥 통과', size=28, color='#C77700', attr=show(50.86)),
                 attr=show(49.22)))

# ───────── M06 52.10–56.38 · 10번: 홀은 요청, 주방이 검증·실행 책임 ─────────
S['M06'] = scene(52.10, 56.38,
    stage('02 검수', lamp_keys={0: [(0, OFF)], 1: [(0, OFF)], 2: [(52.10, OFF), (53.66, OFF), (53.86, AMB)], 3: [(52.10, OFF), (53.66, OFF), (53.86, AMB)]})
    + apron(330, PASS_Y - 212, attr=show(52.46))
    + txt(150, 300, '요청', size=110, color=BLU, attr=show(52.46), style='width:500px;text-align:center')
    + engr(150, PASS_Y + 70, '모델 (홀)', 44, style=f'color:{BLU};text-shadow:none;width:500px;text-align:center', attr=show(53.0))
    + f'<div class="abs" style="left:858px;top:{RAIL_Y + 22}px;width:14px;height:{PASS_Y - RAIL_Y - 22}px;background:linear-gradient(90deg,#6E767E,#E3E7EA,#8E969E)"></div>'
    + chef(1330, PASS_Y - 212, attr=show(53.66))
    + txt(960, 270, '검증 · 실행', size=104, color=AMB, attr=show(53.66), style='width:880px;text-align:center')
    + txt(960, 410, '책임은 프로그램', size=54, attr=show(54.82), style='width:880px;text-align:center')
    + engr(960, PASS_Y + 70, '파이썬 프로그램 (주방)', 44, style=f'color:{AMB};text-shadow:none;width:880px;text-align:center', attr=show(53.66)))

# ───────── M07 63.78–70.98 · 12번: 제각각 케이블 → 패스 뒤판의 표준 콘센트 줄(MCP), 레일(툴 콜링) 아래 연결 층 ─────────
TERM = [(560, '#D8CBA8', '제품 검색'), (960, '#C0392B', '재고 조회'), (1360, '#AEB4BA', '배송 조회')]
messy = (f'<svg class="abs" {showhide(63.78, 65.80, .3)} style="left:0;top:0" width="1920" height="1080">'
         f'<path d="M560 570 C 520 520, 600 500, 560 450 S 500 400, 540 360" stroke="#111" stroke-width="12" fill="none"/>'
         f'<path d="M960 570 L960 520 L900 490 L1020 440 L940 400 L960 360" stroke="#8E969E" stroke-width="16" fill="none" stroke-linejoin="round"/>'
         f'<path d="M1360 570 C 1360 500, 1290 470, 1270 410 L1250 360" stroke="#2A2E32" stroke-width="20" fill="none"/>'
         f'<rect x="1270" y="440" width="84" height="56" rx="6" fill="#1E2124" stroke="#555"/>'
         f'<rect x="512" y="330" width="56" height="44" fill="#8E7F5A"/><polygon points="935,330 985,330 975,374 945,374" fill="#8E969E"/><circle cx="1250" cy="350" r="28" fill="#2A2E32"/></svg>')
std = (f'<svg class="abs" style="left:0;top:0" width="1920" height="1080">'
       + ''.join(f'<path data-draw="{65.86 + i * .15:.2f}" data-d=".45" d="M{x} 570 L{x} 420" stroke="{GRN}" stroke-width="12" fill="none" stroke-linecap="round"/>' for i, (x, _, _) in enumerate(TERM))
       + '</svg>')
strip = (f'<div class="abs" data-kf="64.76:o=0,top=330;65.06:o=1,top=350" style="left:420px;top:330px;width:1080px;height:80px;opacity:0;border-radius:8px;'
         f'background:linear-gradient(180deg,#E3E7EA,#9AA2AA);box-shadow:0 10px 20px #000a">'
         + ''.join(f'<div style="position:absolute;left:{x - 420 - 34}px;top:16px;width:68px;height:48px;border-radius:10px;background:#1A1D20;box-shadow:inset 0 0 0 4px {GRN}"></div>' for x, _, _ in TERM)
         + '</div>')
S['M07'] = scene(63.78, 70.98,
    stage('03 연결', lamps_x=(250, 1670))
    + f'<div class="abs plaque" data-kf="67.78:o=0;68.0:o=1" style="left:600px;top:{RAIL_Y + 34}px;font-size:28px;opacity:0;border-top:5px solid {BLU}">레일 = 툴 콜링 · 무엇을 요청할지</div>'
    + f'<div class="abs" style="left:380px;top:300px;width:1160px;height:300px;background:linear-gradient(180deg,#3A4147,#2A3035);border:3px solid #59616A;border-radius:6px"></div>'
    + txt(400, 312, '패스 뒤판', cls='sub', size=22)
    + messy + strip + std
    + ''.join(terminal(x, c, nm) for x, c, nm in TERM)
    + txt(1560, 330, 'MCP', size=64, color=GRN, attr=show(64.76))
    + txt(1564, 410, '같은 규격', cls='sub', size=28, attr=show(66.10))
    + engr(420, PASS_Y + 70, '연결 층 · 어떻게 연결할지', 40, attr=show(68.94), style=f'color:{GRN};text-shadow:none'))

# ───────── M08 70.98–75.94 · 13번: 홀(호스트) 안의 주문 단말(클라이언트) → 주방 스테이션(서버) ─────────
S['M08'] = scene(70.98, 75.94,
    stage('03 연결', lamps_x=(1330, 1630))
    + f'<div class="abs" {show(71.30)} style="left:0;top:{RAIL_Y + 22}px;width:900px;height:{PASS_Y - RAIL_Y - 22}px;background:{BLU}10;border-right:4px dashed {BLU}66"></div>'
    + txt(60, 240, '호스트 · AI 앱', size=46, color=BLU, attr=show(71.30)) + txt(64, 305, '홀', cls='sub', size=26, attr=show(71.30))
    + f'<div class="abs" {show(72.70)} style="left:460px;top:{PASS_Y - 150}px;width:120px;height:150px;border-radius:14px;background:linear-gradient(180deg,#2A2E32,#0E1012);box-shadow:0 10px 18px #000a">'
      f'<div style="position:absolute;left:14px;top:16px;width:92px;height:70px;border-radius:6px;background:#2E6FA8"></div></div>'
    + engr(420, PASS_Y + 70, '클라이언트', 40, attr=show(72.70), style='text-shadow:none;color:#E9EDF0') + txt(450, PASS_Y + 130, '주문 단말', cls='sub', size=24, attr=show(72.70))
    + burner(1480) + f'<div class="abs" {show(73.56)} style="left:1330px;top:{PASS_Y - 260}px;width:300px;height:12px;background:#8E969E"></div>'
    + engr(1560, PASS_Y + 64, '서버', 44, attr=show(73.56), style=f'text-shadow:none;color:{AMB}') + txt(1560, PASS_Y + 130, '주방 스테이션', cls='sub', size=24, attr=show(73.56))
    + f'<div class="abs" {slide(74.06, 74.55, 470, 1180)}>' + ticket(0, 0, 250, ['도구 목록?'], size=30, style='font-family:Noto Sans CJK KR,sans-serif;font-weight:900') + '</div>'
    + f'<div class="abs" data-kf="75.10:left=470,top={RAIL_Y + 150},o=0;75.18:left=470,top={RAIL_Y + 150},o=1;75.60:left=1000,top={RAIL_Y + 150},o=1" style="opacity:0">'
    + ticket(0, 0, 250, ['실행 요청'], size=30, cls='free', style='font-family:Noto Sans CJK KR,sans-serif;font-weight:900;border-top:6px solid #FFA43A') + '</div>')

# ───────── M09 75.94–81.55 · 14번: 주방 스테이션이 내놓는 세 가지 — 손잡이·레시피 서랍·주문서 양식 ─────────
knob_svg = ('<svg width="160" height="160"><circle cx="80" cy="80" r="64" fill="#B9C0C7"/><circle cx="80" cy="80" r="48" fill="#16191C"/>'
            '<rect x="74" y="34" width="12" height="40" rx="6" fill="#FFA43A"/></svg>')
drawer_svg = ('<svg width="220" height="160"><rect x="10" y="30" width="200" height="120" rx="8" fill="#6E767E"/><rect x="20" y="40" width="180" height="100" rx="6" fill="#4E555C"/>'
              '<rect x="80" y="80" width="60" height="12" rx="6" fill="#D3D8DC"/><rect x="40" y="10" width="140" height="40" fill="#F4F1E6"/><rect x="40" y="10" width="140" height="8" fill="#FFA43A"/></svg>')
pad_svg = ('<svg width="200" height="170"><rect x="30" y="20" width="140" height="145" fill="#FAFAF7"/><rect x="30" y="20" width="140" height="22" fill="#2A2E32"/>'
           + ''.join(f'<rect x="46" y="{60 + i * 22}" width="{90 if i % 2 else 108}" height="6" fill="#B5B5B0"/><rect x="46" y="{60 + i * 22}" width="18" height="6" fill="#FFA43A"/>' for i in range(4)) + '</svg>')
items = [(78.02, '툴', '실행', '화구 손잡이', knob_svg), (79.02, '리소스', '읽기', '레시피 서랍', drawer_svg), (79.94, '프롬프트', '지시문 양식', '주문서 양식 패드', pad_svg)]
objs = ''
for i, (t, nm, verb, meta, svg) in enumerate(items):
    x = 460 + i * 500
    objs += (f'<div class="abs" data-kf="{t:.2f}:o=0,top={PASS_Y - 150};{t + .3:.2f}:o=1,top={PASS_Y - 180}" style="left:{x - 110}px;top:{PASS_Y - 150}px;width:220px;height:180px;opacity:0;display:flex;align-items:flex-end;justify-content:center">{svg}</div>'
             + engr(x - 200, PASS_Y + 50, nm, 50, attr=show(t), style=f'color:{AMB};text-shadow:none;width:400px;text-align:center')
             + engr(x - 200, PASS_Y + 115, verb, 36, attr=show(t + .1), style='color:#E9EDF0;text-shadow:none;width:400px;text-align:center')
             + txt(x - 200, PASS_Y - 250, meta, cls='sub', size=26, attr=show(t + .1), style='width:400px;text-align:center'))
S['M09'] = scene(75.94, 81.55,
    stage('03 연결', rail=False)
    + f'<div class="abs plaque" style="left:710px;top:220px;font-size:44px;padding:10px 30px;border-top:6px solid {AMB}">서버 · 주방 스테이션</div>'
    + txt(760, 320, '내놓는 건 세 가지', size=40, attr=show(77.12), style='width:400px;text-align:center')
    + objs)

# ───────── M10 81.55–88.30 · 15번: MCP는 연결 규격 — 모델(홀 직원)은 이 줄에 없음, 모델 호출 0 ─────────
packets = ''.join(f'<i class="fxp" data-fx="comet" data-t="{85.20 + k * .65:.2f}" data-path="{"640,430 1280,430" if k % 2 == 0 else "1280,430 640,430"}" data-c="{GRN}" data-dur=".6"></i>' for k in range(4))
S['M10'] = scene(81.55, 88.30,
    stage('03 연결', lamps_x=(1330, 1630), rail=False)
    + f'<div class="abs" style="left:440px;top:{PASS_Y - 150}px;width:120px;height:150px;border-radius:14px;background:linear-gradient(180deg,#2A2E32,#0E1012)"><div style="position:absolute;left:14px;top:16px;width:92px;height:70px;border-radius:6px;background:#2E6FA8"></div></div>'
    + engr(400, PASS_Y + 70, '클라이언트', 40, style='text-shadow:none;color:#E9EDF0')
    + burner(1480) + engr(1560, PASS_Y + 64, '서버', 44, style=f'text-shadow:none;color:{AMB}')
    + f'<svg class="abs" style="left:0;top:0" width="1920" height="1080"><path d="M500 550 C 500 430, 560 430, 640 430 L1280 430 C 1360 430, 1420 430, 1420 540" stroke="{GRN}" stroke-width="10" fill="none"/></svg>'
    + '<canvas class="abs fx" width="1920" height="1080" style="left:0;top:0"></canvas>'
    + txt(760, 350, 'MCP', size=56, color=GRN, attr=show(82.90), style='width:400px;text-align:center')
    + txt(660, 455, '연결 규격 · <span style="color:#FF4D4D">모델 아님</span>', size=34, attr=show(84.58), style='width:600px;text-align:center')
    + f'<div class="abs" {show(83.90)} style="left:897px;top:{PASS_Y - 153}px;opacity:.6">' + apron(0, 0, scale=.9) + '</div>'
    + engr(800, PASS_Y + 70, 'AI 모델 (홀 직원)', 34, attr=show(83.90), style=f'color:{BLU};text-shadow:none;width:320px;text-align:center')
    + packets
    + printer(130)
    + f'<div class="abs" {show(86.22)} style="left:90px;top:{PASS_Y - 330}px;width:260px;padding:10px 0;background:#0E1012;border:3px solid #3A4046;border-radius:6px;text-align:center">'
      f'<div class="sub" style="font-size:24px">모델 호출</div><div class="mono" data-glowp="87.10" data-c="#E9EDF0" style="font-size:84px;color:#E9EDF0;line-height:1.1">0</div></div>')

# ───────── 창고 선반 평면도 (M11·M13 공통 좌표) ─────────
PX0, PY0, PW, PH = 220, 200, 1380, 690
CL = [((470, 360), 7), ((760, 660), 8), ((1090, 340), 6), ((1300, 640), 7), ((560, 560), 5)]


def plan_points():
    pts, k = [], 0
    for (cx, cy), n in CL:
        for j in range(n):
            a = (k * 137.5) % 360
            r = 30 + (k * 53) % 95
            pts.append((cx + r * math.cos(math.radians(a)), cy + r * 0.75 * math.sin(math.radians(a))))
            k += 1
    return pts


PTS = plan_points()


def container(x, y, t, size=34, border='#C9D0D6'):
    a = show(t, .15) if t is not None else ''
    return (f'<div class="abs" {a} style="left:{x - size / 2:.0f}px;top:{y - size / 2:.0f}px;width:{size}px;height:{size}px;border-radius:4px;'
            f'background:linear-gradient(180deg,rgba(255,255,255,.35),rgba(255,255,255,.12));border:2px solid {border};box-shadow:0 3px 6px #0007">'
            f'<div style="position:absolute;left:5px;right:5px;top:9px;bottom:6px;background:repeating-linear-gradient(0deg,#FAFAF7 0 3px,#D9D9D4 3px 5px)"></div></div>')


def pantry(t_in, title):
    g = (f'<div class="abs" {show(t_in, .3)} style="left:{PX0}px;top:{PY0}px;width:{PW}px;height:{PH}px;border:3px solid #59616A;border-radius:6px;'
         f'background:repeating-linear-gradient(0deg,rgba(200,210,215,.10) 0 4px,transparent 4px 115px),repeating-linear-gradient(90deg,rgba(200,210,215,.06) 0 2px,transparent 2px 46px),#1E2427"></div>'
         + f'<div class="abs plaque" {show(t_in, .3)} style="left:{PX0 + 20}px;top:{PY0 - 22}px;font-size:24px">{title}</div>')
    g += ''.join(container(x, y, t_in + .2 + i * .012) for i, (x, y) in enumerate(PTS))
    g += txt(PX0 + PW - 640, PY0 + PH + 10, '위에서 본 선반 · 재료 통 하나 = 설명서 조각 · 2차원으로 단순화', cls='sub', size=22, attr=show(t_in, .3))
    return g


def pin(x, y, t, label):
    return (f'<div class="abs" data-kf="{t:.2f}:o=0,top={y - 90};{t + .3:.2f}:o=1,top={y - 54}" style="left:{x - 14}px;top:{y - 90}px;opacity:0">'
            f'<div style="width:28px;height:28px;border-radius:50%;background:{BLU};box-shadow:0 0 0 7px {BLU}44"></div>'
            f'<div style="margin-left:12px;width:4px;height:28px;background:{BLU}"></div></div>'
            + txt(x - 200, y - 112, label, size=28, color=BLU, attr=show(t + .2), style='width:400px;text-align:center'))


# ───────── M11 99.19–108.19 · 18번 뒤·19번: 주문만 새로 벡터(핀)로 → 같은 평면도 → 가까운 통 3개를 쟁반에 ─────────
Q = (660, 470)
near = sorted(PTS, key=lambda p: (p[0] - Q[0]) ** 2 + (p[1] - Q[1]) ** 2)[:3]
lines3 = ''.join(f'<path data-draw="{105.78 + i * .35:.2f}" data-d=".3" d="M{Q[0]} {Q[1]} L{x:.0f} {y:.0f}" stroke="{AMB}" stroke-width="4" fill="none"/>' for i, (x, y) in enumerate(near))
hi3 = ''.join(f'<div class="abs" {show(105.98 + i * .35)} style="left:{x - 24:.0f}px;top:{y - 24:.0f}px;width:48px;height:48px;border-radius:6px;border:4px solid {AMB}"></div>' for i, (x, y) in enumerate(near))
fly = ''.join(f'<div class="abs" data-kf="{107.0 + i * .1:.2f}:o=0,left={x - 17:.0f},top={y - 17:.0f};{107.1 + i * .1:.2f}:o=1,left={x - 17:.0f},top={y - 17:.0f};{107.6 + i * .1:.2f}:o=1,left={1672 + i * 52},top=594" style="opacity:0;width:34px;height:34px">'
              + container(17, 17, None) + '</div>' for i, (x, y) in enumerate(near))
S['M11'] = scene(99.19, 108.19,
    stage('04 창고', lamps_x=(), rail=False, passc=False)
    + pantry(99.19, '창고 · 미리 손질해 둔 재료 통')
    + f'<div class="abs" data-kf="99.48:o=0,left=1650,top=230;99.70:o=1,left=1650,top=230;100.44:o=1,left=1650,top=230;100.80:o=0,left={Q[0] - 100},top={Q[1] - 60}" style="opacity:0">'
    + ticket(0, 0, 230, ['무선 네트워크', '설정 방법'], size=26, cls='free', style='font-family:Noto Sans CJK KR,sans-serif;font-weight:800') + '</div>'
    + pin(Q[0], Q[1], 100.80, '질문 벡터')
    + f'<svg class="abs" style="left:0;top:0" width="1920" height="1080">{lines3}</svg>' + hi3
    + chef(1680, 430, scale=.8, attr=show(103.12))
    + txt(1620, 380, '리트리버', size=34, color=AMB, attr=show(103.12), style='width:240px;text-align:center')
    + f'<div class="abs" {show(104.62)} style="left:1650px;top:630px;width:200px;height:24px;border-radius:6px;background:linear-gradient(180deg,#E3E7EA,#8E969E)"></div>'
    + txt(1600, 670, 'k = 3', cls='mono', size=40, attr=show(104.62), style='width:300px;text-align:center')
    + txt(1600, 730, '최대 3개', size=30, attr=show(106.74), style='width:300px;text-align:center')
    + fly)

# ───────── M12 108.19–114.42 · 20번: 오븐 다이얼 두 개 — 유사도는 클수록, 거리는 작을수록 비슷 ─────────
def oven_dial(cx, label, ticks, idn, note, t_note):
    cy = 450
    tk = ''
    for v, ang in ticks:
        a = math.radians(ang - 90)
        tk += (f'<line x1="{cx + 175 * math.cos(a):.0f}" y1="{cy + 175 * math.sin(a):.0f}" x2="{cx + 200 * math.cos(a):.0f}" y2="{cy + 200 * math.sin(a):.0f}" stroke="#20262B" stroke-width="6"/>'
               f'<text x="{cx + 236 * math.cos(a):.0f}" y="{cy + 12 + 236 * math.sin(a):.0f}" fill="#20262B" font-size="36" font-weight="900" text-anchor="middle" font-family="DejaVu Sans Mono">{v}</text>')
    return (f'<svg class="abs" style="left:0;top:0;overflow:visible" width="1920" height="1080">'
            f'<defs><radialGradient id="bz{idn}" cx="40%" cy="35%"><stop offset="0" stop-color="#F2F4F5"/><stop offset=".7" stop-color="#AEB5BC"/><stop offset="1" stop-color="#7A828A"/></radialGradient>'
            f'<radialGradient id="kb{idn}" cx="40%" cy="35%"><stop offset="0" stop-color="#4A4F55"/><stop offset="1" stop-color="#0B0D0F"/></radialGradient></defs>'
            f'<circle cx="{cx}" cy="{cy}" r="270" fill="url(#bz{idn})"/>{tk}'
            f'<g id="{idn}" style="transform-origin:{cx}px {cy}px"><circle cx="{cx}" cy="{cy}" r="140" fill="url(#kb{idn})"/>'
            f'<rect x="{cx - 22}" y="{cy - 135}" width="44" height="200" rx="18" fill="#22262A"/><rect x="{cx - 7}" y="{cy - 128}" width="14" height="60" rx="7" fill="{AMB}"/></g></svg>'
            + engr(cx - 300, PASS_Y + 50, label, 44, style='width:600px;text-align:center')
            + f'<div class="abs mono" id="{idn}v" style="left:{cx - 150}px;top:{PASS_Y + 110}px;width:300px;text-align:center;font-size:52px;color:{AMB}">0.00</div>'
            + txt(cx - 300, 120, note, size=36, color=GRN, attr=show(t_note), style='width:600px;text-align:center'))


M12JS = r"""
(function(){const prev=window.extra;window.extra=T=>{if(prev)prev(T);
 const p=Math.max(0,Math.min(1,(T-110.84)/2.6)), e=p<.5?4*p*p*p:1-Math.pow(-2*p+2,3)/2;
 const th=90*(1-e), c=Math.cos(th*Math.PI/180), s=c, d=1-c;
 document.getElementById('gs').style.transform=`rotate(${s*90}deg)`;
 document.getElementById('gd').style.transform=`rotate(${(d-1)*90}deg)`;
 document.getElementById('gsv').textContent=s.toFixed(2); document.getElementById('gdv').textContent=d.toFixed(2);
 const a=document.getElementById('av'); const r=th*Math.PI/180; a.setAttribute('x2',(960+120*Math.cos(-r)).toFixed(1)); a.setAttribute('y2',(560+120*Math.sin(-r)).toFixed(1));
 document.getElementById('ath').textContent=Math.round(th)+'°';};})();
"""
S['M12'] = scene(108.19, 114.42,
    stage('04 창고', lamps_x=(), rail=False)
    + f'<div class="abs plaque" {show(108.44)} style="left:760px;top:40px;font-size:34px;padding:8px 26px">점수 다이얼 읽는 법</div>'
    + f'<div {show(109.64)}>' + oven_dial(500, '코사인 유사도', [('-1', -90), ('0', 0), ('1', 90)], 'gs', '클수록 비슷', 111.26) + '</div>'
    + f'<div {show(111.98)}>' + oven_dial(1420, '코사인 거리', [('2', -90), ('1', 0), ('0', 90)], 'gd', '작을수록 비슷', 112.82) + '</div>'
    + f'<svg class="abs" {show(109.64)} style="left:0;top:0;overflow:visible" width="1920" height="1080">'
      f'<line x1="960" y1="560" x2="1080" y2="560" stroke="{TXT}" stroke-width="6" stroke-linecap="round"/>'
      f'<line id="av" x1="960" y1="560" x2="960" y2="440" stroke="{BLU}" stroke-width="6" stroke-linecap="round"/><circle cx="960" cy="560" r="8" fill="{TXT}"/>'
      f'<text id="ath" x="1000" y="540" fill="{TXT}" font-size="28" font-weight="900" font-family="DejaVu Sans Mono">90°</text></svg>'
    + txt(860, 600, '두 벡터의 각도', cls='sub', size=24, attr=show(109.64), style='width:200px;text-align:center'),
    js=M12JS)

# ───────── M13 114.42–118.82 · 21번: 프린터 설명서 창고에 "제주도 관광 명소" 주문 — 근처에 통이 없다 ─────────
JQ = (1480, 300)
S['M13'] = scene(114.42, 118.82,
    stage('04 창고', lamps_x=(), rail=False, passc=False)
    + pantry(114.42, '창고 · 프린터 설명서만 있음')
    + f'<div class="abs" data-kf="116.84:o=0,left=1650,top=700;117.05:o=1,left=1650,top=700;117.40:o=1,left=1650,top=700;117.80:o=0,left={JQ[0] - 100},top={JQ[1] - 40}" style="opacity:0">'
    + ticket(0, 0, 220, ['제주도', '관광 명소'], size=30, cls='free', style='font-family:Noto Sans CJK KR,sans-serif;font-weight:800') + '</div>'
    + pin(JQ[0], JQ[1], 117.80, '제주도 관광 명소'))

# ───────── M14 125.10–134.05 · 23·24번: 거리 자 위의 통 — 멀지만 겹침 → 검색 ≠ 근거 → 램프 앰버, 티켓 "보류" ─────────
AX0, AXW = 200, 1500


def ax(v):
    return AX0 + v * AXW


A = [.15, .24, .33]
B = [.30, .38, .46]
dots = ''.join(container(ax(v), 320, 125.15, 44) for v in A)
dots += ''.join(f'<div class="abs" data-kf="125.82:o=0,left={-120};126.20:o=1,left=0" style="left:0;top:0;opacity:0;width:1920px;height:1px">' + container(ax(v), 490, None, 44, border=BLU) + '</div>' for v in B)
S['M14'] = scene(125.10, 134.05,
    stage('04 창고', lamps_x=(1530,), lamp_keys={0: [(125.10, OFF), (132.94, OFF), (133.10, AMB)]}, rail=False)
    + f'<div class="abs" style="left:{AX0 - 30}px;top:590px;width:{ax(.6) - AX0 + 60:.0f}px;height:50px;background:linear-gradient(180deg,#E3E7EA,#9AA2AA);border-radius:4px;box-shadow:0 8px 16px #000a"></div>'
    + ''.join(f'<div class="abs" style="left:{ax(i / 20) - 2:.0f}px;top:590px;width:4px;height:{24 if i % 2 == 0 else 12}px;background:#20262B"></div>' for i in range(13))
    + ''.join(engr(ax(v) - 40, 612, f'{v:.1f}', 22, style='width:80px;text-align:center') for v in (0, .2, .4, .6))
    + txt(AX0, 652, '코사인 거리 자 (가상 값 · 상위 3개)', cls='sub', size=24)
    + txt(AX0, 248, '무선 네트워크 설정 방법', size=32)
    + txt(AX0, 418, '제주도 관광 명소', size=32, color=BLU, attr=show(125.82))
    + f'<div class="abs" {show(126.68, .3)} style="left:{ax(.30) - 36:.0f}px;top:288px;width:{(.33 - .30) * AXW + 72:.0f}px;height:240px;border:3px dashed {AMB};border-radius:8px;background:{AMB}14"></div>'
    + txt(ax(.30) - 60, 538, '겹침', size=28, color=AMB, attr=show(126.80))
    + dots
    + f'<div class="abs" style="left:1450px;top:{RAIL_Y}px;width:300px;height:16px;border-radius:3px;background:linear-gradient(180deg,#EEF1F3,#6E767E)"></div>'
    + ticket(1420, RAIL_Y + 30, 360, ['제주도 관광 명소', '검색 결과 3건', '<span style="color:#D32F2F">근거 ✕</span>', '<span style="color:#C77700">… 보류</span>'],
             [None, 125.30, 128.88, 132.94], size=32, style='font-family:Noto Sans CJK KR,sans-serif;font-weight:800')
    + engr(1100, PASS_Y + 60, '검색됨 ≠ 근거', 46, attr=show(129.46))
    + engr(1100, PASS_Y + 125, '답을 지어내지 않고 보류', 34, attr=show(131.94), style=f'color:{AMB};text-shadow:none'))

# ───────── M15 134.05–141.65 · 25번: 다시 패스 — 42를 만든 건 화구(파이썬 함수), 홀 직원(모델)이 아님 ─────────
S['M15'] = scene(134.05, 141.65,
    stage('05 다시 패스', lamps_x=(330, 960, 1590), lamp_keys={1: [(134.05, WARM), (137.64, WARM), (137.84, AMB)]})
    + f'<div class="abs" style="left:110px;top:{RAIL_Y + 14}px">' + ticket(0, 0, 250, ['12 + 30'], [134.29], size=44) + '</div>'
    + apron(260, PASS_Y - 212, attr=show(135.96))
    + engr(130, PASS_Y + 60, '모델 (홀)', 40, attr=show(135.96), style=f'color:{BLU};text-shadow:none;width:400px;text-align:center')
    + f'<div class="abs" {show(139.36)} style="left:130px;top:{PASS_Y + 120}px;width:400px;text-align:center"><span class="lbl" data-strike="139.50" data-c="{RED}" style="position:relative;font-size:36px;color:#E9EDF0">계산한 쪽</span></div>'
    + burner(960, on_t=137.64, label='add_numbers(12, 30)', label_t=137.64)
    + plate(1500, PASS_Y - 30, '42', attr=show(138.40), cardsize=56)
    + f'<div class="abs" data-hl="140.30" data-c="{AMB}" {show(140.12)} style="left:700px;top:{PASS_Y - 330}px;width:520px;height:90px;border-radius:6px;background:#14181B;display:flex;align-items:center;justify-content:center">'
      f'<span class="lbl" style="font-size:40px;color:{AMB}">계산한 쪽 = 파이썬 함수</span></div>')

# ───────── M16 141.65–152.85 · 26번: 레일의 티켓 세 장 — 램프가 각자 색으로 켜짐 ─────────
three = [(141.82, '요청', '모델', BLU), (143.24, '검증 · 실행', '프로그램', AMB), (145.38, '확인', '결과와 근거', GRN)]
tks = ''
for i, (t, a, b, c) in enumerate(three):
    x = 330 + i * 600
    tks += (f'<div class="abs" data-kf="{t:.2f}:o=0,top={RAIL_Y - 30};{t + .35:.2f}:o=1,top={RAIL_Y + 14}" style="left:{x - 210}px;top:{RAIL_Y - 30}px;opacity:0;width:420px">'
            f'<div class="tk kr" style="left:0;top:0;width:420px;font-family:Noto Sans CJK KR,sans-serif;font-weight:900;padding-top:24px">'
            f'<div style="height:12px;background:{c};margin:-24px -20px 22px"></div>'
            f'<div style="font-size:62px;line-height:1.2">{a}</div><div style="font-size:38px;color:#555;margin-top:16px">{b}</div></div></div>')
S['M16'] = scene(141.65, 152.85,
    stage('05 다시 패스', lamps_x=(330, 930, 1530), lamp_keys={i: [(141.65, OFF), (t, OFF), (t + .25, c)] for i, (t, _, _, c) in enumerate(three)})
    + tks
    + engr(0, PASS_Y + 70, '세 가지가 지켜질 때', 50, attr=show(147.76, .4), style='width:1920px;text-align:center;color:#E9EDF0;text-shadow:0 2px 0 #0008'))
