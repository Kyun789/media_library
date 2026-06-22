#!/usr/bin/env bash
set -euo pipefail

# ----------------------------------------------------------
# on-stop.sh  (고정 — 그대로 사용)
# Stop hook: Claude가 응답을 마칠 때 실행
#
# 동작:
#   1. 아직 커밋 안 된 변경이 있으면 최종 커밋
#   2. 이번 세션에서 몇 개 파일이 변경됐는지 요약 출력
#
# PostToolUse auto-commit과 조합하면:
#   - 파일 편집마다 wip 커밋 (세밀한 이력)
#   - 응답 끝에 누락된 변경 최종 수거
# ----------------------------------------------------------

cd "$CLAUDE_PROJECT_DIR" 2>/dev/null || exit 0
git rev-parse --is-inside-work-tree &>/dev/null || exit 0

# 커밋 안 된 변경 수거
git add -A
if ! git diff --cached --quiet; then
    CHANGED=$(git diff --cached --name-only | wc -l | tr -d ' ')
    git commit -m "checkpoint: ${CHANGED} file(s) updated by Claude" 2>/dev/null || true
fi

exit 0
