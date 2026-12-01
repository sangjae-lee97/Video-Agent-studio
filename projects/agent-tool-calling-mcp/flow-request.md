# Flow 일괄 요청 — AI 비서가 도구를 쓰는 법 (7클립)

공통 설정: Google Flow 웹 · 가로 16:9 · 720p(1280×720) · **8초** 생성 · 채택 테이크만 무료 1080p 업스케일. 돌려줄 파일명: `F01_1080p.mp4` … `F07_1080p.mp4`.
입력 방식: 7클립 모두 **소재 · 이미지 없음**(텍스트 → 동영상). 모든 Flow 구간의 직전이 모션그래픽이거나(F01은 첫 장면), F06처럼 Flow 뒤라도 새 구도로 하드컷하므로 프레임·이어 붙이기 대상이 없고 업로드할 이미지도 없다. 순서: **F01 먼저**(주방의 기준) → 나머지 자유.
메타포: 주방 티켓 레일(template-spec.md). 장면 안 글자(12 + 30, 42, add_numbers, a = 12, b = 30, 허용 목록, find_notice, 제품 검색·재고 조회·배송 조회, isError: true, 제주도 관광 명소, 무선 네트워크·용지 걸림·양면 인쇄)는 결과에서 철자를 확인하고, 틀리면 편집에서 덮어 보정한다. 로고가 생기면 편집에서 지운다.

> **2026-12-01 개정(F01 수령 후):** F02~F07 주방 설명의 히트 램프를 F01 실제 화면에 맞춰 "copper dome heat lamps"로 바꿨고, F01 티켓에 "12 + 30" 중복 줄과 의미 없는 작은 글자("8 cm", "Tickel:" 등)가 생긴 것을 막기 위해 TEXT 줄을 추가했다. "8 cm"는 티켓 크기 설명("about 8 cm wide")이 인쇄된 것으로 보여 이 표현을 "the width of a hand"로 바꿨다.

| ID | 본편 구간 | 사용 길이 | 대사 |
|---|---|---|---|
| F01 | 0.00–7.90초 | 7.90초 | 1번, 2번 |
| F02 | 19.50–25.70초 | 6.20초 | 5번 |
| F03 | 32.50–39.35초 | 6.85초 | 7번, 8번 |
| F04 | 56.38–63.78초 | 7.40초 | 11번 |
| F05 | 88.30–93.79초 | 5.49초 | 16번 |
| F06 | 93.79–99.19초 | 5.40초 | 17번, 18번 |
| F07 | 118.82–125.10초 | 6.28초 | 22번 |

Flow 합계 45.52초 / 152.85초 = 29.8%. (2026-12-01 음성 v2: 151.377초 + 끝 여운 1.47초. 대본 옆 발화 시각은 1차 음성 기준이며 v2에서는 2번 이후 0.3~1.6초씩 뒤로 밀림 — production-plan.json이 최신)

---

## F01 · 본편 0.00–7.90초 (소스 0.00–7.90초)

**① 해당 대본**

> 1. AI 비서에게 십이 더하기 삼십을 물었습니다. 계산 결과는, 사십이입니다.  (0.00–5.40)
> 2. 그런데, 에이아이가 정말 계산을 했을까요?  (5.94–7.98 · 7.90 이후는 M01로 이어짐)

**② Flow 입력 방식:** **소재 · 이미지 없음 (텍스트 → 동영상)** — 영상의 첫 장면이라 직전 구간이 없고, 참고할 이미지도 없다. 대상 설명 전문으로 주방을 세운다. 이후 Flow 다섯 클립이 같은 주방이므로 **가장 먼저 생성해 보여 주시면** 나머지 프롬프트를 실제 화면에 맞출 수 있다.

**③ 프롬프트 및 적용 방법** — Flow 텍스트 → 동영상, 가로 16:9, 720p, 8초, 이미지 입력 없음. 아래 블록 전체 붙여넣기. 채택 테이크만 1080p 업스케일 후 `F01_1080p.mp4`로 저장.

```text
8-second clip, three hard-cut shots.

Shot 1 (0.0–2.9s): close-up of the black thermal ticket printer at the left end of the pass. A white ticket feeds out and its single printed line is clearly readable in large black type: "12 + 30". The camera pushes in slightly.

Shot 2 (2.9–5.4s): hard cut to a medium shot across the pass under the heat lamps. At 3.4s a plain white plate slides into frame from the right and stops in the center. Standing on the plate is a small white folded card printed in large black type: "42". The card stays sharp and readable until the end of the shot.

Shot 3 (5.4–8.0s): hard cut to a slow dolly back past the plate toward the cooking line behind the pass. Every burner is off, the pans hang clean and cold, there is no steam and no cook — the kitchen looks completely unused, even though the plate has just arrived.

KITCHEN (keep identical in every shot): a modern restaurant kitchen at night. A long, waist-high brushed-stainless-steel pass counter runs left to right, lit from above by a row of four warm amber heat lamps. Above the pass hangs a horizontal stainless-steel ticket rail, a slotted bar that holds paper tickets. Order tickets are narrow white thermal-paper slips, about 8 cm wide, printed in large, crisp black monospace type, with a zigzag torn bottom edge. A compact black thermal ticket printer sits at the left end of the pass. PEOPLE: only hands, arms and torsos are ever visible, never faces. The server wears a black apron over a dark grey shirt; the expediter wears a white chef jacket.

BACKGROUND: behind the pass, the stainless cooking line (burners, flat-top, hanging pans) in soft focus, charcoal-grey square-tiled walls, dark stainless equipment; the only warm light comes from the heat lamps, the rest of the kitchen is cool and dim. The same kitchen in all three shots.

STYLE: photoreal, 35 mm lens, steady practical camera moves, warm amber heat-lamp light against cool charcoal surroundings. Fill the whole 16:9 frame edge to edge. No narration captions, no subtitle bars, no brand logos, no watermark.
```

---

## F02 · 본편 19.50–25.70초 (소스 0.00–6.20초)

**① 해당 대본**

> 5. 음식점으로 치면, 모델은 주문서를 씁니다. 도구는 애드 넘버스, 인자는 에이 십이, 비 삼십.  (19.48–25.34 · "애드 넘버스" 22.70–23.48, "에이 십이, 비 삼십" 24.04–25.34)

**② Flow 입력 방식:** **소재 · 이미지 없음 (텍스트 → 동영상)** — 직전 구간은 M02 모션그래픽(메뉴판 = 도구 정의)이라 이어 붙일 Flow가 없다. 패스로 하드컷하는 새 구도이며, F01과 같은 주방 설명 전문으로 모양을 맞춘다.

**③ 프롬프트 및 적용 방법** — Flow 텍스트 → 동영상, 가로 16:9, 720p, 8초, 이미지 입력 없음. 아래 블록 전체 붙여넣기. 채택 테이크만 1080p 업스케일 후 `F02_1080p.mp4`로 저장.

```text
8-second clip, three hard-cut shots.

Shot 1 (0.0–2.5s): medium shot at the left end of the pass. The server (black apron, hands only) taps quickly on a small black handheld order terminal; the thermal ticket printer next to it starts printing.

Shot 2 (2.5–4.8s): hard cut to a close-up of the ticket feeding out of the printer, printing line by line in large black monospace type. First line, fully visible by 3.0s: "add_numbers". Then by 4.2s two more lines below it: "a = 12" and "b = 30".

Shot 3 (4.8–8.0s): hard cut to a medium close-up of the stainless ticket rail. The server's hand tears off the ticket and slides it into the rail; the three printed lines "add_numbers", "a = 12", "b = 30" face the camera and stay readable. The camera holds still.

KITCHEN (keep identical in every shot): a modern restaurant kitchen at night. A long, waist-high brushed-stainless-steel pass counter runs left to right, lit from above by a row of four copper dome heat lamps with warm amber bulbs. Above the pass hangs a horizontal stainless-steel ticket rail, a slotted bar that holds paper tickets. Order tickets are narrow white thermal-paper slips (the width of a hand), printed in large, crisp black monospace type, with a zigzag torn bottom edge. A compact black thermal ticket printer sits at the left end of the pass. PEOPLE: only hands, arms and torsos are ever visible, never faces. The server wears a black apron over a dark grey shirt; the expediter wears a white chef jacket.

BACKGROUND: behind the pass, the stainless cooking line (burners, flat-top, hanging pans) in soft focus, charcoal-grey square-tiled walls, dark stainless equipment; the only warm light comes from the heat lamps, the rest of the kitchen is cool and dim. The same kitchen in all three shots.

TEXT: every printed item shows only the exact words given in quotes above, each exactly once — no extra lines, no duplicated lines, no measurements, no small print, no other text anywhere.

STYLE: photoreal, 35 mm lens, steady practical camera moves, warm amber heat-lamp light against cool charcoal surroundings. Fill the whole 16:9 frame edge to edge. No narration captions, no subtitle bars, no brand logos, no watermark.
```

---

## F03 · 본편 32.50–39.35초 (소스 0.00–6.85초)

**① 해당 대본**

> 7. 진짜 문제는, 그 주문서를 믿어도 되느냐입니다.  (32.42–36.10)
> 8. 프로그램은 먼저 허용 목록을 봅니다. (뒷부분 "목록에 없는 파일 삭제 도구는…"은 M04)  (36.70–38.76)

**② Flow 입력 방식:** **소재 · 이미지 없음 (텍스트 → 동영상)** — 직전 구간은 M03 모션그래픽(다섯 단계 흐름)이라 이어 붙이기가 불가하다. 패스의 레일로 하드컷하는 새 구도다. F02에서 레일에 꽂은 것과 같은 티켓(같은 세 줄)을 대상 설명에 다시 적어 연속성을 맞춘다.

**③ 프롬프트 및 적용 방법** — Flow 텍스트 → 동영상, 가로 16:9, 720p, 8초, 이미지 입력 없음. 아래 블록 전체 붙여넣기. 채택 테이크만 1080p 업스케일 후 `F03_1080p.mp4`로 저장.

```text
8-second clip, three hard-cut shots.

Shot 1 (0.0–2.4s): low angle along the stainless ticket rail, three tickets hanging in it. The ticket printed "add_numbers / a = 12 / b = 30" slides along the rail toward the camera and stops at the end above the pass.

Shot 2 (2.4–4.5s): hard cut to a medium shot. The expediter (white chef jacket, hands only) pulls that ticket off the rail and holds it up under a heat lamp, reading it. The camera holds still.

Shot 3 (4.5–8.0s): hard cut to a close-up on the pass. Fixed to the steel with tape is a small white laminated card with a printed title "허용 목록" and exactly two lines below it: "add_numbers" and "find_notice". The expediter holds the ticket right next to the card; from 5.2s an index finger slides from the ticket's first line "add_numbers" to the matching line "add_numbers" on the card and stops there.

KITCHEN (keep identical in every shot): a modern restaurant kitchen at night. A long, waist-high brushed-stainless-steel pass counter runs left to right, lit from above by a row of four copper dome heat lamps with warm amber bulbs. Above the pass hangs a horizontal stainless-steel ticket rail, a slotted bar that holds paper tickets. Order tickets are narrow white thermal-paper slips (the width of a hand), printed in large, crisp black monospace type, with a zigzag torn bottom edge. A compact black thermal ticket printer sits at the left end of the pass. PEOPLE: only hands, arms and torsos are ever visible, never faces. The server wears a black apron over a dark grey shirt; the expediter wears a white chef jacket.

BACKGROUND: behind the pass, the stainless cooking line (burners, flat-top, hanging pans) in soft focus, charcoal-grey square-tiled walls, dark stainless equipment; the only warm light comes from the heat lamps, the rest of the kitchen is cool and dim. The same kitchen in all three shots.

TEXT: every printed item shows only the exact words given in quotes above, each exactly once — no extra lines, no duplicated lines, no measurements, no small print, no other text anywhere.

STYLE: photoreal, 35 mm lens, steady practical camera moves, warm amber heat-lamp light against cool charcoal surroundings. Fill the whole 16:9 frame edge to edge. No narration captions, no subtitle bars, no brand logos, no watermark.
```

---

## F04 · 본편 56.38–63.78초 (소스 0.00–7.40초)

**① 해당 대본**

> 11. 도구가 늘어나면요? 제품 검색, 재고 조회, 배송 조회. 시스템마다 연결 코드를 따로 짜야 할 수 있습니다.  (55.40–62.36 · "제품 검색" 57.22, "재고 조회" 58.14, "배송 조회" 58.82, "시스템마다" 59.92)

**② Flow 입력 방식:** **소재 · 이미지 없음 (텍스트 → 동영상)** — 직전 구간은 M06 모션그래픽(요청 vs 책임)이라 이어 붙이기가 불가하다. 같은 패스로 하드컷하되, 프린터 한 대 자리에 서로 다른 주문 단말기 세 대가 놓인 새 구도다.

**③ 프롬프트 및 적용 방법** — Flow 텍스트 → 동영상, 가로 16:9, 720p, 8초, 이미지 입력 없음. 아래 블록 전체 붙여넣기. 채택 테이크만 1080p 업스케일 후 `F04_1080p.mp4`로 저장.

```text
8-second clip, three hard-cut shots.

Shot 1 (0.0–2.0s): wide shot over the pass from slightly above. Where the single ticket printer used to be, three different order terminals now stand side by side, clearly mismatched: a boxy beige terminal, a glossy red terminal with a small screen, and a slim silver terminal.

Shot 2 (2.0–4.6s): hard cut to a slow track from left to right along the front of the three terminals. Each has a small white label plate on its front, printed in black: "제품 검색" on the beige one, "재고 조회" on the red one, "배송 조회" on the silver one. Each plate is readable as the camera passes it.

Shot 3 (4.6–8.0s): hard cut to a low angle behind the three terminals. Each one has its own completely different cable — a coiled black cord, a flat grey ribbon cable, a thick cable with a bulky adapter box — tangled together, and each plugged into a different, differently shaped socket on the steel back panel of the pass. The camera slowly pushes in on the tangle.

KITCHEN (keep identical in every shot): a modern restaurant kitchen at night. A long, waist-high brushed-stainless-steel pass counter runs left to right, lit from above by a row of four copper dome heat lamps with warm amber bulbs. Above the pass hangs a horizontal stainless-steel ticket rail, a slotted bar that holds paper tickets. Order tickets are narrow white thermal-paper slips (the width of a hand), printed in large, crisp black monospace type, with a zigzag torn bottom edge. A compact black thermal ticket printer sits at the left end of the pass. PEOPLE: only hands, arms and torsos are ever visible, never faces. The server wears a black apron over a dark grey shirt; the expediter wears a white chef jacket.

BACKGROUND: behind the pass, the stainless cooking line (burners, flat-top, hanging pans) in soft focus, charcoal-grey square-tiled walls, dark stainless equipment; the only warm light comes from the heat lamps, the rest of the kitchen is cool and dim. The same kitchen in all three shots.

TEXT: every printed item shows only the exact words given in quotes above, each exactly once — no extra lines, no duplicated lines, no measurements, no small print, no other text anywhere.

STYLE: photoreal, 35 mm lens, steady practical camera moves, warm amber heat-lamp light against cool charcoal surroundings. Fill the whole 16:9 frame edge to edge. No narration captions, no subtitle bars, no brand logos, no watermark.
```

---

## F05 · 본편 88.30–93.79초 (소스 0.00–5.20초)

**① 해당 대본**

> 16. 응답이 왔다고 성공한 것도 아닙니다. 결과에 오류 표시가 붙으면, 그 작업은 실패죠.  (87.48–92.00 · "결과에" 89.50)

**② Flow 입력 방식:** **소재 · 이미지 없음 (텍스트 → 동영상)** — 직전 구간은 M10 모션그래픽(MCP ≠ 모델)이라 이어 붙이기가 불가하다. 패스로 하드컷하는 새 구도다.

**③ 프롬프트 및 적용 방법** — Flow 텍스트 → 동영상, 가로 16:9, 720p, 8초, 이미지 입력 없음. 아래 블록 전체 붙여넣기. 채택 테이크만 1080p 업스케일 후 `F05_1080p.mp4`로 저장.

```text
8-second clip, three hard-cut shots.

Shot 1 (0.0–1.9s): medium shot across the pass under the heat lamps. A plate covered with a polished stainless-steel cloche slides in from the right and stops in the center — an order has come back.

Shot 2 (1.9–3.0s): hard cut to a closer shot. The expediter's hand (white chef jacket) lifts the cloche straight up and out of frame.

Shot 3 (3.0–8.0s): hard cut to a top-down close-up of the plate. The plate is empty except for a small bright red tag lying on it, printed in bold white monospace type: "isError: true". The tag stays sharp and readable; the camera holds still.

KITCHEN (keep identical in every shot): a modern restaurant kitchen at night. A long, waist-high brushed-stainless-steel pass counter runs left to right, lit from above by a row of four copper dome heat lamps with warm amber bulbs. Above the pass hangs a horizontal stainless-steel ticket rail, a slotted bar that holds paper tickets. Order tickets are narrow white thermal-paper slips (the width of a hand), printed in large, crisp black monospace type, with a zigzag torn bottom edge. A compact black thermal ticket printer sits at the left end of the pass. PEOPLE: only hands, arms and torsos are ever visible, never faces. The server wears a black apron over a dark grey shirt; the expediter wears a white chef jacket.

BACKGROUND: behind the pass, the stainless cooking line (burners, flat-top, hanging pans) in soft focus, charcoal-grey square-tiled walls, dark stainless equipment; the only warm light comes from the heat lamps, the rest of the kitchen is cool and dim. The same kitchen in all three shots.

TEXT: every printed item shows only the exact words given in quotes above, each exactly once — no extra lines, no duplicated lines, no measurements, no small print, no other text anywhere.

STYLE: photoreal, 35 mm lens, steady practical camera moves, warm amber heat-lamp light against cool charcoal surroundings. Fill the whole 16:9 frame edge to edge. No narration captions, no subtitle bars, no brand logos, no watermark.
```

---

## F06 · 본편 93.79–99.19초 (소스 0.00–5.40초)

**① 해당 대본**

> 17. 이제 검색 도구 안으로 들어가 봅시다.  (92.68–94.72)
> 18. 문서는 미리 조각내 임베딩해서 저장해 둡니다. (뒷부분 "질문이 오면…"은 M11)  (95.40–97.54)

**② Flow 입력 방식:** **소재 · 이미지 없음 (텍스트 → 동영상)** — 직전 구간이 F05(Flow)지만 동작·카메라가 이어지지 않는 하드컷 새 구도(패스 → 창고)라 이어 붙이기·프레임 대상이 아니다. 이미 생성된 화면을 소재로 넣지 않는 지침에 따라, 창고 설명 전문으로 세운다. F07과 같은 창고다.

**③ 프롬프트 및 적용 방법** — Flow 텍스트 → 동영상, 가로 16:9, 720p, 8초, 이미지 입력 없음. 아래 블록 전체 붙여넣기. 채택 테이크만 1080p 업스케일 후 `F06_1080p.mp4`로 저장.

```text
8-second clip, three hard-cut shots.

Shot 1 (0.0–2.4s): the camera moves from the back of the dim kitchen line through a pair of stainless-steel swinging doors and into the walk-in pantry; the doors swing shut behind the camera.

Shot 2 (2.4–4.0s): hard cut to a wide shot down the pantry aisle: tall wire shelves on both sides, filled with rows of identical clear containers of cut manual pages, each with a small white label showing a short row of numbers such as "0.12  -0.53  0.88".

Shot 3 (4.0–8.0s): hard cut to a medium close-up of one shelf. A hand in a white chef jacket sets one more labeled container of cut manual pages into the last free slot in a row, then withdraws. The camera holds still.

PANTRY (keep identical in every shot): a walk-in pantry behind the kitchen with tall chrome wire shelves on both sides of a narrow aisle. The shelves are filled, in neat rows, with identical clear square food-storage containers. Each container holds a neat stack of cut printed manual pages (white paper with small black printer diagrams and text) and has a small white label on its front. PEOPLE: only hands and arms in a white chef jacket, never faces.

BACKGROUND: brushed-steel walls and a grey epoxy floor, cool white overhead light from a single ceiling fixture, a faint warm amber spill of heat-lamp light from the kitchen doorway behind; no windows. The same pantry in all three shots.

TEXT: every printed item shows only the exact words given in quotes above, each exactly once — no extra lines, no duplicated lines, no measurements, no small print, no other text anywhere.

STYLE: photoreal, 35 mm lens, steady practical camera moves, warm amber heat-lamp light against cool charcoal surroundings. Fill the whole 16:9 frame edge to edge. No narration captions, no subtitle bars, no brand logos, no watermark.
```

---

## F07 · 본편 118.82–125.10초 (소스 0.00–6.60초)

**① 해당 대본**

> 22. 별도의 기준이 없다면, 그래도 문서가 돌아올 수 있습니다. 가진 자료 중 가까운 순서로 고르니까요.  (117.54–123.32 · "가진 자료 중" 121.20)

**② Flow 입력 방식:** **소재 · 이미지 없음 (텍스트 → 동영상)** — 직전 구간은 M13 모션그래픽(창고 평면도에 찍힌 "제주도 관광 명소" 주문)이라 이어 붙이기가 불가하다. F06과 같은 창고 설명 전문으로 맞추고, 마지막 샷은 F01~F05와 같은 패스다.

**③ 프롬프트 및 적용 방법** — Flow 텍스트 → 동영상, 가로 16:9, 720p, 8초, 이미지 입력 없음. 아래 블록 전체 붙여넣기. 채택 테이크만 1080p 업스케일 후 `F07_1080p.mp4`로 저장.

```text
8-second clip, three hard-cut shots.

Shot 1 (0.0–2.2s): medium shot in the pantry. A white thermal ticket is clipped to the end of a shelf, its single printed line clearly readable in large black type: "제주도 관광 명소".

Shot 2 (2.2–4.4s): hard cut. A hand in a white chef jacket takes three clear containers of cut manual pages, one after another, from the shelf right next to that ticket and sets them on a stainless-steel tray.

Shot 3 (4.4–8.0s): hard cut to the stainless pass under the warm amber heat lamps. The tray with the three containers is set down next to the same ticket "제주도 관광 명소". The front labels of the three containers are readable, printed in black: "무선 네트워크", "용지 걸림", "양면 인쇄". The camera holds still.

KITCHEN (shot 3, same kitchen as the other clips): a modern restaurant kitchen at night. A long, waist-high brushed-stainless-steel pass counter runs left to right, lit from above by a row of four copper dome heat lamps with warm amber bulbs. Above the pass hangs a horizontal stainless-steel ticket rail, a slotted bar that holds paper tickets. Order tickets are narrow white thermal-paper slips (the width of a hand), printed in large, crisp black monospace type, with a zigzag torn bottom edge. A compact black thermal ticket printer sits at the left end of the pass. PEOPLE: only hands, arms and torsos are ever visible, never faces. The server wears a black apron over a dark grey shirt; the expediter wears a white chef jacket. PANTRY (shots 1–2): a walk-in pantry behind the kitchen with tall chrome wire shelves on both sides of a narrow aisle. The shelves are filled, in neat rows, with identical clear square food-storage containers. Each container holds a neat stack of cut printed manual pages (white paper with small black printer diagrams and text) and has a small white label on its front. PEOPLE: only hands and arms in a white chef jacket, never faces.

BACKGROUND: brushed-steel walls and a grey epoxy floor, cool white overhead light from a single ceiling fixture, a faint warm amber spill of heat-lamp light from the kitchen doorway behind; no windows. Shots 1–2 in this pantry; shot 3 at the pass of the kitchen: stainless cooking line in soft focus, charcoal-grey tiled walls, warm heat-lamp light.

TEXT: every printed item shows only the exact words given in quotes above, each exactly once — no extra lines, no duplicated lines, no measurements, no small print, no other text anywhere.

STYLE: photoreal, 35 mm lens, steady practical camera moves, warm amber heat-lamp light against cool charcoal surroundings. Fill the whole 16:9 frame edge to edge. No narration captions, no subtitle bars, no brand logos, no watermark.
```
