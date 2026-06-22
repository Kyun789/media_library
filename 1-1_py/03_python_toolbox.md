# 03_python_toolbox

Python Toolbox 강의 자료 정리.  
PPT: python_toobox_1-3 ~ 3-3  
datacamp: datacamp-03

---

## Chapter 1 — 이터레이터 (Iterators)

### PPT

#### for 루프를 이용한 반복
```python
employees = ['Nick', 'Lore', 'Hugo']
for employee in employees:
    print(employee)

for letter in 'Data':
    print(letter)

for i in range(4):
    print(i)
```
- 리스트, 문자열, range 객체 등 다양한 이터러블(iterable)을 for 루프로 순회 가능

#### 이터러블 vs 이터레이터
- 이터러블(Iterable): `iter()` 메서드를 가진 객체. 예: 리스트, 문자열, 딕셔너리, 파일 객체
  - `iter()`를 적용하면 이터레이터 생성
- 이터레이터(Iterator): `next()`로 다음 값을 하나씩 반환
  - 값이 소진되면 `StopIteration` 예외 발생
  - 한 번 소진되면 재사용 불가

```python
word = 'Da'
it = iter(word)
next(it)  # → 'D'
next(it)  # → 'a'
next(it)  # → StopIteration!
```

#### 이터레이터 활용 패턴
```python
# * 연산자로 한번에 출력
word = 'Data'
it = iter(word)
print(*it)  # → D a t a

# 딕셔너리 순회
d = {'a': 1, 'b': 2}
for key, val in d.items():
    print(key, val)

# 파일 객체 순회
file = open('file.txt')
it = iter(file)
print(next(it))  # 첫 번째 줄 출력
```

#### enumerate()와 zip()
```python
# enumerate() — 인덱스 + 값
names = ['홍길동', '이순신', '장영실']
for i, v in enumerate(names):
    print(i, v)
# → 0 홍길동 / 1 이순신 / 2 장영실
# start= 으로 시작 인덱스 지정 가능

# zip() — 병렬 순회
heroes = ['아이언맨', '토르']
names_hero = ['스타크', '오딘슨']
for h, n in zip(heroes, names_hero):
    print(h, n)
# → 아이언맨 스타크 / 토르 오딘슨
```

#### 대용량 데이터 청크(chunk) 로딩
```python
import pandas as pd

# 방법 1: 리스트에 결과를 모아 합산
result = []
for chunk in pd.read_csv('data.csv', chunksize=1000):
    result.append(sum(chunk['x']))
total = sum(result)

# 방법 2: 누적 합산 (더 간결)
total = 0
for chunk in pd.read_csv('data.csv', chunksize=1000):
    total += sum(chunk['x'])
print(total)  # → 4252532
```

---

### datacamp (datacamp-03 — Chapter 1)

#### 이터러블과 이터레이터
- 이터러블: `iter()` 메서드를 가진 객체 (리스트, 문자열, range, 딕셔너리, 파일 등)
- for 루프는 내부적으로 이터러블에서 이터레이터를 만들고 순회
- `iter(iterable)`: 이터러블에서 이터레이터 생성
- `next(iterator)`: 다음 값 반환. 소진 시 `StopIteration` 발생
- `*it`(splat operator): 이터레이터의 모든 값을 한 번에 언패킹. 소진 후 재사용 불가

#### 딕셔너리와 파일 순회
- 딕셔너리 키-값 순회: `.items()` 적용 후 언패킹
- 파일 연결도 이터러블. `iter()`와 `next()`로 줄 단위 읽기 가능

#### enumerate()와 zip()
- `enumerate(iterable)`: (인덱스, 값) 튜플로 이루어진 enumerate 객체 반환
  - `list(enumerate(avengers))` 로 리스트 변환 가능
  - `for index, value in enumerate(iterable):` 형태로 언패킹
  - `enumerate(iterable, start=n)`: n부터 인덱스 시작
- `zip(iter1, iter2, ...)`: 여러 이터러블을 묶어 튜플의 이터레이터 반환
  - `list(zip(...))` 으로 리스트 변환
  - `for val1, val2 in zip(iter1, iter2):` 형태로 언패킹
  - `*zip(...)` (splat operator): 모든 요소 한 번에 출력

#### 대용량 파일 청크 처리
- 데이터가 너무 커서 메모리에 한 번에 적재할 수 없을 때 청크 로딩 사용
- `pd.read_csv('file.csv', chunksize=1000)`: 1000행씩 DataFrame으로 읽어오는 이터러블 반환
- 각 청크에서 필요한 연산 수행 후 결과 저장. 전체 파일이 아닌 청크만 메모리 사용

---

## Chapter 2 — 리스트 컴프리헨션과 제너레이터

### PPT

#### for 루프 vs 리스트 컴프리헨션
```python
# for 루프
nums = [12, 8, 21, 3, 16]
new_nums = []
for num in nums:
    new_nums.append(num + 1)
# → [13, 9, 22, 4, 17]

# 리스트 컴프리헨션
new_nums = [num + 1 for num in nums]
# → [13, 9, 22, 4, 17]
```
- `[출력표현식 for 반복변수 in 이터러블]` 구조

#### range()와 리스트 컴프리헨션
```python
result = [num for num in range(11)]
# → [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
```

#### 중첩 루프와 컴프리헨션
```python
# 중첩 for 루프
pairs = []
for num1 in range(0, 2):
    for num2 in range(6, 8):
        pairs.append((num1, num2))

# 리스트 컴프리헨션
pairs = [(num1, num2) for num1 in range(0, 2) for num2 in range(6, 8)]
# → [(0, 6), (0, 7), (1, 6), (1, 7)]
```
- 주의: 중첩 컴프리헨션은 가독성이 떨어질 수 있음. 복잡한 경우 일반 for 루프 사용

#### 조건문이 있는 컴프리헨션
```python
# 이터러블에 대한 조건 (필터링)
[num ** 2 for num in range(10) if num % 2 == 0]
# → [0, 4, 16, 36, 64]

# 출력 표현식에 대한 조건 (if-else)
[num ** 2 if num % 2 == 0 else 0 for num in range(10)]
# → [0, 0, 4, 0, 16, 0, 36, 0, 64, 0]
```
- `%` (모듈로) 연산자: 나눗셈의 나머지. `5 % 2 → 1`, `6 % 2 → 0`

#### 딕셔너리 컴프리헨션
```python
pos_neg = {num: -num for num in range(9)}
# → {0: 0, 1: -1, 2: -2, 3: -3, ...}
```
- `[ ]`: 리스트 컴프리헨션 → list
- `{ k: v }`: 딕셔너리 컴프리헨션 → dict
- `( )`: 제너레이터 표현식 → generator

#### 제너레이터 표현식
```python
# 리스트 컴프리헨션  [ ]
[2 * num for num in range(10)]
# → [0, 2, 4, 6, 8, 10, 12, 14, 16, 18]

# 제너레이터 표현식  ( )
(2 * num for num in range(10))
# → <generator object <genexpr> at 0x...>
```
- 리스트는 모든 값을 메모리에 저장. 제너레이터는 값을 하나씩 생성(지연 평가)

#### 지연 평가와 next()
```python
result = (num for num in range(6))
print(next(result))  # 0
print(next(result))  # 1
# ...
```
- 지연 평가(Lazy Evaluation): `next()` 호출 시마다 값을 하나씩 생성
- 메모리 효율적. 단, 모든 값을 소비하면 다시 사용 불가
- `list(result)`: 제너레이터의 모든 값을 한 번에 리스트로 변환

#### 제너레이터 vs 리스트 컴프리헨션 (대용량 데이터)
```python
# 리스트 컴프리헨션 — 메모리 부족으로 실행 실패
[num for num in range(10**1000000)]

# 제너레이터 표현식 — 즉시 실행 완료
(num for num in range(10**1000000))
```
- 데이터가 크거나 전체 결과가 필요하지 않을 때 제너레이터 사용

#### 제너레이터 함수
```python
def num_sequence(n):
    """0부터 n까지 생성"""
    i = 0
    while i < n:
        yield i
        i += 1

result = num_sequence(5)
for item in result:
    print(item)  # 0, 1, 2, 3, 4
```
- `yield` 키워드: `return` 대신 사용하여 값을 하나씩 반환
- 상태 유지: 호출 사이에 실행 상태 보존

---

### datacamp (datacamp-03 — Chapter 2)

#### 리스트 컴프리헨션
- for 루프로 리스트를 만드는 과정을 한 줄로 압축
- `[출력표현식 for 반복변수 in 이터러블]` 구조
- for 루프보다 계산 효율이 높음
- 어떤 이터러블에서도 사용 가능 (리스트, range, 문자열 등)
- 중첩 리스트 컴프리헨션: 이중 for 루프를 한 줄로. 가독성 저하 주의

#### 고급 컴프리헨션
- 이터러블 조건(필터링): `[n**2 for n in range(10) if n % 2 == 0]`
  - `%` (모듈로): 나눗셈의 나머지. 짝수 확인에 자주 사용
- 출력 표현식 조건: `[n**2 if n % 2 == 0 else 0 for n in range(10)]`
- 딕셔너리 컴프리헨션: `{num: -num for num in range(9)}` — 중괄호 사용, 키:값 형태

#### 제너레이터
- 리스트 컴프리헨션과 유사하지만 괄호 `()` 사용
- 리스트처럼 메모리에 저장하지 않음. 값을 필요할 때만 생성(지연 평가, Lazy Evaluation)
- for 루프 순회 또는 `next()`로 값 하나씩 추출
- `list(generator)` 로 전체 리스트 생성 가능
- 매우 큰 시퀀스에서 메모리 절약 효과 큼

#### 제너레이터 함수
- `yield` 키워드 사용. `return` 대신 시퀀스의 값을 하나씩 반환
- 함수가 호출될 때 generator 객체 생성
- 각 `yield` 후 함수 실행 상태 유지. 다음 호출 시 마지막 yield 이후부터 재개
- 커스터마이즈 가능한 제너레이터 생성에 적합

---

## Chapter 3 — 사례 연구 (World Bank Data)

### PPT

#### 세계은행 데이터 (World Bank Data)
- 반세기 이상의 세계 경제 지표를 포함하는 대규모 데이터셋
- 주요 지표: 인구, 전력 소비, CO₂ 배출량, 문해율, 실업률, 사망률

#### zip() 함수 활용
```python
avengers = ['hawkeye', 'iron man', 'thor', 'quicksilver']
names = ['barton', 'stark', 'odinson', 'maximoff']
z = zip(avengers, names)
print(type(z))    # <class 'zip'>
print(list(z))    # [('hawkeye','barton'), ...]
```

#### 사용자 정의 함수
```python
def raise_both(value1, value2):
    """Raise value1 to the power of value2 and vice versa."""
    new_value1 = value1 ** value2
    new_value2 = value2 ** value1
    new_tuple = (new_value1, new_value2)
    return new_tuple
```

#### 리스트 컴프리헨션 복습
- 기본 형태: `[출력표현식 for 반복변수 in 이터러블]`
- 고급 형태: `[출력표현식 + 출력조건 for 반복변수 in 이터러블 + 이터러블조건]`

#### 제너레이터로 스트리밍 데이터 처리
- 줄 단위 로딩: 제너레이터를 사용하여 파일을 한 줄씩 로드
- 실시간 스트리밍 데이터에도 적용 가능
- 메모리에 전체 데이터를 로드하지 않으므로 매우 큰 파일도 효율적 처리

#### 제너레이터 함수
```python
def num_sequence(n):
    """0부터 n까지 값을 생성"""
    i = 0
    while i < n:
        yield i
        i += 1
```
- `yield`: return 대신 사용하여 값을 하나씩 반환
- 지연 평가(Lazy Evaluation): 필요할 때만 다음 값을 계산하므로 메모리 절약
- 상태 유지: 함수가 호출될 때마다 마지막 yield 위치부터 재개

#### pandas read_csv 이터레이터
```python
pd.read_csv('data.csv', chunksize=1000)
```
- `chunksize` 인수로 파일을 청크 단위로 읽기
- 특정 지표 분석, 함수로 일반화하여 재사용 가능

---

### datacamp (datacamp-03 — Chapter 3)

#### 사례 연구 개요
- 세계은행 세계 개발 지표(World Development Indicators) 데이터셋
- 217개 세계 경제에 대한 1960~2015년 데이터
- 수백 가지 지표: 인구, 전력 소비, CO₂ 배출량, 문해율, 실업률, 사망률 등

#### zip() 활용
- 두 리스트를 묶어 zip 객체 생성. `list(zip(...))` 으로 튜플의 리스트 변환

#### 함수 작성 패턴
- `def`, docstring, `return` 으로 구성
- 반복적인 작업을 함수로 작성해 재사용성 높임

#### 제너레이터로 스트리밍 데이터 처리
- 제너레이터 함수로 파일을 한 줄씩 읽는 방식 구현
- 파일에 새 줄이 계속 추가되는 스트리밍 상황에서도 처리 가능
- `pd.read_csv()` + `chunksize`: 청크 단위로 처리 후 결과 집계
  - 특정 국가의 특정 지표를 선택해 연도별 데이터 분석
  - 함수로 일반화하면 다른 국가/지표에도 쉽게 재사용 가능
