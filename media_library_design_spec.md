# media_library — 설계 명세 및 Claude Code 핸드오프 문서

> **이 문서의 목적**
> Python 프로그래밍 기말 프로젝트(주제 B: 도서·영화 컬렉션 관리자)의 설계를
> 확정한 문서다. 사람(학생)과의 협업 설계 세션에서 내려진 모든 결정과 그 **근거**를
> 빠짐없이 담았다. Claude Code는 이 문서 + 첨부된 기말 프로젝트 PDF 원본을 함께
> 참고하여 실제 구현·테스트·문서화를 수행한다.
>
> **첨부물**: 기말 프로젝트 PDF 원본 (평가 루브릭·요구사항·AI 정책의 1차 출처).
> 이 문서가 PDF와 충돌하면 **PDF가 우선**한다. 이 문서는 PDF를 베끼지 않고,
> "PDF의 요구를 이 설계의 어디서 어떻게 충족하는지"를 연결한다.

---

## 0. Claude Code 작업 지시 (먼저 읽을 것)

### 0.1 작업 범위
이 방(설계 세션)에서는 **설계만** 확정했다. Claude Code가 맡을 실제 작업:

1. 본 명세에 따른 **전체 코드 구현** (스켈레톤 아님, 완성된 형태)
2. **pytest 테스트 스위트** 작성 (최소 8개, 정상 5+ / 엣지 3+)
3. **doctest** 삽입 (§5.3 전략). 단, doctest와 별개로 **모든 public 클래스·메서드·
   함수에 docstring**을 단다(PDF 4.4 — :param:/:return:/:ivar: 형식). 즉 전 public
   멤버에 docstring을 달고, **그중 3곳에 추가로 `>>>` doctest 예시**를 넣는 것.
   `__init__`, `mark_read`, `is_read` 등 doctest가 없는 멤버도 일반 docstring은 필수.
4. **README.md** 작성 (PDF 4.4의 6개 항목)
5. **setup.py / requirements.txt / .gitignore** 작성
6. **results.md** 생성 (pycodestyle 출력 + pytest 출력 + pip install 출력 캡처)
7. **self_review.md** 초안 — 단, §0.3 참조 (학생 본인이 마무리해야 함)
8. **Git 운영** — 의미 있는 커밋 7개 이상, 명령형 메시지, 브랜치 전략(§7)

### 0.2 구현 시 최우선 원칙
- **PEP 8 경고 0건 목표** (pycodestyle 기준). 5건 이하는 통과지만 0을 목표로.
- **강의 범위 내 기법만 사용.** 표준 Python(클래스, 상속, super(), property,
  json, 기본 정렬/검색)으로 충분히 구현 가능하도록 설계됨. 화려한 기법
  (메타클래스, 데코레이터 남용, 외부 라이브러리)은 피한다. 이유는 §0.3.
- **DRY** — 유사 코드 3회 반복 시 함수/메서드로 추출.

### 0.3 AI 사용 정책 관련 (중요 — PDF 7장)
PDF 7장은 "AI가 생성한 코드를 **이해 없이** 제출한 것이 드러나면 큰 감점"이라고
명시한다(예: 강의에서 안 다룬 기법을 학생이 설명 못 하는 경우). 따라서:
- **학생이 설명할 수 있는 수준의 코드**로 구현할 것. 영리하지만 난해한 한 줄짜리
  대신, 읽고 이해되는 명시적 코드를 선호.
- `self_review.md`는 **학생 본인이** "어떤 질문에 어떤 답을 받아 어떻게 활용했는지"를
  써야 하는 문서다. Claude Code는 뼈대/체크리스트 정도만 제공하고, 내용 자체는
  학생이 채우도록 남겨둔다.

---

## 1. 프로젝트 개요

보유한 도서/영화 정보를 추가·검색·통계 분석하는 pip 설치 가능 Python 패키지.
공통 부모 클래스 `Media`로부터 `Book`, `Movie`가 상속한다. 패키지 이름
`media_library`는 임의로 정한 것이다(변경 가능하나 본 문서는 이 이름을 기준으로 함).

---

## 2. 파일 구조 (확정)

```
media_library_project/
├── media_library/
│   ├── __init__.py        # 주요 클래스 외부 노출
│   ├── core.py            # Media (부모 클래스)
│   ├── models.py          # Book, Movie (자식 클래스)
│   ├── library.py         # Library (컬렉션 관리 클래스)
│   └── utils.py           # 순수 도우미 함수
├── tests/
│   ├── __init__.py
│   ├── test_core.py
│   └── test_utils.py
├── README.md
├── requirements.txt
├── setup.py
└── .gitignore
```

**근거 — 왜 `library.py`를 분리했나:**
컬렉션 관리(`Library`)는 "낱개 항목 한 개"를 표현하는 `Media`와 책임이 다르다.
Media는 데이터 클래스, Library는 컨테이너다. 한 파일에 섞으면 파일이 길어지고
채점자가 core의 역할을 한눈에 파악하기 어렵다. 파일명으로 역할이 드러나게 나누면
(core=부모, models=자식, library=컬렉션) 루브릭 7번(SRP/가독성)과 4번(readability)에
유리하다. 비용은 import 한 줄 추가 정도로 거의 없다.

---

## 3. 클래스 설계 (확정)

전체: 클래스 4개(`Media`, `Book`, `Movie`, `Library`), 상속 1회(`Media` ←
`Book`/`Movie`), 비공개 메서드 2개 이상(`_validate_rating`, `_set_consumed`),
DRY는 `super()`로 `__init__`·`to_dict` 재사용으로 달성.

### 3.1 `Media` (부모, core.py)

**속성 (instance attributes)**
- `title` (str)
- `year` (int)
- `genre` (str)
- `rating` (float) — 0.0~5.0, 미평가는 0 (§4 참조)
- `_consumed` (bool) — 소비(읽음/시청) 여부의 **내부** 저장. 기본 False.
- `id` (int) — Library가 추가 시 자동 부여 (§6 참조). 단독 생성 시엔 미할당 상태일
  수 있으므로 Library를 통한 추가를 정상 경로로 본다.

**공개 메서드**
- `__init__(self, title, year, genre, rating=0)` — 공통 속성 초기화.
- `set_rating(self, value)` — 평점 설정. `_validate_rating`으로 검증 후 저장.
- `to_dict(self)` — JSON 직렬화용 dict 반환. 자식이 super()로 확장.
- `summary(self)` — 사람이 읽는 한 줄 표현. **기본형을 제공하고 자식이 오버라이드.**
  (이 오버라이드가 "형식적 상속" 함정을 피하는 핵심 지점)

**비공개 메서드**
- `_validate_rating(self, value)` — 0.0~5.0 범위·타입·소수 첫째자리 검증.
  범위 밖이면 `ValueError`.
- `_set_consumed(self, flag)` — `_consumed`를 토글하는 공유 헬퍼. 자식의
  `mark_read()`/`mark_watched()`가 이걸 호출한다(DRY).

### 3.2 `Book` (자식, models.py)

- 고유 속성: `author` (str), `pages` (int)
- `__init__`은 `super().__init__()`으로 공통 속성을 받고 author/pages만 추가.
- `mark_read(self)` — 내부적으로 `self._set_consumed(True)` 호출.
- `is_read` (property) — `self._consumed`를 읽어 반환.
- `summary(self)` 오버라이드 — "제목 / 저자 / 페이지 / 별점" 형식.
- `to_dict(self)` — `super().to_dict()`를 부르고 author/pages/`"type": "book"`을 얹음.

### 3.3 `Movie` (자식, models.py)

- 고유 속성: `director` (str), `runtime` (int, 분)
- `__init__`은 `super().__init__()` 활용.
- `mark_watched(self)` — 내부적으로 `self._set_consumed(True)` 호출.
- `is_watched` (property) — `self._consumed`를 읽어 반환.
- `summary(self)` 오버라이드 — "제목 / 감독 / 상영시간 / 별점" 형식.
- `to_dict(self)` — `super().to_dict()` + director/runtime/`"type": "movie"`.

**근거 — 왜 소비 상태를 "방식 A"로 했나 (부모 `_consumed` + 자식이 도메인 이름으로 감쌈):**
- Book의 "읽음(is_read)"과 Movie의 "시청(is_watched)"은 도메인 용어가 다르다.
  바깥에 보이는 이름을 도메인에 맞게 갈라두면 상속이 의미 있어진다(루브릭 2번 우수).
- 동시에 내부 저장(`_consumed`)과 토글 로직(`_set_consumed`)은 부모가 공유하므로
  두 자식에 유사 코드가 중복되지 않는다(DRY, 루브릭 7번).
- `_set_consumed`와 `_validate_rating`이 합쳐져 "의미 있는 비공개 메서드"가 두 개가
  된다(루브릭 2번 우수 조건: "비공개 메서드가 의미 있게 활용됨").
- 대안(방식 B: 부모에 소비 상태 없이 자식이 각자 독립 보유)은 더 단순하지만 토글
  코드가 두 클래스에 중복되어 DRY 약점이 생긴다. 그래서 A를 택함.

### 3.4 `Library` (컬렉션 관리, library.py)

**속성**
- `items` (list[Media]) — 보유 항목들.
- 다음 ID 발급용 카운터 (§6 참조).

**공개 메서드**
- `add(self, media)` — 항목 추가. 추가 시 정수 `id` 자동 부여.
- `remove(self, item_id)` — `id`로 식별해 삭제 (§6 참조).
- `list_all(self)` — **Media 객체들의 리스트를 반환** (사람이 읽는 문자열 아님).
- `search_by_title(self, keyword)` — 제목 부분 일치 검색, 매칭 객체 리스트 반환.
- `search_by_creator(self, keyword)` — 저자(Book)·감독(Movie) 검색.
- `filter_by_genre(self, genre)` — 장르 일치 객체 리스트 반환.
- `sort_by(self, key)` — `"rating"`/`"title"`/`"year"` 기준 정렬된 **리스트 반환**.
  평점 정렬 시 미평가(0) 항목은 뒤로 (§4.3).
- `save_json(self, path)` / `load_json(self, path)` — JSON 영속화.
- `stats(self)` — 컬렉션 통계를 **dict로 반환**. 예: 전체 개수, 타입별 개수
  (책/영화), 평균 평점(미평가 0은 평균 계산에서 제외할지 포함할지 구현 시 고정 —
  권장: 평가된 항목만으로 평균), 읽음/시청 완료 개수. 주제 B 정의의 "통계 분석"에
  해당. 빈 컬렉션에서도 안전하게 동작해야 함(0으로 나누기 방지).

**근거 — 왜 `list_all()`이 문자열이 아니라 객체 리스트를 반환하나:**
- 라이브러리는 "데이터를 제공"하고, "사람이 읽는 출력"은 사용하는 쪽의 몫이다.
  사용 패턴: `for item in lib.list_all(): print(item.summary())`.
- 객체 리스트를 반환하면 pytest에서 길이·내용을 바로 검증할 수 있다(루브릭 5번).
- 표현(`summary`)과 데이터 제공(`list_all`)이 분리되어 각 메서드가 한 가지 일만
  한다(루브릭 7번 SRP).

---

## 4. 평점 규칙 (확정)

### 4.1 저장 형식
- **0.0 ~ 5.0 실수**, **소수 첫째 자리까지만** 허용.
- **소수 둘째 자리 이상 입력(예: 3.75)은 거부** — `_validate_rating`에서 `ValueError`.
  (반올림 같은 자동 보정을 하지 않는다. 근거는 아래.)
- 범위 밖(음수, 5.0 초과)도 `ValueError`. 경계값 0.0, 5.0은 유효.
- **미평가 = 0** (None 아님). 0은 "평가 안 함"을 의미.

**근거 — 왜 반올림이 아니라 거부인가:**
별 그림(§4.2)에서 이미 "0.5 단위 내림"이라는 표시용 변형이 한 번 있다. 저장값까지
자동 변형하면 사용자가 추적할 변형이 두 군데가 되어 혼란스럽다. **저장은 입력값을
정확히(규칙 위반이면 거부), 변형은 표시할 때만** 적용해 역할을 분리한다. 거부 방식은
테스트도 명확하다(`set_rating(3.75)` → `pytest.raises(ValueError)`).

이 예외는 향후 응용 앱(§7 CLI 등)에서 그대로 활용된다. 앱이 `try/except ValueError`로
잡아 "입력란 아래 경고 + 등록 차단"을 구현할 수 있다. 즉 "알림·차단"이라는 UX는
앱의 몫이고, 패키지는 그 재료가 되는 **명확한 예외 + 사람이 읽을 메시지**를 제공한다.
`set_rating`이 예외를 던지면 그 자리에서 실행이 멈춰 `self.rating`이 바뀌지 않으므로,
"등록되지 않도록 막기"는 예외만으로 자동 충족된다.

### 4.2 별 그림 표시 — 0.5 단위 내림
숫자 평점을 별로 그릴 때 **0.5 단위로 내림(floor)** 한다:
- 3.0 ~ 3.4 → ★★★☆☆ (3.0처럼)
- 3.5 ~ 3.9 → ★★★⯪☆ (3.5처럼, 반 별)
- 즉 3.1~3.4도 3.0으로, 3.6~3.9도 3.5로 표시.

이 변환은 `utils.py`의 **공유 함수 `render_stars(rating)`** 가 담당한다.

**근거 — 왜 `render_stars`를 utils 공유 함수로 뺐나:**
- Book·Movie의 `summary()`가 모두 별을 그리므로 공유 함수로 빼면 DRY(루브릭 7번).
- 순수 함수(입력→출력 고정)라 doctest와 단위 테스트를 둘 다 깔기 좋다.
  예: `>>> render_stars(3.7)` → 결정적 출력.

### 4.3 정렬 시 미평가(0) 처리
- `sort_by("rating")`은 **항상 리스트를 반환**하되, 평점 있는 항목을 정렬해 앞에,
  미평가(0) 항목을 **뒤로** 모은다.
- "평가됨 / 미평가" **섹션 분리 표시**는 정렬 메서드가 아니라 **출력단**에서 한다
  (예: 표시 함수가 rating>0과 rating==0을 나눠 헤더를 붙임).

**근거:** 정렬 메서드가 항상 리스트를 반환하면 다른 정렬(title/year)과 반환 타입이
일관된다. 튜플로 두 묶음을 반환하면 직관적이나 타입 일관성이 깨져 테스트·사용이
번거로워진다. 그래서 "정렬=리스트 반환, 섹션 분리=출력단"으로 책임을 나눴다.

---

## 5. 식별·doctest 등 구현 정책

### 5.1 항목 식별 — 자동 정수 ID
- Library가 `add()` 시 **정수 ID를 자동 부여**한다 (1, 2, 3 … 순번).
- **한 번 부여한 ID는 불변**이며, 항목을 삭제해도 **재정렬하지 않는다**
  (2번 삭제 시 1, 3이 남음). 다음 발급은 카운터를 계속 증가시켜 재사용을 피한다.
- `remove(item_id)`는 ID로 정확히 한 항목을 지운다. **삭제 성공 시 `True`, 해당 ID가
  없으면 `False`를 반환**한다(예외를 던지지 않는다).

**근거 — 왜 False 반환인가:**
`if lib.remove(id): ...`처럼 조건문으로 자연스럽게 쓸 수 있고, 테스트가 간단하다
(`assert lib.remove(99) is False`). 파이썬 표준도 `dict.pop(k, default)`처럼 "없으면
기본값" 방식을 쓴다. (예외 케이스를 별도로 보여주고 싶다면 테스트에서 추가 가능하나,
기본 규약은 False 반환으로 고정.)

**삭제 전체 흐름 (패키지 이용자 관점):**
```python
from media_library import Library, Book, Movie

lib = Library()
lib.add(Book("Dune", 1965, "SF", author="Herbert", pages=412))    # id=1 자동 부여
lib.add(Movie("Dune", 2021, "SF", director="Villeneuve", runtime=155))  # id=2

# 1) 목록을 보고 어떤 id를 지울지 확인 (제목이 같아도 id로 구분됨)
for item in lib.list_all():
    print(item.id, item.summary())

# 2) id로 삭제
lib.remove(1)        # True  → id=1 제거, 남은 항목: id=2
lib.remove(99)       # False → 없는 id

# 3) 상태 확인
print(len(lib.items))   # 1
```
`remove()` 내부는 `items`를 훑어 `item.id == item_id`인 항목을 찾으면 제거 후 `True`,
끝까지 없으면 `False`. "사용자에게 보여주고 입력받기"는 패키지에 없다 — 이용자가 코드로
id를 직접 넘긴다(그 상호작용이 필요하면 §7의 응용 앱이 담당).

### 5.2 타입+제목+연도 매칭
ID와 별개로, **(type, title, year)** 조합을 "같은 작품" 판단의 보조 키로 활용한다.
- 용도: 검색, 그리고 (실험 브랜치의) 중복 감지.
- 책 "Dune"과 영화 "Dune"을 type으로 구분하여 동명 충돌을 줄인다.

### 5.3 doctest 전략 (요구는 1개, 안전하게 3개)
다음 **3곳**에 `>>>` 예시를 단다. 모두 입출력이 결정적인 대상:
1. `utils.render_stars()` — 평점→별 변환
2. `Media.set_rating()` (또는 `_validate_rating` 경유) — 범위·소수 자리 검증 동작
3. `Book.summary()` — 상속·표현 결과

**함정 — doctest를 걸지 말 것:**
- `to_dict()` / `save_json()` / `load_json()` 등 **dict·JSON을 다루는 메서드**.
  dict 순서나 객체 repr 때문에 출력이 환경마다 달라져 doctest가 깨지기 쉽다.
- JSON·dict 동작은 **pytest로만** 검증한다(값 비교). doctest는 출력이 고정된
  세 곳에만.

---

## 6. ID 발급·삭제 동작 요약

| 동작 | 결과 |
|---|---|
| `add(book)` (첫 추가) | book.id = 1, 카운터 → 2 |
| `add(movie)` | movie.id = 2, 카운터 → 3 |
| `remove(1)` | id=1 항목 제거. 남은 항목: id=2. 카운터는 그대로 3 |
| `add(another)` | another.id = 3 (1을 재사용하지 않음) |

---

## 7. Git 브랜치 전략 (확정 + 일부 미확정)

- **`main`** — 핵심 기능만. **그 자체로 완결**되어야 함(테스트 8개 통과, pip 설치
  가능). 채점은 main 기준일 가능성이 높으므로 main을 항상 정상 상태로 유지.
  - main 핵심 기능: 추가/삭제, 전체 목록, 제목 검색, 저자·감독 검색, 장르 필터,
    평점 관리, 읽음/시청 상태, JSON 저장/불러오기, 정렬(평점/제목/연도), 통계 분석.
- **`feature/extras`** — 실험·보너스 기능. **중복 감지 / 태그 시스템 / 위시리스트.**
  main 테스트를 깨지 않도록 격리. 있으면 가산점, 없어도 무방.
- **응용 앱 브랜치 (선택, 여력 시)** — 핵심·extras가 끝난 뒤 시간이 남으면, 이 패키지를
  **쓰는 CLI 앱**을 별도 브랜치에서 만든다. `input()`/`print()` 기반 메뉴(추가/목록/삭제/
  검색/저장)로, 강의 범위 안이라 AI 정책상 안전하고 학생이 설명 가능하다. 패키지를
  직접 사용해보며 설계를 검증하는 효과 + 보너스(+10) 가능성.
  - **선 긋기:** CLI까지가 적정선. **웹/GUI(Flask·tkinter 등)는 권장하지 않는다** —
    강의 미포함 가능성이 커서 "이해 없이 제출"(PDF 7장) 리스크가 크고, 작업량 대비
    루브릭 점수와 무관하다. ID 복사 버튼 같은 UI는 이 웹/GUI 단계에서나 의미가 있으나,
    리스크 때문에 보류한다.
  - 우선순위: **main 핵심 완성 → 테스트·문서 마무리 → extras → (그래도 여력) CLI 앱.**

**근거 — 왜 기능을 줄이고 브랜치로 나눴나:**
- 루브릭에 "기능 개수" 배점은 없고 객체지향(20)·테스트(20)에 무게가 쏠려 있다.
  기능이 많을수록 테스트·docstring 부담만 커지고 품질이 떨어진다.
- 중복감지·태그·위시리스트는 상속 설계와 직접 연결되지 않는다. main에서 빼서
  핵심 품질을 챙기고, 실험 브랜치에 두면 Git 운영 점수(루브릭 6번)의 좋은 증거가
  된다(브랜치 따고 비교·머지한 이력).

---

## 8. 설계 ↔ PDF 요구사항·루브릭 매핑

> Claude Code는 첨부된 PDF 원본의 §4(필수 요구사항)·§8(루브릭)을 1차 기준으로
> 삼고, 아래 표로 "이 설계가 각 항목을 어디서 충족하는지" 대조할 것.

| PDF 항목 (배점) | 이 설계에서의 충족 지점 |
|---|---|
| 1. 패키지 구조·설치 (15) | §2 표준 구조 + setup.py 메타데이터(name/version/author/install_requires) + `__init__.py`에서 4개 클래스 노출. 새 venv에서 `pip install .` 한 번에 성공할 것. |
| 2. 객체지향·상속 (20) | §3. 클래스 4개, 책임 분리(Media/Library), `super()`로 init·to_dict 재사용, 자식의 `summary()` 오버라이드로 상속이 형식적이지 않음, 의미 있는 비공개 메서드 2개(`_validate_rating`, `_set_consumed`). |
| 3. PEP 8 (10) | §0.2. pycodestyle 경고 0건 목표. snake_case/CamelCase, import 순서(표준→서드파티→로컬). results.md에 출력 첨부. |
| 4. 문서화 (15) | 모든 public 클래스·메서드·함수에 docstring(:param:/:return:/:ivar:). doctest 3곳(§5.3). README 6개 항목. |
| 5. pytest (20) | tests/에 8개 이상. 정상 5+ (add/remove/search/filter/sort/rating/consumed/json/stats), 엣지 3+ (빈 라이브러리, 잘못된 평점 타입·범위, 소수 둘째 자리, None/잘못된 타입 입력, 없는 ID 삭제, 경계값 0.0/5.0). 함수명은 `test_`로 시작하고 의도가 드러나게. |
| 6. Git (10) | §7. 의미 있는 커밋 7개+, 명령형 메시지. .gitignore(`__pycache__/`, `*.pyc`, `.venv/`, `.pytest_cache/`). 브랜치 전략으로 워크플로 증거 강화. |
| 7. 가독성·DRY (10) | `render_stars` 공유, `super()` 재사용, `_set_consumed` 공유, magic number 상수화(평점 상·하한 등), 자기 설명적 이름. |
| 보너스 (+10) | (선택) `feature/extras`의 추가 기능, coverage 측정, CI 등. 여력 있을 때만. |

---

## 9. 엣지 케이스 체크리스트 (pytest용 참고)

정상 케이스(5+)와 엣지 케이스(3+)를 균형 있게. 엣지 후보:
- 빈 Library에서 `list_all()` / `sort_by()` → 빈 리스트.
- 빈 Library에서 `stats()` → 0으로 나누기 없이 안전한 결과(개수 0, 평균 0 또는 None).
- `set_rating(-1)` / `set_rating(5.1)` → `ValueError`.
- `set_rating("good")` (잘못된 타입) → 적절한 예외.
- 소수 둘째 자리(3.75) 입력 시 정책대로 거부 또는 반올림.
- 존재하지 않는 ID로 `remove()` → 정의된 동작(예: False 반환 또는 예외, 구현 시 고정).
- 경계값 0.0, 5.0은 유효해야 함.
- `render_stars(0)` (미평가) → 빈 별 또는 정의된 표현.
- JSON 저장 후 불러오면 동일 항목·동일 타입(Book/Movie)으로 복원되는지
  (`utils`의 dict→객체 복원 함수 검증).

---

## 10. 결정 완료 사항 + 남은 확인거리

### 10.1 이 세션에서 최종 확정한 정책
- **평점 소수 둘째 자리 입력 → 거부(`ValueError`)** (§4.1). 반올림 안 함.
- **`remove(없는 ID)` → `False` 반환** (§5.1). 예외 안 던짐.
- **응용 앱은 CLI까지가 적정선, 웹/GUI는 권장 안 함** (§7). 우선순위는 핵심→문서→
  extras→CLI 순.

위 결정들은 코드 주석과 README/docstring에 그대로 명시하여, 학생이 "왜 이렇게 했는지"를
설명할 수 있게 한다(PDF 7장 대응).

### 10.2 Claude Code가 구현하며 고정할 자잘한 항목
- 잘못된 타입(`set_rating("good")` 등) 입력 시 예외 종류(`TypeError`/`ValueError`)를
  하나로 정해 docstring·테스트에 명시.
- `render_stars(0)`(미평가)의 표현(빈 별 ☆☆☆☆☆ 권장) 확정.
