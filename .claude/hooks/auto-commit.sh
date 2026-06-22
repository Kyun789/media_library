#!/usr/bin/env bash
set -euo pipefail

# ----------------------------------------------------------
# auto-commit.sh
# PostToolUse hook: Edit|MultiEdit|Write 후 자동 커밋
#
# 동작:
#   1. 변경분 전체를 git add (스테이징)
#   2. 스테이징된 변경이 없으면 종료
#   3. 스테이징된 파일의 확장자로 커밋 타입을 정해 커밋
#
# push는 하지 않음 (settings.json deny 규칙으로도 차단됨).
#
# ※ 커밋 메시지 "규약"의 단일 출처는 CLAUDE.md > "Git 커밋 정책" 이다.
#    아래 매핑은 그 규약을 자동화한 것일 뿐 — 규약 자체를 바꾸려면 CLAUDE.md를 먼저 고칠 것.
#
# ※ 원본 템플릿은 stdin JSON에서 file_path를 jq로 뽑아 그 파일만 커밋했으나,
#    jq가 없는 Windows/git-bash 환경에서 깨졌다. 그래서 jq 의존성을 제거하고
#    git 스테이징 상태(git diff --cached)에서 직접 정보를 가져온다.
#    (on-stop.sh도 동일하게 git add -A 방식을 쓴다.)
# ----------------------------------------------------------

cd "$CLAUDE_PROJECT_DIR" 2>/dev/null || exit 0
git rev-parse --is-inside-work-tree &>/dev/null || exit 0

# 변경분 전체를 스테이징
git add -A

# 스테이징된 변경이 없으면 종료
git diff --cached --quiet && exit 0

# 스테이징된 파일 중 대표 1개의 확장자로 커밋 타입 결정
TARGET=$(git diff --cached --name-only | grep -vE '/$' | head -1)
BASENAME=$(basename "$TARGET" 2>/dev/null || echo "files")
NAME="${BASENAME%.*}"
EXT="${BASENAME##*.}"

case "$EXT" in
    # --- 소스 코드: 작업 중간 저장 (의미 단위 완성 시엔 수동 커밋 권장) ---
    py)
        MSG="wip: update $NAME" ;;
    # --- 문서 ---
    md|rst|txt)
        MSG="docs: update $BASENAME" ;;
    # --- 설정 ---
    json|toml|cfg|ini|yml|yaml)
        MSG="config: update $BASENAME" ;;
    # --- 셸 스크립트/빌드 ---
    sh)
        MSG="chore: update $BASENAME" ;;
    *)
        MSG="wip: update $BASENAME" ;;
esac

git commit -m "$MSG" 2>/dev/null || true

exit 0
