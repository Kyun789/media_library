# self_review_notes.md — 자기 평가서 작성용 메모 & AI 사용 로그

> **이 파일은 제출물이 아니다.** 제출 deliverable은 `self_review.md`다.
> 이 파일은 그 글을 쓰기 위한 **재료(개발 일지 + AI 사용 내역)** 와 **작성 가이드**다.
> Claude가 기능을 추가/구현하거나, 학생이 의미 있는 질문·결정을 할 때마다 아래
> §2 로그를 **계속 갱신**한다.
>
> ⚠️ **중요(PDF §7 학업 윤리):** AI가 만든 코드를 "이해 없이" 제출하면 큰 감점이다.
> `self_review.md`의 문장은 **반드시 학생 본인의 언어로** 다시 써야 한다. 이 파일을
> 복사·붙여넣기 하지 말고, 여기 적힌 사실·근거를 읽고 **자기가 이해한 대로** 풀어 쓸 것.
> 아래 §2의 "왜(이유)" 칸은 그 이해를 돕기 위한 것이다 — 면접식 질문("이 코드 왜
> 이렇게 했어요?")에 답할 수 있는 수준을 목표로 한다.

---

## 1. self_review.md 작성 가이드 (제출용)

PDF §6.1 + §7이 요구하는 내용은 두 덩어리다.

### 1-A. 자기 평가 3요소 (각 1~2문단)
1. **가장 잘했다고 생각하는 부분** — 예: 상속 설계(`Media`→`Book`/`Movie`)에서
   소비 상태를 부모(`_consumed`)가 공유하고 자식이 도메인 용어(`is_read`/`is_watched`)로
   감싼 점. *왜 잘했다고 보는지*를 근거와 함께.
2. **아쉬운 부분** — 예: 테스트 커버리지, 특정 엣지 케이스, 시간 부족으로 못 한 extras 등.
3. **다음에 개선하고 싶은 점** — 예: CLI 앱까지 붙이기, coverage 측정, 타입 힌트 보강 등.

### 1-B. AI 도구 사용 내역 (PDF §7 — 필수)
"어떤 질문에 어떤 답을 받아 **어떻게 활용**했는지"를 명시한다. 핵심은 *활용*과 *이해*다.
아래 §2 로그를 보고, 대표적인 것 몇 개를 골라 본인 문장으로 정리:
- 어떤 문제/질문이 있었나
- AI가 무엇을 제안했나
- 그중 무엇을 받아들이고 무엇을 바꿨나, **그리고 왜 그렇게 판단했나**
- 그 코드를 지금 설명할 수 있는가 (없으면 → 그 부분을 다시 공부)

### 작성 체크리스트
- [ ] 잘한 점 / 아쉬운 점 / 개선점이 각각 1~2문단 있다
- [ ] AI 사용 내역에 "질문→답→활용→이해" 흐름이 드러난다
- [ ] 강의에서 안 배운 기법을 쓴 곳이 있다면, 그것을 **내가 설명할 수 있다**
- [ ] 문장이 전부 내 언어다 (이 파일/AI 출력 복붙이 아니다)

---

## 2. 개발 & AI 사용 로그 (지속 갱신)

> 형식: **단위(기능/질문) / 내가 한 질문·요청 / AI가 한 일 / 핵심 결정과 이유(설명용) / 이해 체크**
> Claude가 항목을 추가하고, 학생은 "이해 체크" 칸을 스스로 채워 검증한다.

### [2026-06-22] 0. 프로젝트 스캐폴딩 정비
- **내가 한 요청:** "현재 파일 스캔해서 상태 보고, 설계 명세(spec.md)와 기말 PDF를
  지시사항으로 삼아, 구현 전에 다른 파일들을 거기에 맞게 수정하자."
- **AI가 한 일:** 범용 템플릿이던 `CLAUDE.md`·`settings.json`·`.claudeignore`를
  media_library(주제 B, Python pip 패키지)에 맞게 채움. `.gitignore` 신규 작성.
  git 저장소 초기화 + 의미 단위 커밋.
- **핵심 결정과 이유(설명용):**
  - 패키지/컬렉션 책임 분리 → 파일을 `core`(부모)·`models`(자식)·`library`(컬렉션)·
    `utils`(도우미)로 나눔. 한 파일에 섞으면 가독성·SRP 점수에 불리(루브릭 7).
  - 의존성은 표준 라이브러리만 → "강의 범위 기법만" 원칙(PDF §7)에 맞춤.
- **이해 체크(학생 작성):** ＿＿＿ (예: "왜 library.py를 따로 뒀는지 설명할 수 있다")

### [2026-06-22] 1. 자동 커밋 hook의 jq 의존성 제거
- **내가 한 질문:** "jq가 뭐고 원래 왜 있었는지, 지금 수정 방향이 뭐고 왜 그런지
  자세히 설명해줘. Windows에서 안 돌면 네가 다시 실행하는 거야 파일을 고치는 거야?"
- **AI가 한 일:** jq(=JSON 커맨드라인 파서)가 hook에서 stdin JSON의 `file_path`를
  뽑는 데 쓰였으나, 이 Windows/git-bash 환경엔 jq가 없어 hook이 깨졌음을 진단.
  jq 의존성을 제거하고 `git add -A` + `git diff --cached`(스테이징 상태) 기반으로
  재작성. 수정 후 hook이 실제로 자기 자신을 커밋해 동작을 검증.
- **핵심 결정과 이유(설명용):** JSON을 정규식으로 파싱하면 Windows 경로의 `\`
  이스케이프 때문에 깨지기 쉬움 → git에게 "무엇이 스테이징됐는지" 직접 물어보는 쪽이
  더 단단하고 추가 설치도 불필요.
- **이해 체크(학생 작성):** ＿＿＿ (예: "hook이 언제 실행되고 무엇을 커밋하는지 안다")

### [2026-06-22] 2. utils.render_stars — 별점 렌더링 함수
- **내가 한 요청:** "이대로 진행하자" (설계 우선순위대로 구현 착수).
- **AI가 한 일:** `media_library/utils.py`에 `render_stars(rating)` 구현. 평점을
  0.5 단위로 내림해 별 문자열 반환. doctest + PEP8 0건 검증.
  (※ 별 표기 방식은 아래 "발견사항"에서 한 번 바뀜 — 최종은 ★/☆ 만 사용.)
- **핵심 결정과 이유(설명용):**
  - `int(rating * 2)`로 0.5 단위 개수를 구함 — rating이 0 이상이라 `int()`가 내림과
    같음. (math.floor 안 써도 됨 → 설명 간단.)
  - 별 개수·글자를 상수(`MAX_STARS`, `FULL_STAR`...)로 빼서 magic number 제거(루브릭 7).
  - 순수 함수라 doctest를 걸기 좋음(입력→출력 고정).
- **이해 체크(학생 작성):** ＿＿＿ (예: "3.7이 왜 ★★★⯪☆인지 계산 과정을 말할 수 있다")

### [2026-06-22] 3. core.Media — 부모 클래스
- **AI가 한 일:** `media_library/core.py`에 `Media` 구현(title/year/genre/rating/
  _consumed/id + set_rating/to_dict/summary + 비공개 `_validate_rating`/`_set_consumed`).
  `__init__.py`에서 `Media` 노출. doctest·PEP8·스모크 테스트 통과.
- **핵심 결정과 이유(설명용):**
  - 평점 검증을 `_validate_rating` 한 곳에 모음(DRY). 타입 오류는 `TypeError`,
    범위/소수자리 오류는 `ValueError`로 구분 — 호출부가 상황별로 잡기 쉬움.
  - bool을 거부함: 파이썬에서 `True`는 `int`의 하위 타입(=1)이라 평점으로 새는 것을
    막으려고 `isinstance(value, bool)`로 먼저 걸러냄. (← 면접 단골 포인트)
  - 소수 둘째 자리 거부: `round(value, 1) != value`로 검사. 반올림 같은 자동 보정을
    안 하고 거부 — "저장은 정확히, 변형은 표시할 때만" 원칙(설계 §4.1).
  - 소비 상태(`_consumed`)를 부모가 보관하고 토글(`_set_consumed`)도 공유 → 자식
    Book/Movie가 중복 없이 `is_read`/`is_watched`로 감싼다(설계 §3.3 근거).
- **이해 체크(학생 작성):** ＿＿＿ (예: "set_rating(3.75)가 왜 거부되는지 설명 가능")

### [2026-06-22] 발견사항: 반 별(⯪) 문자와 Windows cp949 콘솔
- **상황:** `print(item.summary())`를 Windows 한글 콘솔(cp949)에서 실행하면 반 별
  문자 ⯪(U+2BEA)에서 `UnicodeEncodeError`가 난다(★·☆는 괜찮음). 패키지 코드 자체는
  정상이고, pytest/doctest는 내부 UTF-8이라 통과한다. 순전히 콘솔 출력 인코딩 문제.
- **내가 정한 해결책(학생 아이디어):** 특수 문자(⯪/½)를 아예 안 쓴다. ★ = 1점,
  **가장자리만 칠해진 ☆ = 0.5점(반 개)** 로 쓰고, **빈 자리는 표시하지 않는다.**
  → ★·☆ 둘 다 cp949에 있어 한글 콘솔에서 안전. 예: 3.7→★★★☆, 3.0→★★★, 미평가→(없음).
- **이유(설명용):** 설계 명세 §4.2의 ⯪는 표현력은 있으나 환경 의존(인코딩·폰트)이 큼.
  "어디서나 깨지지 않는 표시"를 우선해 직접 표기법을 단순화함. PDF상 명세보다 실제
  요구(견고함)가 우선이고, 이건 학생이 직접 내린 설계 결정이라 설명 가능.
- **이해 체크(학생 작성):** ＿＿＿ (self_review "잘한 점" 소재로 좋음 — "왜 ⯪ 대신
  ☆를 반 별로 골랐는지" 설명할 수 있으면 가점)

### [2026-06-22] 4. models.Book / Movie — 자식 클래스
- **AI가 한 일:** `models.py`에 `Book`(author/pages)·`Movie`(director/runtime) 구현.
  둘 다 `Media` 상속, `super().__init__`/`super().to_dict()` 재사용. `summary()`
  오버라이드, `mark_read`/`is_read`·`mark_watched`/`is_watched` 추가. `__init__.py`에서
  세 클래스 노출. **이로써 doctest 3곳(render_stars·set_rating·Book.summary) 완성.**
- **핵심 결정과 이유(설명용):**
  - 소비 상태는 부모 `_consumed`/`_set_consumed`를 공유하고, 바깥엔 도메인 용어
    `is_read`(책)·`is_watched`(영화)로 다르게 노출 → 상속이 "형식적"이지 않고 의미
    있게 동작(루브릭 2 우수 조건). 토글 코드 중복 없음(DRY).
  - `to_dict`는 `super().to_dict()` 결과에 고유 필드 + `"type"`만 얹음 → 중복 제거.
    `"type"`은 나중에 JSON 복원 시 Book/Movie를 구분하는 키가 됨(설계 §5.2).
  - `is_read`/`is_watched`는 `@property` — 메서드 호출 `()` 없이 속성처럼 읽되 값은
    내부 `_consumed`에서 옴(읽기 전용). 강의에서 다루는 표준 기법.
- **이해 체크(학생 작성):** ＿＿＿ (예: "왜 Book엔 is_read, Movie엔 is_watched로
  이름을 갈랐는지 / @property가 무엇인지 설명 가능")

### [2026-06-22] 5. library.Library — 컬렉션 관리
- **AI가 한 일:** `library.py`에 `Library` 구현(add/remove/list_all/search_by_title/
  search_by_creator/filter_by_genre/sort_by/save_json/load_json/stats). 복원 도우미
  `utils.media_from_dict` 추가. `__init__.py`에 Library 노출. JSON 왕복·정렬·통계
  스모크 테스트 + PEP8 0건 통과.
- **핵심 결정과 이유(설명용):**
  - ID는 add 시 자동 부여, 삭제해도 카운터를 안 줄여 재사용을 막음(설계 §5.1/§6).
    load_json 후엔 (최대 id + 1)로 카운터 복원.
  - `remove(없는 id)`는 예외 대신 `False` 반환 → `if lib.remove(id):` 로 쓰기 쉽고
    테스트 간단(설계 §5.1, dict.pop(k, default) 관례와 동일).
  - sort_by("rating")은 평가된 항목을 높은 순 앞, 미평가(0)는 뒤로(설계 §4.3).
    정렬은 항상 리스트 반환(다른 정렬과 타입 일관).
  - JSON 복원은 `"type"` 키로 Book/Movie를 구분(설계 §5.2). 순환 import는 함수 내부
    import로 회피.
  - `search_by_creator`는 `isinstance(item, Book/Movie)`로 저자/감독을 고름 →
    `stats()`와 같은 타입검사 방식으로 통일(처음엔 getattr를 썼다가 일관성·설명
    용이성을 위해 바꿈).
- **이해 체크(학생 작성):** ＿＿＿ (예: "왜 삭제한 id를 재사용하지 않는지 / sort_by가
  왜 튜플이 아니라 리스트를 반환하는지 설명 가능")

### [2026-06-22] 6. tests/ — pytest 스위트
- **AI가 한 일:** `tests/test_utils.py`·`test_core.py` 작성(단위 25개 + doctest 3 =
  28개 통과). 정상/엣지(빈 컬렉션, 잘못된 타입·범위, 소수 둘째 자리, 없는 ID, 경계값)
  커버. `tmp_path` 픽스처로 JSON 왕복 검증.
- **핵심 결정과 이유(설명용):** `assert` 기반 pytest(06 Ch4). 클래스 객체를 통째로
  `==` 비교하지 않고 속성/리스트로 비교(06 Ch4 권고). `make_library`는 `test_`로 시작
  안 해 pytest가 수집하지 않는 헬퍼.
- **이해 체크(학생 작성):** ＿＿＿ (예: "왜 객체끼리 == 비교를 피하고 속성을 비교했는지")

### [2026-06-22] 7. 패키징·문서 산출물
- **AI가 한 일:** `setup.py`(name/version/author/`install_requires=[]`),
  `requirements.txt`(pytest·pycodestyle 고정), `README.md`(PDF 6개 항목),
  `results.md`(검증 출력 캡처), `self_review.md` **뼈대**(내용은 학생이 채움).
  `pip install .` 성공 확인.
- **핵심 결정과 이유(설명용):** 런타임 의존성이 없어 `install_requires`는 빈 리스트
  (표준 라이브러리만). `find_packages(exclude=["tests"])`로 테스트는 배포 제외.
  author와 GitHub URL은 placeholder — **제출 전 본인 정보로 교체**.
- **이해 체크(학생 작성):** ＿＿＿ (예: "setup.py가 어떻게 pip install을 가능하게 하는지")

### [2026-06-22] 8. is_read/is_watched: @property → 일반 메서드
- **내가 한 요청:** "claude.ai와 상의해보니 self_review 쓰기엔 @property보다 일반
  메서드가 낫다고 추천. `is_read`/`is_watched`를 일반 메서드 + `is_read()` 호출 형태로
  바꿔줘."
- **AI가 한 일:** `models.py`에서 `@property` 제거, `is_read()`/`is_watched()` 일반
  메서드로 변경. 호출부(테스트의 `.is_read` → `.is_read()`)와 README·이 노트 갱신.
  28개 테스트·PEP8 0건 재확인.
- **핵심 결정과 이유(설명용):** `@property`는 강의(01 Part4 dataclass)에서 약하게만
  언급돼 설명 부담이 있었음. 일반 메서드 정의/호출은 강의에서 **명시적으로** 배운
  핵심이라 §7("설명 가능한 기법")에 더 유리. 설계 §3.2/§3.3은 property였으나
  PDF>설계 + 학생 판단으로 변경.
- **이해 체크(학생 작성):** ＿＿＿ (예: "property와 일반 메서드의 호출 차이를 설명 가능")

### [2026-06-22] 9. (보너스) feature/extras — ExtendedLibrary
- **내가 한 요청:** "우선순위 따라서 쭉 진행하자"(핵심→문서→extras→CLI).
- **AI가 한 일:** `feature/extras` 브랜치에서 `extras.py`의 `ExtendedLibrary(Library)`
  구현 — 중복 감지(`has_duplicate`/`find_duplicates`), 태그(`add_tag`/`items_with_tag`),
  위시리스트(`add_to_wishlist`/`acquire`). `remove` 오버라이드로 태그도 같이 정리.
  `test_extras.py` 5개 추가. 전체 33개 통과, **main 테스트 안 깨짐**, PEP8 0건.
- **핵심 결정과 이유(설명용):** main의 `Library`를 건드리지 않고 **상속으로만 확장**
  (`super()` 재사용) → 격리. 중복 판단키는 (타입,제목,연도)(설계 §5.2). 태그는 `Media`를
  수정하지 않으려고 라이브러리 층에서 `id→set` 매핑으로 보관.
- **이해 체크(학생 작성):** ＿＿＿ (예: "왜 Library를 고치지 않고 상속했는지 설명 가능")

### [2026-06-22] 10. (보너스) feature/cli-app — CLI 응용 앱
- **AI가 한 일:** `feature/cli-app` 브랜치에서 `cli.py`(input/print 메뉴: 추가/목록/
  삭제/검색/저장/불러오기/종료). 패키지를 직접 사용. `try-except`로 숫자·평점·파일
  오류를 처리. 파이프 입력 스모크 테스트로 전 흐름 확인. PEP8 0건.
- **핵심 결정과 이유(설명용):** 강의 범위(`input`/`print`/`while`/`if`/`try-except`)만
  사용 → §7 안전(설명 가능). 별 표기를 ★/☆로 바꿔둔 덕에 cp949 콘솔에서도 평점 출력이
  깨지지 않음.
- **이해 체크(학생 작성):** ＿＿＿ (예: "ask_int의 try-except가 왜 필요한지 설명 가능")

---

## 3. 강의 범위 대조표 (배운 것 / 더 알아둘 것)

> `1-1_py/` 강의 정리 7개를 우리 코드와 대조한 표다. **self_review에서 "이건 ○○강에서
> 배운 △△기법"처럼 챕터를 짚으면** PDF §7(설명 가능한 기법만) 대응이 매우 강해진다.

### 3-A. 우리 코드 ↔ 배운 내용 (거의 전부 강의 범위 안)

| 우리가 쓴 것 | 강의 출처 | 어디에 |
|---|---|---|
| 패키지 구조(`__init__.py`/`setup.py`/`requirements.txt`/`pip install .`/상대 import) | 06 Ch2 | 패키지 전체 |
| 클래스·`__init__`·`self`·비공개 `_메서드` | 06 Ch3 (강의의 `_tokenize` 예시) | `Media`, `_validate_rating`, `_set_consumed` |
| 상속·`super().__init__()`·`super().to_dict()` | 06 Ch3 | `Book`/`Movie` |
| DRY 원칙 | 06 Ch3 · 02 Ch2 | `_set_consumed`/`super` 재사용 |
| 예외 `raise ValueError`/`TypeError` | 02 Ch3 | `_validate_rating` |
| `sorted(key=...)` + 람다 | 01 Part1(`key=str.lower`) · 02 Ch3(lambda) | `sort_by` |
| 리스트 컴프리헨션(+ `if` 필터) | 03 Ch2 | `search_*`, `filter_by_genre` |
| 내장함수 `sum`/`len`/`round` | 02 Ch1 | `stats` 평균 계산 |
| dict `[]`/`.get`/`.items`, `in` | 00·01 | `to_dict`, `media_from_dict` |
| docstring `:param:`/`:return:` + `>>>` doctest | 06 Ch4 · 02 Ch2 | 모든 public 멤버 |
| `assert` 기반 pytest, `test_` 함수 | 06 Ch4 | tests/ (작성 예정) |
| PEP 8 / `pycodestyle` | 06 Ch1 | 전체(경고 0건) |

> 특히 강의의 **`_tokenize`(비공개 도우미) 예시**가 우리의 `_validate_rating`/
> `_set_consumed`와 정확히 같은 역할이다 — 채점 루브릭 2번(비공개 메서드의 의미 있는
> 활용)에 그대로 대응된다고 설명하면 좋다.

### 3-B. 강의 노트엔 약하거나 없는 것 → "이해했다"를 보여줄 소재

이 항목들은 *틀린 게 아니라* 강의 정리에 안 보이거나 약하게만 나온다. self_review의
"AI 사용 내역"이나 "개선점"에서 **내가 이해하고 썼음**을 보여주기 좋은 소재다.

1. **`json` 모듈** (`save_json`/`load_json`) — 강의 노트에 `json`은 안 나온다(표준
   라이브러리). 설명 포인트: `json.dump/load`, `ensure_ascii=False`(한글 그대로 저장),
   `indent=2`(사람이 읽기 좋게)가 각각 무엇인지. 주제 B의 "저장/불러오기" 요구를 위해
   택한 표준 도구임을 말하면 됨.
2. **(해결됨) `is_read()`/`is_watched()`를 일반 메서드로** — 처음엔 `@property`로
   만들었으나(01 Part4 dataclass에서만 약하게 언급된 기법), 일반 메서드 + `is_read()`
   호출 형태로 바꿨다(로그 §2-8). 메서드 정의·호출은 강의에서 명시적으로 배운 핵심이라
   설명이 쉽다. → "강의 범위에 더 잘 맞게 단순화한 결정"으로 self_review에 쓰기 좋음.
3. **`isinstance()`** — 강의는 타입검사를 `type(x) in (list, set)` 형태로 보여줌
   (02 Ch3). 우리는 `isinstance`를 씀. 설명 포인트: `isinstance`는 상속까지 인정하는
   표준 관용구라 `type()` 직접 비교보다 안전 — Book/Movie가 Media의 자식이라 잘 맞음.

> 그 외: 강의는 문자열 포맷으로 **f-string**을 강조했는데(01 Part1), 우리 `summary()`는
> 긴 줄 가독성 때문에 `"...".format()`을 썼다. 둘 다 표준이며, "왜 .format을 골랐나"
> (여러 줄로 끊어 쓰기 쉬워서)를 한 줄로 답할 수 있으면 충분하다.

### 3-C. self_review 작성 팁 (이 대조표 활용법)
- "잘한 점"에 **3-A의 대응**을 1~2개 구체적으로: "상속 설계는 06 Ch3에서 배운 super()
  활용을 그대로 적용했고, 비공개 메서드는 강의의 _tokenize 예시처럼 ...".
- "AI 사용 내역"에 **3-B의 항목**을 골라: "json 저장/불러오기는 강의에서 안 다뤄
  Claude에게 물어보고, ensure_ascii/indent의 의미를 이해한 뒤 적용했다" 식으로.
- 강의에서 배운 것과 그 너머를 **스스로 구분**해 적는 것 자체가 §7이 원하는 "이해"의
  증거가 된다.

<!-- 다음 항목: tests/(pytest 8+), setup.py/requirements.txt/README.md ... -->
