# 01_python_datatypes

Python 데이터 타입 심화 강의 자료 정리.  
PPT: python_datatypes_1-4 ~ 4-4  
datacamp: datacamp-04

---

## Part 1 — 리스트, 튜플, 문자열

### PPT

#### 데이터 타입이란?
- 데이터 타입 시스템은 프로그래밍 언어의 기능과 한계를 결정
- 어떤 연산이 가능하고, 데이터가 메모리에 어떻게 저장되는지를 이해하는 첫걸음
- 컨테이너 시퀀스: 다른 데이터를 담는 자료구조. 집계·정렬 등에 활용
  - 가변/불변: list, set은 가변(mutable), tuple은 불변(immutable)
  - 반복 가능(Iterable): for 루프 등으로 순회하며 각 요소에 접근

#### 리스트 (List)
- 순서 보장, 가변(Mutable), 인덱스 접근 가능
- `cookies = ['chocolate chip', 'peanut butter', 'sugar']`
- `cookies.append('Tirggel')` → 요소 추가
- `print(cookies[2])` → `sugar`

#### 리스트 결합 및 탐색
- `+` 연산자: 새 리스트 생성
- `.extend(list)`: 기존 리스트에 다른 리스트 추가 (기존 리스트 수정)
- `.index('sugar')`: 값의 인덱스(위치) 반환
- `.pop(index)`: 해당 인덱스 요소 제거 후 값 반환

#### 리스트 순회 및 정렬
- 리스트 컴프리헨션: 리스트를 순회하며 변환하는 간결한 문법
  ```python
  titlecase_cookies = [cookie.title() for cookie in cookies]
  ```
- `sorted(list)`: 새로운 정렬된 리스트 반환 (원본 변경 안 됨)
- 대문자를 소문자보다 먼저 정렬 (ASCII 순서). 대소문자 무시: `sorted(list, key=str.lower)`

#### 튜플 (Tuple)
- 순서 보장, 불변(Immutable), 인덱스 접근 가능, 언패킹 지원

#### zip()으로 튜플 생성 및 언패킹
```python
us_cookies = ['Chocolate Chip', 'Brownies', 'Peanut Butter']
in_cookies = ['Punjabi', 'Fruit Cake Rusk', 'Marble Cookies']
top_pairs = list(zip(us_cookies, in_cookies))
# → [('Chocolate Chip','Punjabi'), ('Brownies','Fruit Cake Rusk'), ...]

us_num_1, in_num_1 = top_pairs[0]
# us_num_1 → 'Chocolate Chip', in_num_1 → 'Punjabi'
```

#### 튜플 활용: 루프와 enumerate
```python
for us_cookie, in_cookie in top_pairs:
    print(in_cookie)
    print(us_cookie)

for idx, item in enumerate(top_pairs):
    us, ind = item
    print(idx, us, ind)
```
- 주의: 뒤에 쉼표를 붙이면 의도치 않은 튜플이 됨: `item = 'butter',` → `('butter',)`

#### 문자열 (Strings)
- f-string (포맷 문자열)
  ```python
  cookie_name = "Anzac"
  cookie_price = "$1.99"
  print(f"Each {cookie_name} costs {cookie_price}.")
  ```
- `.join()` — 문자열 결합
  ```python
  ages = ["3", "4", "7", "8"]
  print(", ".join(ages))  # → "3, 4, 7, 8"
  ```
- 문자열 검색
  ```python
  "long" in "Life is a long lesson"  # → True
  "life" in "Life is...".lower()     # → True
  # .startswith(), .endswith() — 대소문자 주의
  ```

---

### datacamp (datacamp-04 — Part 1)

#### 리스트
- 순서가 있고 인덱스로 접근 가능한 가변 컨테이너 시퀀스
- `.append()`: 요소 하나 추가
- `+` 연산자: 두 리스트를 더해 새 리스트 반환
- `.extend()`: 두 번째 리스트의 모든 값을 기존 리스트에 추가
- `.index(value)`: 값의 인덱스 반환
- `.pop(index)`: 해당 인덱스 요소 제거하고 값 반환
- 리스트 컴프리헨션: 리스트를 순회하며 `.title()` 등 변환 적용
- `sorted(list)`: 알파벳 순서로 새 리스트 반환

#### 튜플
- 리스트와 유사하지만 불변(Immutable). 요소 추가/삭제 불가
- 처리가 빠르고 메모리 효율이 높음
- `zip()`: 두 리스트를 쌍으로 묶어 튜플의 이터레이터 생성
- 튜플 언패킹(unpacking): `us_num_1, in_num_1 = top_pairs[0]` — 더 읽기 쉽고 오류 적은 코드
- `enumerate()`: `(인덱스, 값)` 형태의 튜플 생성. 위치 추적에 유용
- 쉼표로 끝나는 줄은 의도치 않게 튜플 생성 가능 (`item = 'butter',` → `('butter',)`)

#### 문자열
- f-string: `f"Each {cookie_name} costs {cookie_price}"` — 변수를 중괄호 안에 직접 삽입
- `.join(list)`: 문자열로 리스트 원소를 연결. `', '.join(ages)` → `"3, 4, 7, 8"`
- `.startswith('A')`, `.endswith('d')`: 문자열 시작/끝 검사. 대소문자 구분
- `in` 연산자: `"long" in "Life is a long lesson"` → `True`. 대소문자 구분
- `.lower()`로 대소문자 구분 없이 검색 가능

---

## Part 2 — 딕셔너리

### PPT

#### 딕셔너리 생성과 반복
- 키(key)/값(value) 쌍으로 데이터를 저장, 중첩 가능, 반복(iteration) 가능
- `dict()` 또는 `{}` 로 생성

```python
art_galleries = {}
for name, zip_code in galleries:
    art_galleries[name] = zip_code

for name in sorted(art_galleries)[-5:]:
    print(name)
```

#### 안전한 키 검색
- 존재하지 않는 키에 접근하면 `KeyError` 발생 (프로그램 중단)
- `.get(key, default)` 메서드로 안전하게 검색 — 키 없으면 기본값 반환
  ```python
  art_galleries.get('Louvre', 'Not Found')  # → 'Not Found'
  art_galleries.get('Zarre Andre Gallery')  # → '10011'
  ```

#### 딕셔너리 추가 및 확장
- 직접 할당: `art_galleries['10007'] = galleries_10007`
- `.update(other)`: 다른 딕셔너리, 튜플, 키워드로 갱신
  ```python
  new_data = [('A J ARTS', '(718) 763-5473'), ('Doug Meyer', '(718) 375-8006')]
  art_galleries['11234'].update(new_data)
  ```

#### 딕셔너리에서 삭제
- `del art_galleries['11234']`: 키/값 쌍을 직접 삭제. 존재하지 않는 키 삭제 시 `KeyError`
- `.pop(key, default)`: 안전하게 키/값을 제거하고 값을 반환. 기본값 지정 시 에러 없음

#### 파이썬답게 딕셔너리 사용하기
- `.items()` 메서드로 키-값 쌍을 반복
  ```python
  for gallery, phone in art_galleries.items():
      print(gallery)
      print(phone)
  ```
- `in` 연산자로 키 존재 여부 확인 (`.get()`보다 더 효율적)
  ```python
  '11234' in art_galleries           # False
  if '10010' in art_galleries:
      print('찾았습니다:', art_galleries['10010'])
  ```

#### 중첩 딕셔너리
- 이중 인덱싱으로 접근: `art_galleries['10027']['Inner City Art Gallery Inc']`
- 반복되는 데이터 구조 관리에 유용

#### 딕셔너리 핵심 메서드 정리
| 메서드 | 설명 |
|---|---|
| `.get(key, default)` | 안전하게 값을 조회 (키 없으면 기본값 반환) |
| `.keys()` | 모든 키를 반환 |
| `.values()` | 모든 값을 반환 |
| `.items()` | 모든 키-값 쌍을 반환 (반복에 활용) |
| `.update(other)` | 다른 딕셔너리/튜플로 갱신 |
| `.pop(key, default)` | 키를 삭제하고 값을 반환 |
| `del dict[key]` | 키/값 쌍을 삭제 (반환값 없음) |
| `key in dict` | 키 존재 여부를 확인 (True/False) |

---

### datacamp (datacamp-04 — Part 2)

#### 딕셔너리 생성과 반복
- 키/값 쌍을 저장. 키는 알파눔릭이어야 하지만 값은 어떤 데이터 타입이든 가능
- 중첩 딕셔너리로 계층적 데이터 표현 가능
- `dict()` 또는 `{}` 단축 표기로 생성
- 반복 시 기본으로 키만 순회. `.items()`로 키/값 튜플 순회

#### 안전한 키 검색
- 없는 키에 접근하면 `KeyError` 발생 → 코드 종료
- `.get(key)`: 키가 없으면 `None` 반환
- `.get(key, "Not Found")`: 키가 없으면 두 번째 인자 반환

#### 딕셔너리 추가 및 확장
- 새 키로 인덱싱하여 값 할당: `dict['new_key'] = value`
- `.update(other_dict_or_tuples)`: 다른 딕셔너리나 튜플 목록으로 갱신

#### 삭제
- `del dict['key']`: `KeyError` 발생 가능
- `.pop('key')`: 안전하게 제거. 존재하지 않으면 `None` 반환(기본값 지정 시)

#### 파이썬다운 딕셔너리 사용
- `.items()`: `dict_items` 객체 반환. 키/값 튜플을 언패킹하며 반복 가능
- `in` 연산자: 불리언 반환. `if '10010' in art_galleries:` 형태로 사용

#### 중첩 딕셔너리
- 연도별 데이터, 그룹화된 데이터, 조직 구조 등에 유용
- 이중 인덱싱으로 중첩 값 접근: `dict['outer_key']['inner_key']`
- `.get()`을 중첩해서 사용 가능

---

## Part 3 — 숫자형, 불리언, 집합

### PPT

#### 숫자형 데이터 타입
- 정수 (Integer, `int`): 소수점 없는 정수. 큰 값도 정밀하게 표현 가능
  - `int(123456789123456789)` → `123456789123456789` (값 손실 없음)
- 실수 (Float): 소수점이 포함된 수 (근사값). 과학적 표기법 사용 가능
  - `float(123456789123456789)` → `1.2345678912345678e+17` (정밀도 손실 발생)
- `Decimal` 타입: 정확한 정밀도 보장. 통화(금융) 계산에 필수
  ```python
  from decimal import Decimal
  Decimal('123456789123456789')  # 문자열로 전달하면 정밀도 유지
  ```

#### 실수(float) 출력 포맷팅
- 기본 출력: `print(0.00001)` → `1e-05` (과학적 표기법)
- f-string으로 포맷 지정: `print(f"{0.00001:f}")` → `0.000010`
- 소수 자릿수 지정: `print(f"{0.0000001:.7f}")` → `0.0000001`
- `:f` 포맷은 기본 소수점 6자리까지 표시

#### Python 나눗셈 연산자
- `4 / 2` → `2.0` (float division)
- `7 // 3` → `2` (floored division, 나머지 버림)

#### 불리언 (Boolean)
- `True` / `False`. Python에서는 반드시 대문자로 시작
- `if out_of_cookies:` → 불리언으로 조건 분기

#### 참 같은 값(Truthy)과 거짓 같은 값(Falsy)
| Truthy (참) | Falsy (거짓) |
|---|---|
| `1` (0이 아닌 숫자) | `0` (숫자 0) |
| `"Cookies"` (비어있지 않은 문자열) | `""` (빈 문자열) |
| `["Cake", "Pie"]` (비어있지 않은 리스트) | `[]` (빈 리스트) |
| `{"key": "value"}` (비어있지 않은 딕셔너리) | `{}` (빈 딕셔너리) |
|  | `None` |

#### 비교 연산자
- `==`, `!=`, `<`, `<=`, `>`, `>=` → 불리언 값 반환

#### 실수(float) 비교 시 주의사항
- float는 근사값이므로 `==` 비교 시 예상치 못한 결과 발생 가능
- `0.1 + 1.1 == 1.2` → `False` (실제 값: `1.2000000000000002`)

#### 집합 (Set)
- 고유성(Unique): 중복 요소 자동 제거
- 비순서(Unordered): 인덱스로 접근 불가
- 변경 가능(Mutable): 요소 추가/삭제 가능
- 수학의 집합론(Set Theory)을 Python으로 구현
  ```python
  cookies = ['초코칩', '땅콩버터', '초코칩', '오트밀크림', '초코칩']
  types = set(cookies)
  print(types)  # {'초코칩', '오트밀크림', '땅콩버터'}
  ```

#### 집합 수정
- `.add(element)`: 단일 요소 추가. 이미 있으면 무시
- `.update(iterable)`: 여러 요소 병합

#### 집합에서 요소 제거
- `.discard(value)`: 안전한 제거. 없는 요소 삭제 시 에러 없음
- `.pop()`: 임의 요소 제거 후 반환. 빈 집합에서 호출 시 `KeyError`

#### 집합 연산
- `.union(other)`: 합집합 (OR). 두 집합의 모든 요소를 하나로 합침
- `.intersection(other)`: 교집합 (AND). 두 집합에 모두 포함된 요소만 반환
- `.difference(other)`: 차집합. 호출 집합에만 있고 인자 집합에는 없는 요소 반환

---

### datacamp (datacamp-04 — Part 3)

#### 숫자형 타입
- `int`: 정수. 큰 값도 정밀하게 표현
- `float`: 소수. 근사값이므로 정밀도 손실 가능
- `Decimal`: `from decimal import Decimal`. 정확한 소수 표현, 금융 계산에 사용
- `print(f"{0.00001:f}")` → `0.000010`. `:f` 뒤에 `.N` 추가로 자릿수 지정
- `/` (float division), `//` (floored division)

#### 불리언
- `True`/`False` — 반드시 대문자
- Truthy: 0이 아닌 숫자, 비어있지 않은 문자열/리스트/딕셔너리
- Falsy: `0`, `""`, `[]`, `{}`, `None`
- `float` 비교 주의: `0.1 + 1.1 == 1.2` → `False` (부동소수점 정밀도 문제)

#### 집합
- `set(list)`로 리스트에서 중복 제거
- `.add()`: 단일 추가. `.update()`: 여러 요소 병합
- `.discard()`: 안전한 제거. `.pop()`: 임의 요소 제거
- `.union()`, `.intersection()`, `.difference()` — 집합 연산

---

## Part 4 — 고급 컬렉션

### PPT

#### collections 모듈
- Python 표준 라이브러리의 일부. 별도 설치 없이 사용 가능
- 기본 자료형의 기능을 확장한 고급 데이터 컨테이너 제공

```python
from collections import Counter
from collections import defaultdict
from collections import namedtuple
```

#### Counter — 데이터 빈도 측정
- 리스트나 문자열 등 반복 가능한 객체의 각 요소가 몇 번 등장하는지 자동으로 세어 딕셔너리 형태로 저장
```python
from collections import Counter

fruits = ['사과', '바나나', '사과', '오렌지', '바나나', '사과']
count = Counter(fruits)
print(count)  # Counter({'사과': 3, '바나나': 2, '오렌지': 1})
print(count['사과'])  # 3
```
- `.most_common(n)`: 빈도수가 높은 순서대로 상위 n개를 (요소, 횟수) 튜플의 리스트로 반환

#### defaultdict — 기본값을 가진 딕셔너리
- 존재하지 않는 키에 접근하면 자동으로 기본값 생성. 키 존재 여부 확인 불필요
```python
from collections import defaultdict

# defaultdict(list): 기본값이 빈 리스트
d = defaultdict(list)
for cls, name in data:
    d[cls].append(name)

# defaultdict(int): 기본값이 0
counter = defaultdict(int)
for item in data:
    if item.get('phone'):
        counter['phones'] += 1
```

#### namedtuple — 이름을 가진 튜플
- 인덱스 대신 필드명으로 접근. 모든 인스턴스가 같은 필드를 가짐
```python
from collections import namedtuple

Student = namedtuple('Student', ['name', 'major', 'student_id'])
s1 = Student('김철수', '컴퓨터공학', '2024001')
print(s1.name)   # '김철수'
print(s1.major)  # '컴퓨터공학'
```

#### dataclass — 데이터 클래스
- 기본값 지원, 딕셔너리/튜플 변환, 커스텀 프로퍼티, 불변(frozen) 인스턴스 지원
```python
from dataclasses import dataclass

@dataclass
class Cookie:
    name: str
    quantity: int = 0  # 기본값 설정 가능
```
- `asdict(c)`, `astuple(c)`: 딕셔너리/튜플로 변환
- `@property`로 계산된 값 정의
- `@dataclass(frozen=True)`: 생성 후 값 변경 시 `FrozenInstanceError` 발생

#### 정리
| 범주 | 자료형 |
|---|---|
| 기본 시퀀스 | `list`, `tuple`, `str` |
| 매핑/집합 | `dict`, `set` |
| 숫자/논리 | `int`, `float`, `Decimal`, `bool` |
| 고급 컬렉션 | `Counter`, `defaultdict`, `namedtuple`, `dataclass` |

---

### datacamp (datacamp-04 — Part 4)

#### Counter
- 딕셔너리 기반 객체. 리스트를 받아 각 요소의 등장 횟수를 딕셔너리 형태로 저장
- `Counter(list)` 생성. 키처럼 인덱싱 가능
- `.most_common(n)`: 상위 n개를 (항목, 횟수) 튜플 리스트로 반환. 인자 없으면 전체 반환
- 빈도 분석(frequency analytics)에 매우 유용

#### defaultdict
- 모든 값이 특정 타입으로 기본값 설정. 없는 키에 접근해도 에러 없이 기본값 생성
- `defaultdict(list)`: 기본값이 빈 리스트. 리스트별로 데이터를 그룹화할 때 유용
- `defaultdict(int)`: 기본값이 0. 카운터로 사용할 때 유용
- 일반 딕셔너리처럼 사용 가능. 기존 키는 다른 타입으로 덮어쓸 수 있음

#### namedtuple
- 이름이 있는 위치들을 가진 튜플. 키 이름으로 데이터에 접근 가능
- `namedtuple('TypeName', ['field1', 'field2'])` 형태로 생성
- pandas 없이 구조화된 데이터를 표현할 때 유용
- 모든 인스턴스가 동일한 필드 보유. `.get()` 없이 안전한 접근 가능

#### dataclass
- namedtuple보다 더 강력한 데이터 표현 방식
- 필드에 기본값 설정 가능
- `asdict()`, `astuple()`: 딕셔너리/튜플로 자동 변환
- `@property` 데코레이터로 커스텀 프로퍼티(계산된 값) 정의
- `@dataclass(frozen=True)`: 불변 인스턴스. 값 변경 시 에러 발생
