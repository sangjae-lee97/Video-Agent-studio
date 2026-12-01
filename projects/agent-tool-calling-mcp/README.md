# agent-tool-calling-mcp — AI 비서가 도구를 쓰는 법 (Tool Calling · MCP · 검색)

출처: 아토믹데브 Lesson 09(S1), Lesson 10(S2), (Quiz) RAG 검색의 원리(S3). 개념 위주(실습 제외, 사용자 지정 2026-12-01).

| 단계 | 상태 | 파일 |
|---|---|---|
| 1 분석 | 완료 | analysis.md |
| 2 낭독 대본 | 완료 (26줄·16구간·1,271자) | script.md, narration/segments.json |
| 3 Typecast 합성·보정 | **v2 사용**: 사용자 청취 반영(2·9·15·20·22번만 재합성, 나머지는 1차 음성 이어 붙임) 151.377초. 원본 80a615a7…, 보정본 local-short-window-v2/narration_balanced.wav 58178d9a…(5/6 경계·25번 시작 수동 수정, 새 포화 0). 원본 최대치 샘플(1차 31개 + n09 8개)은 최종 마스터에서 처리. 이음매·25번 "사십이를" 최종 청취 대기. 1차(150.129초)는 narration/에 보존 | narration-v2/ |
| 4 전편 구성 | v2 음성 기준 23구간, 152.85초(음성 + 여운 1.47초), Flow 7클립 45.52초(29.8%) | production-plan.json |
| 메타포 | 주방 티켓 레일(사용자 선택) | template-spec.md |
| 5 Flow | 7클립 수령·채택, 편집 보정(워터마크 제거 전부, F01 티켓 중복 줄·잡글자 제거, F02 샷1 얼굴 일부 확대로 잘라냄, F07 작은 글자 흐림) → media/flow/fixed/ | flow-request.md, flow-state.json, flow_fix.py, flow_fix_f01_*.py |
| 6 모션그래픽 | v2 완료(2026-12-01): 사용자 지적("메타포가 안 보임")으로 16장면 전부 주방 세트(타일 벽·구리 램프·티켓 레일·패스, 램프 전구 색=상태)로 재제작. v1(일반 상자)은 motion/scenes_v1_generic.py | motion/scenes.py, motion/out/ |
| 7 자막 | 75큐, 표기 사전 적용·전 큐 대조(손 끊기 7줄, MCP 큐 시작 수동) | captions.ko.srt, caption-terms.ko.json, make_srt.py |
| 8 완성 | **renders/AI비서-툴콜링-MCP_완성본_1080p.mp4** 152.83초·3,668프레임·24fps, −17.8 LUFS(alimiter −1 dBFS). 썸네일 renders/AI비서-툴콜링-MCP_썸네일.jpg(1280×720, 320×180 확인). 업로드 문구 renders/youtube.ko.md | assemble.py, asm/edl.txt |

## 확인 범위
- 확인함: 완성본 길이·프레임 수·통합 음량, 30개 시점 프레임(자막 겹침·장면 순서), 모션 16장면 미리보기와 변화 시점 28개 프레임, Flow 보정 구간 표본 프레임, 썸네일 원본·축소.
- 확인 안 함: 처음부터 끝까지 연속 시청·청취(사용자 검토 필요), F01 티켓 보정 구간의 프레임 간 깜빡임은 표본 3장만 봄.

## 다음 행동
1. 사용자 시청 검토 → 수정 요청 반영.
2. 업로드 후 README·Notion에 게시 주소 기록.
