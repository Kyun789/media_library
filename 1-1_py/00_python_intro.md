# 00_python_intro

Python 프로그래밍 입문 강의 자료 정리.  
PPT: Python_프로그래밍_입문_Chapter1-3 ~ Chapter3-3  
datacamp: datacamp-01

---

## Chapter 1 — Python이란? / 변수와 데이터 타입

### PPT

#### Python 소개
- 범용 프로그래밍 언어 — 앱, 자동화, 웹 개발 등 다양한 분야에 활용
- Facebook, Netflix, Spotify 등 글로벌 기업이 사용
- 명확하고 읽기 쉬운 문법
- 거대한 개발자 커뮤니티와 풍부한 라이브러리
- 무료 & 오픈소스 — 누구나 사용 가능

#### 개발자처럼 생각하기
- Python 스크립트: Python 코드가 저장된 파일(.py)을 실행하여 프로그램을 동작시킴
- 개발 실천 원칙: 작게 시작 → 반복 개선 → 테스트 → 문서화

#### print() 함수
- Python에 내장된 함수로, 코드의 실행 결과를 화면에 출력
- 큰따옴표 또는 작은따옴표 모두 사용 가능
- `print("Hello, world!")` / `print('Hello, world!')`
- 주석: `#` 기호로 시작하며 실행에 영향을 주지 않음

#### 변수 (Variables)
- 데이터를 저장하고 재사용할 수 있는 이름표
- 코드를 읽기 쉽고 수정하기 쉽게 만듦
- 변수명은 소문자 + 밑줄(snake_case) 사용: `ingredient_name`
- 예: `ingredient_name = "Tomatoes"` / `ingredient_quantity = 2`
- 변수 값은 재할당으로 변경 가능

#### 데이터 타입: 문자열 (String)
- 텍스트 값을 나타내는 데이터 타입, `str`
- 작은따옴표 또는 큰따옴표로 감쌈
- 아포스트로피가 포함된 텍스트는 큰따옴표 사용: `"Chef's secret seasoning"`
- Python은 값의 형태에 따라 데이터 타입을 자동으로 지정

#### 데이터 타입: 숫자와 불리언
- 정수 (Integer, `int`): 소수점 없는 정수, 따옴표 불필요
- 실수 (Float, `float`): 소수점이 있는 숫자, 따옴표 불필요
- 불리언 (Boolean, `bool`): `True` 또는 `False`, 대문자로 시작, 따옴표 불필요
- `type()` 함수로 데이터 타입 확인

#### 연산자 (Operators)
- 산술 연산자: `+` 덧셈, `-` 뺄셈, `*` 곱셈, `/` 나눗셈
- 숫자 연산: 일반 수학 연산과 동일하게 동작
- 문자열 연산: `+` (연결), `*` (반복)만 사용 가능
  - `"Hi" + "There"` → `"HiThere"`
  - `"Hi" * 3` → `"HiHiHi"`
- 서로 다른 데이터 타입끼리 `+` 하면 에러 발생

---

### datacamp (datacamp-01)

#### What is Python?
- 범용 프로그래밍 언어로 애플리케이션, 자동화, 웹사이트 등 다양한 소프트웨어 구축에 사용
- 명확하고 읽기 쉬운 문법과 거대한 개발자 커뮤니티로 유명
- 완전히 무료이며 오픈소스

#### Python 변수와 데이터 타입
- 변수는 같은 값을 반복 입력하지 않도록 데이터에 이름을 붙인 "라벨된 컨테이너"
- Python 변수명 표준: 소문자와 밑줄 사용 (snake_case) — `ingredient_name`
- 문자열(String): 텍스트를 저장하는 데이터 타입. 작은따옴표나 큰따옴표 모두 사용 가능
- 아포스트로피 포함 시 큰따옴표 사용 (`"Chef's secret seasoning"`)
- 정수(Integer): 소수점 없는 정수. 따옴표 불필요
- 실수(Float): 소수점이 있는 수. 따옴표 불필요
- 불리언(Boolean): `True` 또는 `False`. 반드시 대문자로 시작, 따옴표 불필요
- `type()` 함수로 변수의 데이터 타입 확인 가능. 어떤 연산이 가능한지 결정하는 데 유용
- 산술 연산자: `+`, `-`, `*`, `/`. 문자열에는 `+`(연결)와 `*`(반복)만 사용 가능

#### 문자열 심화
- 문자열은 메시지 출력, 텍스트 입력 처리, 파일 이름 관리, 출력 포맷팅, 데이터 처리에 모두 사용
- 여러 줄 문자열(Multi-line): 삼중 따옴표 `"""텍스트"""` 사용
- 메서드(Method): 특정 데이터 타입에서만 사용할 수 있는 함수. `string_variable.method()` 형태로 호출
  - `.replace(old, new)`: 문자열 내 특정 텍스트를 다른 텍스트로 교체
  - `.lower()`: 소문자로 변환
  - `.upper()`: 대문자로 변환

#### 리스트 (List)
- 여러 값을 하나의 변수에 저장하는 자료구조. 대괄호 `[]`와 쉼표로 구분
- `ingredients = ["pasta", "tomatoes", "garlic", "basil", "olive oil", "salt"]`
- 인덱스는 0부터 시작. `ingredients[0]` → `"pasta"`, `ingredients[-1]` → 마지막 요소
- 슬라이싱: `list[start:end]` (end 인덱스는 포함 안 됨)
  - `ingredients[1:3]` → `["tomatoes", "garlic"]`
  - `ingredients[3:]` → 네 번째 요소부터 끝까지
  - `ingredients[:3]` → 처음부터 세 번째까지
  - `ingredients[::2]` → 매 두 번째 요소 (step)

#### 딕셔너리 (Dictionary)
- 키(Key)와 값(Value)의 쌍으로 데이터를 저장하는 자료구조
- `recipe = {"pasta": 500, "tomatoes": 400, "garlic": 15}`
- 키로 접근: `recipe["pasta"]` → `500`
- `.values()`, `.keys()`, `.items()` 메서드로 각각 모든 값, 키, 키-값 쌍 조회
- 새 키-값 쌍 추가: `recipe["parmesan"] = 50`
- 기존 값 수정: `recipe["pasta"] = 1000`
- 중복 키는 마지막 값으로 덮어씌워짐 (에러 없음)

#### 집합 (Set)
- 고유한 값만 저장하는 자료구조. 중복 데이터 자동 제거
- 값 변경 불가(추가/삭제만 가능), 인덱스 없음(순서 보장 안 됨)
- 중괄호 `{}`로 생성 (콜론 없음). `set(list)` 함수로 리스트를 집합으로 변환
- 인덱싱 불가. `sorted(set)` 으로 정렬된 리스트 반환
- 검색 속도가 리스트보다 훨씬 빠름

#### 튜플 (Tuple)
- 한번 만들면 절대 바꿀 수 없는 불변(Immutable) 자료구조
- 값 추가, 삭제, 변경 모두 불가능. 순서가 있어 인덱싱 가능
- 소괄호 `()`로 생성: `serving_sizes = (1, 2, 4, 6, 8)`
- `tuple(list)` 함수로 리스트를 튜플로 변환
- 수정 시도 시 TypeError 발생

---

## Chapter 2 — 파이썬 데이터 구조

### PPT

#### 문자열 (String)
- 생성: 작은따옴표 또는 큰따옴표 사용. 아포스트로피 포함 시 큰따옴표 권장
- 여러 줄 문자열: 삼중 따옴표 `"""텍스트"""` 사용 → 가독성 향상, docstring 활용
- 문자열 메서드: `.replace()`, `.lower()`, `.upper()`

#### 리스트 (List)
- 순서가 있고 수정 가능. 인덱스는 0부터 시작, `-1`은 마지막 요소
- 슬라이싱: `list[start:end]` (end 미포함), step 지정 가능 `list[::2]`

#### 딕셔너리 (Dictionary)
- 키(key)/값(value) 쌍으로 저장. 중괄호 `{}` + 콜론으로 생성
- `print(type(recipe))` → `<class 'dict'>`
- 중복 키는 마지막 값만 유지

#### 집합 (Set)
- 고유값만 저장, 중복 자동 제거. `set()` 함수로 변환
- 인덱싱 불가. `sorted(set)` 으로 정렬된 리스트 반환

#### 튜플 (Tuple)
- 소괄호 `()`로 생성. 불변(Immutable). 인덱싱 가능

#### 자료구조 비교 요약
- 순서가 있고 수정 가능해야 한다면 → 리스트
- 키로 빠르게 찾아야 한다면 → 딕셔너리
- 중복 없이 고유값만 필요하다면 → 집합
- 절대 변하지 않아야 한다면 → 튜플

---

## Chapter 3 — 조건문과 반복문

### PPT

#### 불리언 (Boolean)
- 참(`True`) 또는 거짓(`False`) 두 가지 값만 가지는 데이터 타입
- 비교 연산의 결과로 사용. 반드시 대문자로 시작

#### 비교 연산자
- `==` 같다, `!=` 같지 않다, `<` 작다, `<=` 작거나 같다, `>` 크다, `>=` 크거나 같다
- 문자열도 비교 가능 (알파벳/유니코드 순서로 비교): `"James" > "Brian"` → `True`

#### 조건문 (if / elif / else)
- `if 조건식:` → 조건이 참이면 코드 블록 실행
- 조건식 뒤에 반드시 콜론(`:`)
- 실행 코드는 반드시 들여쓰기 (스페이스 4칸 또는 탭)
- `elif`: 여러 개 사용 가능
- `else`: 선택 사항. 위에서 아래로 순차 평가

```python
if pasta_qty >= required:
    print("충분합니다!")
elif pasta_qty >= 300:
    print("조금 부족합니다")
else:
    print("재료가 부족합니다")
```

#### for 반복문
- `for 변수 in 시퀀스:` 형태. 리스트, 딕셔너리, 문자열 등 모든 이터러블 순회 가능
- 딕셔너리 순회: `.items()`는 키-값 쌍, `.keys()`는 키만, `.values()`는 값만
- `range()` 함수: `range(start, end)`, end 값은 포함되지 않음

```python
for item, qty in 재료.items():
    print(item, ":", qty)

for i in range(1, 6):
    print(i)  # 1, 2, 3, 4, 5
```

#### while 반복문
- `while 조건:` — 조건이 참인 동안 계속 반복 실행
- 조건이 `False`가 되도록 변수를 반드시 업데이트
- 무한 루프 주의. `break`로 루프 탈출 가능. 실행 중 중단: `Ctrl+C`
- `if` vs `while`: `if`는 조건 확인 후 1회 실행, `while`은 조건이 True인 동안 반복 실행

#### 논리 키워드
- `in`: 값이 변수나 자료구조에 존재하는지 확인
- `not`: 조건이 충족되지 않음을 확인
- `and`: 여러 조건이 모두 충족되는지 확인
- `or`: 여러 조건 중 하나 이상 충족되는지 확인

#### 변수 업데이트와 리스트 추가
- 축약 연산자: `count += 1` (`count = count + 1`과 동일), `items -= 1`
- `list.append(값)`: 리스트 끝에 요소 추가

```python
shopping = []
for item, qty in recipe.items():
    if item not in pantry:
        shopping.append(item)
```

---

### datacamp (datacamp-01 — Chapter 3 관련 내용)

#### 비교 연산자
- `==`: 두 값이 동일한지 확인 (대입 `=`와 구별)
- `!=`: 같지 않은지 확인
- `<`, `<=`, `>`, `>=`: 숫자 비교
- 문자열 비교도 가능 (`"James" > "Brian"` → `True`, 알파벳 순서)

#### 조건문
- `if 조건:` → 조건이 True이면 들여쓴 코드 실행
- 들여쓰기 없으면 에러 발생 (IndentationError)
- `elif`: 이전 조건이 False일 때만 추가 조건 확인. 여러 개 사용 가능
- `else`: 모든 조건이 False일 때 실행하는 catch-all

#### for 반복문
- `for value in sequence:` 형태. "이터러블"에 속한 모든 값에 대해 반복
- 리스트, 문자열, 딕셔너리(`.items()` 사용) 모두 순회 가능
- 딕셔너리를 `.items()`로 순회하면 두 개의 이터레이터(키, 값) 필요
- `range(start, end)`: start부터 end-1까지. `range(1, 6)` → 1, 2, 3, 4, 5

#### while 반복문
- `while 조건:` — 조건이 True인 동안 계속 반복
- 변수를 업데이트하지 않으면 무한 루프 발생 (infinite loop)
- `break` 키워드로 루프 종료 가능

#### 복합 키워드
- `in`: `"pasta" in recipe` → True/False 반환. 리스트보다 훨씬 빠른 검색
- `not`: `if "salt" not in pantry:` — 값이 없는 경우 조건 성립
- `and`: 두 조건이 모두 True일 때만 True
- `or`: 두 조건 중 하나라도 True이면 True
- `.append()`: 리스트 끝에 요소 추가. `shopping_list.append(ingredient)`
