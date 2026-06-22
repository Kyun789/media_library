# 04_github

GitHub 강의 자료 정리.  
PPT: github01 ~ github03  
datacamp: datacamp-05

---

## Chapter 1 — GitHub이란? / Repository / README

### PPT

#### 왜 GitHub을 배워야 하는가?
- "GitHub은 개발자의 이력서다" — 실리콘밸리 채용 담당자들은 GitHub 프로필을 면접 전에 먼저 확인
- 혼자 짠 코드도 잃지 않는다 (클라우드에 모든 버전 안전 보관)
- 팀 프로젝트가 가능해진다 (여러 명이 동시에 코딩)
- 오픈소스 생태계의 입장권 (전 세계 개발자 도구 사용 및 기여)
- 취업·인턴 지원 시 필수

#### 숫자로 보는 GitHub
- 1억+ 전 세계 개발자가 사용
- 420M 공개 저장소 수 (2024년 기준)
- 90%↑ Fortune 100 기업이 GitHub을 사용

#### GitHub이란?
- 클라우드 기반 코드 호스팅 서비스
- 버전 관리(Version Control): 파일이 바뀌어 온 모든 흔적을 자동으로 기록
- 협업 플랫폼: 여러 명이 동시에 같은 프로젝트를 작업
- 유사 서비스: GitLab, Bitbucket, Codeberg

#### GitHub과 Git은 다릅니다
- Git: 소프트웨어(도구). 내 컴퓨터에 설치하는 버전 관리 프로그램. 터미널/명령어로 사용. 오프라인에서도 동작. Linus Torvalds가 개발
- GitHub: 웹 서비스(플랫폼). Git을 위한 클라우드 호스팅 + 협업 도구. 웹 브라우저로 사용. Microsoft가 2018년 인수
- Git은 "엔진", GitHub은 그 엔진을 누구나 쉽게 쓸 수 있게 한 "자동차"

#### GitHub의 용도
- 프로젝트 저장 (코드와 문서를 안전하게 보관)
- 변경 이력 추적 (누가 언제 무엇을 바꿨는지 기록)
- 팀원과 협업 (여러 명이 같은 코드를 함께 작성)
- 포트폴리오 공개 (자신의 코드를 세상에 보여주기)
- 코드 검색·발견 (다른 개발자의 코드를 참고·학습)
- 오픈소스 기여

#### 협업과 버전 관리
- 브랜치(branch): 독립적인 작업 공간. 검토 후 main(메인)에 통합(merge)
- 한 파일을 여러 사람이 동시에 작업 가능
- 변경 사항을 단계별로 추적·확인

#### Repository(저장소)란?
- "repo"는 프로젝트의 모든 파일과 변경 이력을 담는 "폴더 + 시간 여행 기능"
- LOCAL REPO (내 컴퓨터): `data/`, `main.py`, `README.md`, `.git/` 등
- REMOTE REPO (GitHub 클라우드): `github.com/내아이디/프로젝트`
- 두 저장소 간 동기화

#### 새 Repository 만들기
1. GitHub 로그인
2. `+` 버튼 클릭 → "New repository" 선택
3. 정보 입력: 저장소 이름, 설명, 공개/비공개 여부 설정
4. "Create repository" 클릭
- 저장소 이름: 짧고 기억하기 쉽게 (예: `python-study`, `weather-app`). 한글이나 공백 피하기
- Public: 포트폴리오 활용 가능. Private: 본인만 볼 수 있음

#### 저장소 만들 때 함께 설정할 파일
- `README.md`: 프로젝트 설명서. 저장소 첫 화면에 자동으로 표시 (강력 추천)
- `.gitignore`: Git이 무시할 파일 목록. 비밀번호, 임시 파일, 가상환경 폴더 등. Python 템플릿 선택
- `LICENSE`: 다른 사람이 내 코드를 어떻게 사용할 수 있는지 정의. 공개 시 권장

#### 저장소 화면 둘러보기
- Code: 프로젝트 파일과 폴더를 보고 편집
- Issues: 버그, 할일, 기능 요청을 추적
- Pull requests: 코드 변경 제안과 리뷰
- Projects: 칸반보드로 작업 관리
- Wiki: 프로젝트 문서/가이드
- Settings: 저장소 이름, 권한, 협업자 관리

#### README는 Markdown으로 씁니다
- Markdown: 간단한 기호로 글에 서식을 입히는 텍스트 문법. 확장자: `.md`

| Markdown 작성 | 실제 표시 결과 |
|---|---|
| `# 제목 1` | 제목 1 (가장 큰 헤딩) |
| `## 제목 2` | 제목 2 |
| `**굵게**` | **굵게** |
| `*기울임*` | *기울임* |
| `[링크](url)` | 링크 |
| `- 항목` | 항목 |

#### 좋은 README 작성법
- 필수 요소: 프로젝트 제목, 한 줄 소개, 사용한 기술/언어, 설치 및 실행 방법, 프로젝트 구조
- 있으면 좋은 것: 시작 동기, 스크린샷/데모 GIF, 참고 자료, 현재 한계점과 개선 계획, 기여 방법

---

### datacamp (datacamp-05 — Chapter 1~2)

#### GitHub이란?
- 클라우드 기반 호스팅 서비스. 코드를 업로드하고 추적(버전 관리)
- 프로젝트/파일 저장·추적, 협업, 소셜 네트워크, 오픈소스 프로젝트 참여
- Git vs GitHub: Git은 독립적으로 사용 가능한 버전 관리 소프트웨어. GitHub은 Git을 기반으로 더 쉽게 관리하고 협업하는 플랫폼

#### GitHub 저장소 (Repository)
- 프로젝트 관련 파일과 과거 버전 기록을 담는 저장소
- 원격 저장소(remote repo): 인터넷에 저장됨
- Public: 누구나 볼 수 있음. Private: 초대받은 사람만 접근

#### 새 저장소 만들기
- `+` 버튼 → New repository. 이름 입력, Public/Private 선택
- README: 프로젝트 가이드. 협업 시 특히 중요
- `.gitignore`: 커밋하지 않을 파일 지정. 기밀 정보 포함 파일 차단
- About 섹션: 저장소 설명. 기어 아이콘으로 편집 가능

#### Markdown 기초
- `# ~ ######`: 헤딩 1~6단계 (# 개수가 많을수록 작은 헤딩)
- `*italic*` 또는 `_italic_`: 기울임
- `**bold**` 또는 `__bold__`: 굵게
- `[text](url)`: 하이퍼링크
- `![alt text](image_url)`: 이미지 삽입
- Edit 탭에서 작성 → Preview 탭에서 미리보기

#### 좋은 README 구성
- 필수: 프로젝트 제목, 사용 기술 및 이유, 분석 과정, 목차
- 선택: 프로젝트 배경/동기, 한계점, 문제 해결 요약, 의도된 사용법, 출처/크레딧

---

## Chapter 2 — 저장소 관리, 브랜치, 인증

### PPT

#### 저장소 구조 수정하기
- 새 파일 만들기: `Add file` → `Create new file` → 이름 입력 → 내용 작성 → Commit
- `requirements.txt`: 사용하는 라이브러리 목록 표준 파일

#### 커밋(Commit) 이해하기
- 커밋 메시지: 변경 내용을 한 줄로 요약 (필수). 예: "Add requirements file"
- 선택적 설명: 왜 변경했는지, 무엇이 달라졌는지 자세히 기록
- 커밋 옵션: main 브랜치에 바로 적용 vs 새 브랜치를 만들어 PR 보내기

#### 파일 업로드 & 디렉토리 만들기
- 파일 업로드: `Add file` → `Upload files` → 파일 끌어놓거나 클릭 선택
- 디렉토리 만들기: 파일 이름 입력란에 `/` 입력 시 폴더 자동 생성
  - 빈 폴더는 만들 수 없으므로 파일과 함께 만들어야 함

#### 파일 수정 & 삭제
- 수정: 파일 클릭 → 연필(✎) 아이콘 클릭 → 수정 후 커밋
- 삭제: 파일 클릭 → 휴지통(🗑) 아이콘 클릭 → 커밋
- Git은 모든 이력을 기록하므로 커밋 히스토리에서 언제든 복구 가능

#### 브랜치(branch)란?
- 같은 프로젝트의 독립적인 작업 공간
- 여러 사람이 동시에 작업할 수 있고, 서로의 변경 사항이 충돌하지 않도록 보호
- `main` → `feature/la_liga`, `feature/premier_league` 분기

#### 브랜치 생성 · 전환 · 비교
- 생성(CREATE): `[Branches]` → `[New branch]` → 이름 입력 → Branch source = main
- 전환(SWITCH): 저장소 첫 화면의 브랜치 드롭다운 클릭 → 원하는 브랜치 선택
- 비교(COMPARE): `[Compare & pull request]` 알림 확인 → 두 브랜치의 차이점 표시

#### 브랜치 보호 규칙
- Settings → Branches → Add rule
- Pull Request 필수: merge 전 PR을 통한 변경 사항 검토
- 리뷰 승인 요구: 팀원 1명 이상 승인 후 merge 가능
- 삭제 권한 제한: 보호된 브랜치는 관리자만 삭제 가능

#### 저장소 접근 권한
- Public: 누구나 코드를 볼 수 있음. 오픈소스 및 포트폴리오에 적합
- Private: 초대받은 사람만 접근. 민감한 데이터 보호, 상업적 프로젝트에 적합
- 협업자(Collaborator) 추가: Settings → Collaborators → Add people → 사용자 검색 후 초대

#### Personal Access Token (PAT)
- 터미널에서 비밀번호 대신 사용하는 인증 토큰
- 2021년 8월부터 비밀번호 대신 필수
- GitHub 웹사이트에서는 필요 없음 (터미널 전용)
- 비밀번호보다 더 안전하고 권한 범위 지정 가능

#### PAT 생성하고 사용하기
1. 프로필 메뉴 → Settings
2. 왼쪽 사이드바 맨 아래 → Developer settings
3. Personal access tokens → Generate new token
4. Note(이름)와 Expiration(만료일) 설정
5. Select scopes: 필요한 권한 선택 (예: `repo`)
6. 터미널에서 비밀번호 대신 PAT 입력
- ⚠️ PAT는 절대 다른 사람과 공유하거나 코드에 포함하지 말 것

---

### datacamp (datacamp-05 — Chapter 3~5)

#### 저장소 구조 수정
- 새 파일 생성: `Add file` → `Create new file` → 이름(확장자 포함) → 내용 → 커밋
- 파일 업로드: `Add file` → `Upload files` → 드래그 또는 클릭으로 파일 선택
- 디렉토리 생성: 파일 이름란에 `/` 입력으로 폴더 생성. 파일과 함께 커밋
- 파일 수정: 파일 클릭 → 연필 아이콘 → 수정 → 커밋
- 파일 삭제: 파일 클릭 → 휴지통 아이콘 → 커밋

#### 브랜치
- 동시에 다른 프로젝트 영역에서 작업 가능. 충돌 방지
- 기본 브랜치: `main`
- 새 브랜치 생성: 브랜치 아이콘 → 브랜치 목록 → `New branch` → 이름 입력 → Create
- 브랜치 전환: 브랜치 드롭다운 → 원하는 브랜치 선택
- 일반적으로 main 브랜치에는 완성된 작업만 유지

#### 브랜치 보호 규칙
- Settings → Branches → Add rule
- `Require a pull request before merging`: merge 전 PR 필수
- `Require approvals`: 지정한 수의 승인 필요 (기본값: 1)
- 브랜치 이름 패턴 입력 후 옵션 선택

#### 저장소 접근 제어
- Private 이유: 개인정보 포함 데이터, 상업적 코드 보호 등
- Private 저장소 생성: `New repository` → Private 선택
- 협업자 추가: Settings → Collaborators → `Add people` → 사용자명/이메일로 검색 → 초대
- 초대 수락 전까지 `Pending Invite` 상태

#### Personal Access Token (PAT)
- 터미널에서 Git 명령(`clone`, `fetch`, `pull`, `push`)시 비밀번호 대신 사용
- 2021년 8월부터 비밀번호 인증 제거됨
- 생성: Settings → Developer settings → Personal access tokens → Generate new token
- Note(이름), Expiration(만료 기간), Scope(권한 범위, `repo` 선택) 설정
- 생성 후 반드시 복사 (이후 다시 볼 수 없음)
- 터미널에서 username 입력 후 password 대신 PAT 붙여넣기

---

## Chapter 3 — Clone, Fork, Issues, Pull Requests

### PPT

#### Cloning이란?
- GitHub의 저장소를 내 로컬 컴퓨터로 복제. 원본과 연결된 채로 작업
- 변경 사항을 양방향으로 주고받기 가능 (push/pull)
- Clone은 '연결된 복사본'

#### git clone — 한 줄로 저장소 복제
```bash
git clone https://github.com/user/repo.git
cd repo
```
1. GitHub 저장소 페이지로 이동
2. Code 버튼 클릭 → HTTPS URL 복사
3. 터미널에서 `git clone` 실행
- 비공개 저장소를 복제할 때는 로그인 또는 PAT 필요

#### Forking이란?
- GitHub 안에서 내 계정에 독립된 복사본 만들기
- 공개 저장소는 누구나 자유롭게 fork 가능
- 원본과 분리되어 있어 위험 부담 없이 자유롭게 실험
- 변경사항은 Pull Request로 원본에 제안

#### Clone vs Fork
| | CLONE | FORK |
|---|---|---|
| 위치 | 내 컴퓨터에 연결된 사본 | GitHub 계정에 독립된 저장소 |
| 방법 | Git 명령어 (push/pull) | GitHub 안에서 모든 작업 가능 |
| 변경 반영 | push/pull로 동기화 | Pull Request로 제출 |
| 권한 | 협업자 권한 필요 (push 시) | 공개 저장소는 누구나 가능 |
| 적합한 상황 | 팀 내부 협업 | 오픈소스 기여·실험 |

#### GitHub Issues — 프로젝트의 '할 일 게시판'
- 버그 추적, 기능 제안, 작업 관리, 팀 커뮤니케이션
- Issues 탭 → New issue → 제목 + 본문(Markdown) + Submit

#### Issue 만들기
1. Issues 탭 → New issue 클릭
2. 명확한 제목 작성
3. 본문에 배경·재현 방법·기대 결과 정리
4. 체크리스트로 세부 작업 분해 (`- [ ]`)
5. 담당자 지정 후 Submit
- Assign(담당자): 이 이슈를 처리할 사람
- Tag(@멘션): 이슈를 읽어야 할 사람

#### Issue 운영하기
- 댓글 달기: 추가 정보, 진행상황 토론
- 다른 이슈 링크: `#번호` 앞에 `#` 붙여 자동 연결
- 이전 댓글 인용: `···` 메뉴 → Quote reply
- 이슈 닫기: Close with comment (완료 또는 미계획으로 닫기)
- 닫힌 이슈도 검색·재오픈 가능. 기록은 영구적으로 보존

#### Pull Request (PR) — 변경사항을 '제안'하는 방법
- 내가 만든 변경사항을 원본 브랜치에 합쳐달라고 요청
- 팀원들이 코드를 검토할 수 있게 해줌
- main이 아닌 별도 브랜치에서 작업하는 것이 원칙
- PR 승인 = 두 브랜치가 합쳐짐(merge)

#### PR 워크플로우
1. STEP 1: 브랜치 생성 — main에서 새 브랜치를 만들고 작업 시작
2. STEP 2: 변경사항 커밋 — 코드를 수정하고 commit + push로 올리기
3. STEP 3: New pull request — GitHub에서 PR을 새로 생성 시작
4. STEP 4: 비교 & 작성 — base·compare 브랜치 선택, 제목·설명 입력
5. STEP 5: 리뷰어/담당자 지정
6. STEP 6: Create pull request → 리뷰 후 병합(Merge) 진행

#### PR 리뷰 결과 3가지
- 💬 Comment: 단순 의견, 변경 강제 안 함
- ✅ Approve: 이대로 병합 OK
- 🔁 Request changes: 수정 후 다시 검토 요청

#### Comment vs Request changes
- Comment: 피드백·아이디어·질문. 병합을 막지 않음. "이 부분은 함수로 빼면 어떨까요?"
- Request changes: 반드시 반영해야 하는 피드백. 병합 전에 수정 요구. "보안 취약점이 있어 수정이 필요합니다."

#### PR 마무리
1. Approve: 리뷰어가 승인
2. Merge pull request: Confirm merge로 main에 병합
3. Delete branch: 사용 끝난 브랜치 삭제
- 잘못 삭제 시: Pull requests → Closed → 해당 PR → Restore branch로 복구 가능

---

### datacamp (datacamp-05 — Chapter 4~6)

#### Cloning
- 저장소를 로컬 컴퓨터에 연결된 사본으로 복제. push/pull로 원본과 동기화
- 공개 저장소는 누구나 clone 가능. Private은 소유자가 접근 권한 부여 필요
- `git clone URL` 실행. HTTPS URL: Code 버튼 드롭다운에서 복사
- 빈 저장소는 Quick Setup의 파란 박스에서 링크 복사

#### Forking
- GitHub에서 독립적인 사본 생성. 원본 저장소와 링크 없음
- 실험 가능. 변경사항은 Pull Request로 제출
- Fork 버튼 클릭 → Create a new fork → 이름/설명 입력 → 브랜치 선택 → Create fork
- Clone과 Fork의 차이: Clone은 로컬 연결 사본(push/pull), Fork는 GitHub 독립 사본(PR)

#### GitHub Issues
- 문제 수정, 계획, 중요 작업, 프로젝트 커뮤니케이션을 추적하는 메시지
- Issues 탭에서 저장소의 모든 이슈 한눈에 확인
- 새 이슈 생성: `New issue` → 제목 + Markdown 본문 → Submit
- Assignees: 이슈를 처리할 담당자 지정 (기어 아이콘)
- Tag(@멘션): 이슈를 읽어야 할 사람 알림
- 댓글 달기, `#번호`로 다른 이슈 링크, Quote reply, Close with comment
- 닫힌 이슈는 "Close as not planned" 또는 "Close as completed"로 구분

#### Pull Requests
- 브랜치의 변경사항을 main 같은 베이스 브랜치에 병합 요청
- main은 완성된 작업만 유지. feature 브랜치에서 작업 후 PR
- 생성: Pull requests 탭 → `New pull request` → base/compare 브랜치 선택 → 제목/설명 → Create
- Assignee vs Reviewer: 담당자(처리 책임자) vs 리뷰어(코드 검토 담당)
- Files changed 탭: 추가(초록), 삭제(빨강) 표시. 특정 줄에 댓글 가능
- Comment: 선택적 피드백. Request changes: 수정 필수 요청 (PR이 "Changes requested" 상태)
- PR 승인 → Merge pull request → Confirm merge → Delete branch
- 삭제된 브랜치 복구: PR 페이지 또는 closed PR에서 Restore branch
