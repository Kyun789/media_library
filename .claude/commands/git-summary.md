<!-- [유형무관] 최근 git 이력 정리 + squash 후보 식별. 그대로 사용 가능. -->

최근 git 이력을 정리해서 보여줘.

1. `git log --oneline -20` 으로 최근 20개 커밋 확인
2. wip 커밋이 연속된 구간을 묶어서 "이 구간은 squash 가능" 표시
3. 현재 unstaged/staged 변경 파일도 나열
4. 추천 사항:
   - squash가 필요한 구간이 있으면 interactive rebase 명령 제안
   - 의미 있는 커밋 메시지 재작성 제안 (CLAUDE.md "Git 커밋 정책" 규약 기준)

코드를 수정하지 말고 분석만 해줘.
