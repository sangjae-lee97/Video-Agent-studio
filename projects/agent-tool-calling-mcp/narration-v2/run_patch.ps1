# 저장소 루트(Video-Agent-studio)에서 실행: .\projects\agent-tool-calling-mcp\narration-v2\run_patch.ps1
# 사용자 청취 지적 5줄(2·9·15·20·22번)만 Typecast로 다시 합성(줄마다 1회, 재시도 없음, 합계 275자)
# -> 기존 음성의 나머지 구간(o01…o23)과 이어 붙임 -> Whisper 정렬 -> short-window 보정
$ErrorActionPreference = 'Stop'
$py = '.\.venv-supertonic\Scripts\python.exe'
$n = 'projects\agent-tool-calling-mcp\narration-v2'
foreach ($p in 'n02','n09','n15','n20','n22') {
  & $py scripts\typecast_compose.py synth "$n\$p"
  if ($LASTEXITCODE -ne 0) { Write-Host "$p 합성 실패 - 이후 단계 생략"; exit 1 }
}
& $py scripts\typecast_compose.py concat $n "$n\o01" "$n\n02" "$n\o03" "$n\n09" "$n\o10" "$n\n15" "$n\o16" "$n\n20" "$n\o21" "$n\n22" "$n\o23"
if ($LASTEXITCODE -ne 0) { Write-Host '이어 붙이기 실패'; exit 1 }
& $py scripts\transcribe_narration.py "$n\narration.wav" "$n\source.txt" "$n\local-short-window-v1"
if ($LASTEXITCODE -ne 0) { Write-Host '정렬 실패 - 에이전트에게 알려 주세요(단어 시각 수동 매핑)'; exit 1 }
& $py scripts\balance_narration_phrases.py "$n\narration.wav" "$n\local-short-window-v1\sentence-boundaries.json" "$n\local-short-window-v1\transcription.json" "$n\local-short-window-v1\narration_balanced.wav" --mode short-window
Write-Host "완료: $n\local-short-window-v1\narration_balanced.wav"
