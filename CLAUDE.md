> **유형:** cli-library (pip 설치 가능 Python 패키지)
> **언어:** Python 3.x
> **산출물:** `pip install .` 로 설치 가능한 패키지 `media_library` (+ 선택적 CLI 앱)
> **빌드:** `pip install .` · **검증:** `pytest` + `pycodestyle media_library/`

---

# media_library — Claude Code 프로젝트 컨텍스트

## 프로젝트 개요

Python 프로그래밍 기말 프로젝트(주제 B: 도서·영화 컬렉션 관리자). 보유한 도서/영화
정보를 추가·검색·통계 분석하는 **pip 설치 가능 Python 패키지**다. 공통 부모 클래스
`Media`로부터 `Book`, `Movie`가 상속하고, `Library`가 컬렉션을 관리한다.

평가의 핵심은 "동작하는 코드"가 아니라 **코드 품질**(객체지향 설계, 문서화, 테스트,
PEP 8, Git 운영)이다. 채점 루브릭은 첨부 PDF §8, 설계 결정의 근거는
`media_library_design_spec.md`에 있다.

- 런타임: Python 3.x (표준 라이브러리만 사용 — json, 기본 정렬/검색)
- 외부 라이브러리: 런타임 의존성 없음. 개발용으로만 `pytest`, `pycodestyle`
- 버전: v0.1.0 (개발 초기 — 패키지 코드 미구현 상태)

## 핵심 설계 철학

1. **강의 범위 내 기법만 사용** — 표준 Python(클래스, 상속, `super()`, property,
   json)으로 충분히 구현. 메타클래스·데코레이터 남용·외부 라이브러리는 피한다.
   (이유: PDF §7 — "이해 없이 제출한 AI 코드"는 큰 감점. 학생이 설명 가능한 코드만.)
2. **PEP 8 경고 0건 목표** (`pycodestyle` 기준). 5건 이하면 통과지만 0을 지향.
3. **DRY** — 유사 코드 3회 반복 시 함수/메서드로 추출. `super()` 재사용,
   `render_stars`/`_set_consumed` 공유로 중복 제거.
4. **저장은 정확히, 변형은 표시할 때만** — 평점은 입력값을 그대로 저장(규칙 위반 시
   `ValueError`로 거부, 자동 보정 안 함). 별 그림 같은 변형은 출력단에서만.
5. **`main` 브랜치는 항상 완결** — 테스트 통과 + pip 설치 가능 상태 유지. 실험·보너스는
   `feature/extras`로 격리.

## 아키텍처 / 디렉토리 구조

```
book_movie/                       # 프로젝트 루트
├── media_library/               # 패키지
│   ├── __init__.py              # Media/Book/Movie/Library 외부 노출
│   ├── core.py                  # Media (부모 클래스)
│   ├── models.py                # Book, Movie (자식 클래스)
│   ├── library.py               # Library (컬렉션 관리)
│   └── utils.py                 # 순수 도우미 함수 (render_stars 등)
├── tests/
│   ├── __init__.py
│   ├── test_core.py
│   └── test_utils.py
├── README.md                    # PDF §4.4의 6개 항목
├── requirements.txt
├── setup.py                     # name/version/author/install_requires
├── .gitignore
├── results.md                   # pycodestyle + pytest + pip install 출력 캡처
├── self_review.md               # ※ 학생 본인이 마무리 (AI 활용 내역 서술)
├── media_library_design_spec.md # 설계 결정·근거 (단일 출처)
└── Python_프로그래밍_기말프로젝트.pdf # 요구사항·루브릭 원본 (최우선)
```

> 설계 명세(`media_library_design_spec.md`)와 PDF가 충돌하면 **PDF가 우선**한다.

## 코드 작성 규칙 (반드시 준수)

1. **변경 부분만** 보여줄 것 — 전체 파일 재작성 금지
2. 기존 코드는 **주석 처리** → 아래에 새 코드 작성
3. 수정 이유를 **주석으로 설명**
4. **모든 public 클래스·메서드·함수에 docstring** — Python docstring 형식,
   `:param:` / `:return:` / `:ivar:` 사용 (PDF §4.4). 그중 **3곳에 `>>>` doctest**
   예시 추가(`utils.render_stars`, `Media.set_rating`, `Book.summary`).
5. **예외 처리 / return 지점**에 반드시 이유 설명
6. 한 모듈(core/models/library/utils) 단위로 작업
7. **프로젝트 불변식:** 평점 검증은 `_validate_rating` 한 곳에서만. 소비 상태
   토글은 `_set_consumed` 한 곳에서만. magic number(평점 0.0~5.0 등)는 상수화.
8. **파일 자동 수정/삭제 금지 — 반드시 사용자 확인 후 진행**

## 안티패턴 — 절대 하지 말 것

- `git push` 금지 — 푸시는 **사용자가 직접** 한다 (GitHub 제출용)
- 테스트 깨진 상태로 커밋하지 않는다
- 전체 파일 재작성 금지 (변경 부분만)
- 승인 없이 파일 삭제·이동·대량 수정 금지
- secret(키/토큰/비밀번호)을 코드·커밋·로그·주석에 남기지 않는다
- **강의 미포함 기법(메타클래스 등) 도입 금지** — 학생이 설명 못 하면 감점 (PDF §7)
- `to_dict`/`save_json`/`load_json` 등 dict·JSON 메서드에 **doctest 걸지 말 것**
  (출력 순서가 환경마다 달라 깨짐 — pytest 값 비교로만 검증)
- `self_review.md`의 내용을 **대신 써주지 말 것** — 뼈대/체크리스트만 제공

## Secret 취급

- `.env`, 자격증명, API 키, 토큰은 **읽지도 커밋하지도 출력하지도** 않는다
  (이 프로젝트는 secret이 필요 없음 — 외부 API 미사용)
- 예시·문서에 키가 필요하면 `{{YOUR_API_KEY}}` 같은 placeholder로만

## 세션 시작 체크리스트

1. CLAUDE.md의 "작업 우선순위"와 "현재 진행 상태"를 먼저 읽는다
2. `media_library_design_spec.md`에서 해당 작업의 설계·근거를 확인한다
3. **수정·생성할 파일 목록과 변경 지점을 먼저 제시**한다
4. 사용자 승인을 받은 **후에만** 실제 작성에 들어간다
5. 큰 작업 전에는 별도 브랜치(`feature/extras` 등)를 고려한다

## Git 커밋 정책  ◀ 커밋 규약의 단일 출처(Single Source of Truth)

- **메서드/클래스 1개 또는 논리적 단위 1개**를 완성할 때마다 커밋 (PDF §4.6: 7개+)
- hook(`auto-commit.sh`)이 자동 커밋하지만, 의미 있는 단위에서는 직접 명령형
  메시지를 써도 좋다 (예: "Add Media class with rating validation")
- 커밋 메시지 형식: **conventional commits** (명령형)
  - `feat:` 새 기능 · `fix:` 버그 수정 · `refactor:` 리팩토링
  - `docs:` 문서 · `config:` 설정 · `test:` 테스트 · `chore:` 빌드/의존성 · `wip:` 작업 중간
- 단순한 `update`/`fix` 단독 메시지 금지 (루브릭 감점)
- **push는 절대 하지 않는다** — 사용자가 직접 GitHub에 push
- 테스트 깨지는 상태로 커밋하지 않는다

## 테스트 / 검증 정책

- 변경 후 반드시 `pytest` 와 `pycodestyle media_library/` 로 검증한 뒤 커밋
- 검증 실패(테스트 실패 / PEP 8 경고 6건+) 상태로는 다음 작업 진행 금지
- 테스트 위치: `tests/` — 함수명은 `test_`로 시작, 의도가 드러나게
  (예: `test_set_rating_rejects_two_decimals`)
- 최소 8개: 정상 5+ / 엣지 3+ (빈 라이브러리, 잘못된 평점 타입·범위, 소수 둘째
  자리, 없는 ID 삭제, 경계값 0.0/5.0 등 — 설계 §9 체크리스트 참조)

## 빌드 & 실행

```bash
# 설치 (새 가상환경 권장)
pip install .

# 테스트
pytest
pytest --doctest-modules media_library/   # doctest 포함 검증

# 스타일 검사 (경고 0건 목표)
pycodestyle media_library/

# 사용 예
python -c "from media_library import Library, Book; lib = Library(); print(lib.stats())"
```

## 버전 관리 규칙 (Semantic Versioning)

- 버전: SemVer (MAJOR.MINOR.PATCH)
  - **MAJOR**: 구조적 패러다임 변경
  - **MINOR**: 기능 추가
  - **PATCH**: 버그 수정·소폭 개선
- 버전 변경 시 **`setup.py`의 `version=`** 을 함께 갱신 (단일 출처)
- 버전 변경 후 git tag (형식: `vX.Y.Z`)

## 의존성 규칙

- 런타임 의존성 없음(표준 라이브러리만). `install_requires`는 비워둔다.
- 개발 의존성(`pytest`, `pycodestyle`)은 `requirements.txt`에 **고정 버전**으로 명시
  (`==`, `^`/`~` 지양)

## 응답 품질 원칙 (참조)

- 가정은 **명시**하고, 모호하면 먼저 묻는다
- 요청 범위를 지킨다 — 묻지 않은 것은 별도로 짧게만 제안
- 답은 **완료 조건**에 anchor한다 (예: "pytest 8개 통과 + pycodestyle 0건")

## 현재 진행 상태

### 완료 (main)
- 설계 확정 + 스캐폴딩 정비 + git 초기화
- 패키지 코드 전체 (core/models/library/utils) — 클래스 4개, 상속, 비공개 메서드 2개
- tests/ pytest 28개(단위 25 + doctest 3) 전부 통과, PEP8 0건
- README.md(6항목)/setup.py/requirements.txt — `pip install .` 성공
- results.md(검증 캡처), self_review.md(뼈대 — 내용은 학생 작성)
- is_read/is_watched: @property → 일반 메서드로 변경

### 완료 (보너스 브랜치)
- `feature/extras` — `ExtendedLibrary`(중복감지/태그/위시리스트), 전체 33개 통과
- `feature/cli-app` — input/print CLI 앱

### 남은 일 (학생 직접)
- self_review.md 내용 작성, setup.py·README의 `<학번_이름>`·GitHub URL 교체
- GitHub push (Claude는 push 안 함), (선택) extras/CLI 브랜치 머지 여부 결정

## 작업 우선순위 (다음 작업 후보)

1. **core.py — `Media` 부모 클래스** (속성 + set_rating/to_dict/summary +
   `_validate_rating`/`_set_consumed`)
2. **utils.py — `render_stars`** (순수 함수, doctest 대상)
3. **models.py — `Book`/`Movie`** (super() 활용, summary 오버라이드)
4. **library.py — `Library`** (add/remove/search/filter/sort/json/stats)
5. **`__init__.py`** — 4개 클래스 노출
6. **tests/** — pytest 8개+ (정상 5 / 엣지 3)
7. **setup.py / requirements.txt / README.md**
8. **results.md** 캡처, **self_review.md** 뼈대
9. (여력) `feature/extras` → CLI 앱

> 우선순위 원칙: **main 핵심 완성 → 테스트·문서 마무리 → extras → CLI 앱** (설계 §7)

## 알려진 버그 / 이슈

- (해결) `auto-commit.sh`가 jq 의존 → Windows에 jq 없어 hook 실패.
  jq 제거하고 `git add -A` + 스테이징 기반 메시지로 수정.
- 잠재적: bash hook이 git-bash 미설치 환경에선 안 돌 수 있음 (현재 환경엔 git-bash 있음).

## 참고 문서

- `media_library_design_spec.md` — 설계 결정·근거 (단일 출처)
- `Python_프로그래밍_기말프로젝트.pdf` — 요구사항·루브릭·AI 정책 원본 (최우선)
