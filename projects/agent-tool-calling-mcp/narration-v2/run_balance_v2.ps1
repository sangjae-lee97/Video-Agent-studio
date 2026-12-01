# 저장소 루트에서 실행: .\projects\agent-tool-calling-mcp\narration-v2\run_balance_v2.ps1
# 5/6번 경계·25번 시작을 바로잡은 시각으로 short-window 보정만 다시 실행 (합성 없음)
$ErrorActionPreference = 'Stop'
$py = '.\.venv-supertonic\Scripts\python.exe'
$n = 'projects\agent-tool-calling-mcp\narration-v2'
& $py scripts\balance_narration_phrases.py "$n\narration.wav" "$n\local-short-window-v2\sentence-boundaries.json" "$n\local-short-window-v2\transcription.json" "$n\local-short-window-v2\narration_balanced.wav" --mode short-window
Write-Host "완료: $n\local-short-window-v2\narration_balanced.wav"
