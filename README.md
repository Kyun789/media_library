# Claude Code 범용 기반 파일 세트

새 프로젝트에서 Claude Code를 쓸 때 **루트에 복사해 바로 사용하는 출발점**.
모든 가변 부분에는 `{{자리표시자}}` 와 여러 프로젝트 유형의 `<!-- 예시 -->` 블록이 들어 있다.

## 적용 순서

1. 이 세트(`CLAUDE.md`, `.claudeignore`, `.claude/`)를 새 프로젝트 루트에 복사한다.
2. **이 프로젝트의 실제 환경을 먼저 조사**한다 — 스택, 빌드/테스트/실행 명령,
   디렉토리 구조, 패키지 매니저, 검증 수단, 관습.
   - ⚠️ 예시 블록은 **참고용 패턴**일 뿐이다. 대표 5종(compiled-app / web-fullstack /
     cli-library / data-notebook / docs-content)에 매몰되지 말고, 모바일·게임·
     인프라(IaC)·임베디드 등 **이 프로젝트에 가장 잘 맞는 값을 직접 찾아** 채운다.
3. 조사 결과에 맞는 블록만 남기고 **해당 없는 `<!-- 예시 -->` 블록은 삭제**한다.
4. `{{...}}` 자리표시자를 실제 값으로 채운다.
5. 각 파일 상단의 안내 주석(사용법 박스)도 마지막에 삭제한다.
6. 셸 훅에 실행 권한 부여: `chmod +x .claude/hooks/*.sh`

> Claude Code에게 한 번에 맡기려면:
> "이 프로젝트의 환경을 조사한 뒤, CLAUDE.md·settings.json·.claudeignore·각 커맨드의
> 예시 블록 중 맞는 것만 남기고 {{...}}를 실제 값으로 채워줘. 확정 전에 무엇을
> 남기고 지울지 먼저 보여줘."

## 비코드 프로젝트

`docs-content`(문서/콘텐츠) 유형도 정식 지원한다. CLAUDE.md의
"코드 작성 규칙" 옆에 **문서용 대체 블록**이 주석으로 들어 있으니, 코드 규칙 블록을
지우고 문서 블록을 활성화하면 된다.

## 파일 구성

| 파일 | 성격 | 비고 |
|---|---|---|
| `CLAUDE.md` | 고정+가변 | 유형 선언 줄, 작성/커밋/버전 규칙, 안티패턴, secret, 세션 체크리스트, 비코드 대체 블록 |
| `.claudeignore` | 고정+가변 | 공통 제외 + 유형별 주석 해제 |
| `.claude/settings.json` | deny/hooks 고정 · allow 가변 | allow는 최소권한으로 직접 채움 |
| `.claude/hooks/on-stop.sh` | 고정 | 그대로 사용 |
| `.claude/hooks/auto-commit.sh` | 골격 고정 · 매핑 가변 | 커밋 규약 출처는 CLAUDE.md |
| `.claude/commands/review.md` | 유형무관 | 스펙 대비 구현 점검 |
| `.claude/commands/next-task.md` | 유형무관 | 다음 작업 선정 + 승인 흐름 |
| `.claude/commands/git-summary.md` | 유형무관 | 이력 정리 + squash 후보 |
| `.claude/commands/commit.md` | 유형무관 | 의미 단위 커밋 메시지 |
| `.claude/commands/build.md` | 유형종속 | 빌드/검증 |
| `.claude/commands/bugcheck.md` | 유형종속 | 버그/품질 스캔 |
| `.claude/commands/optimize.md` | 유형종속 | 성능 최적화 |
| `.claude/commands/explain.md` | 유형종속(약) | 모듈/흐름 설명 |

## 설계 원칙

- **커밋 규약의 단일 출처는 `CLAUDE.md`** — 스크립트/커맨드는 참조만 한다.
- **고정 / 가변 분리** — 안전 규칙·git 철학·워크플로는 고정, 환경 의존은 가변.
- **예시보다 조사 우선** — 모든 가변 블록은 "먼저 조사하라"는 지시를 동반한다.
