# media_library

도서·영화 컬렉션을 추가·검색·통계 분석하는 pip 설치 가능 Python 패키지.
공통 부모 클래스 `Media`로부터 `Book`, `Movie`가 상속하고, `Library`가 컬렉션을
관리한다. (Python 프로그래밍 기말 프로젝트 — 주제 B)

> **GitHub:** `<제출 전 본인 저장소 URL로 교체>`

## 1. 프로젝트 개요

보유한 도서/영화 정보를 객체로 관리하는 작은 라이브러리다. 객체지향 설계(상속·
`super()`·비공개 메서드), 문서화(docstring·doctest), 자동화 테스트(pytest),
PEP 8 준수에 초점을 맞췄다. 외부 런타임 의존성 없이 표준 라이브러리만 사용한다.

- 클래스 4개: `Media`(부모) → `Book`/`Movie`(자식), `Library`(컬렉션)
- 평점은 0.0~5.0(소수 첫째 자리), 미평가는 0
- 별점 표시: `★`=1점, `☆`=0.5점 (특수문자를 피해 한글 콘솔에서도 안전)

## 2. 설치 방법

```bash
# 가상환경 권장
python -m venv .venv
# Windows: .venv\Scripts\activate   /   macOS·Linux: source .venv/bin/activate

# 패키지 설치 (setup.py가 있는 루트에서)
pip install .

# (개발·테스트 도구까지) 
pip install -r requirements.txt
```

## 3. 빠른 시작 (Quick Start)

아래 코드를 그대로 복사해 실행할 수 있다.

```python
from media_library import Library, Book, Movie

lib = Library()
lib.add(Book("Dune", 1965, "SF", author="Frank Herbert", pages=412))
lib.add(Movie("Dune", 2021, "SF", director="Denis Villeneuve", runtime=155))

# 평점 설정 / 읽음 표시 (id로 구분되며, 같은 제목도 타입으로 구분됨)
first = lib.list_all()[0]
first.set_rating(4.5)
first.mark_read()

# 목록 출력
for item in lib.list_all():
    print(item.id, item.summary())

# 검색 / 정렬 / 통계
print([b.title for b in lib.search_by_creator("Villeneuve")])
print([m.title for m in lib.sort_by("rating")])
print(lib.stats())

# 저장 / 불러오기
lib.save_json("my_library.json")
lib2 = Library()
lib2.load_json("my_library.json")
```

## 4. 주요 기능

| 분류 | 메서드 | 설명 |
|---|---|---|
| 추가/삭제 | `add(media)` / `remove(id)` | 추가 시 정수 ID 자동 부여, 삭제는 True/False |
| 조회 | `list_all()` | 항목 객체 리스트 반환 |
| 검색 | `search_by_title(kw)` / `search_by_creator(kw)` | 제목 / 저자·감독 부분 일치 |
| 필터 | `filter_by_genre(genre)` | 장르 일치 |
| 정렬 | `sort_by("rating"\|"title"\|"year")` | 평점 정렬 시 미평가는 뒤로 |
| 평점 | `set_rating(value)` | 0.0~5.0 검증(범위·소수자리 위반 시 예외) |
| 상태 | `mark_read()`/`is_read()`, `mark_watched()`/`is_watched()` | 읽음/시청 |
| 영속화 | `save_json(path)` / `load_json(path)` | JSON 저장·복원(타입 보존) |
| 통계 | `stats()` | 개수·타입별 개수·평균 평점·소비 완료 수 |

## 5. 테스트 실행 방법

```bash
# 단위 테스트 + doctest
pytest --doctest-modules media_library/ tests/

# 스타일 검사 (경고 0건 목표)
pycodestyle media_library/ tests/
```

예시 출력:

```
............................                                             [100%]
28 passed in 0.14s
```

(전체 검증 캡처는 `results.md` 참조.)

## 6. 작성자

- 작성자: `<학번_이름>`  *(제출 전 수정)*
- 과목: Python 프로그래밍 — 기말 프로젝트(주제 B: media_library)
