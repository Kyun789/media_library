# 02_python_intermediate

중급 Python 강의 자료 정리.  
PPT: Python_중급_1-3 ~ 3-3  
datacamp: datacamp-02

---

## Chapter 1 — 내장 함수, 모듈, 패키지

### PPT

#### 이미 알고 있는 함수들
- `print()`: 출력, `type()`: 데이터 타입 확인, `range()`: 반복에 사용
- 이들은 Python의 내장 함수(built-in function)

#### 내장 함수 (Built-in Functions)
- 더 적은 코드로 기능을 구현할 수 있도록 도움
- `max()`: 최댓값 반환
- `min()`: 최솟값 반환
- `sum()`: 합계 계산
- `round()`: 반올림
- `len()`: 길이(개수) 반환
- `sorted()`: 정렬된 리스트 반환

#### max()와 min()
```python
preparation_times = [19.23, 15.67, 48.57, 23.45, 12.06, 34.56, 45.67]
print(max(preparation_times))   # → 48.57
print(min(preparation_times))   # → 12.06
```
- 리스트, 튜플 등 반복 가능한(iterable) 객체에서 최댓값/최솟값 반환

#### sum()과 round()
```python
print(sum(preparation_times))       # → 199.21
total_time = sum(preparation_times)
print(round(total_time, 1))         # → 199.2
```
- `round(숫자, 자릿수)` — 두 번째 인자로 소수점 이하 자릿수 지정

#### len()
```python
print(len(preparation_times))   # → 7
print(sum(preparation_times) / len(preparation_times))  # → 28.46 (평균)
print(len("Burger Hub"))  # → 10 (공백 포함)
```

#### sorted()
```python
print(sorted(preparation_times))   # → [12.06, 15.67, ...]
print(sorted("George"))  # → ['G','e','e','g','o','r']
```
- 원본을 변경하지 않고 새로운 정렬된 리스트를 반환
- 문자열의 경우 각 문자를 개별 요소로 분리하여 정렬

#### 모듈 (Modules)
- 함수와 속성을 담고 있는 Python 스크립트(.py 파일)
- 다른 모듈을 포함할 수 있음. Python에는 약 200개의 내장 모듈 존재
- 이미 존재하는 코드를 재작성할 필요 없음

#### 모듈 사용: import와 os
```python
import os
print(type(os))      # → <class 'module'>
print(os.getcwd())   # 현재 작업 디렉토리
os.chdir("/home/courses")  # 디렉토리 변경
print(os.environ)   # 환경 변수 딕셔너리 (속성, 괄호 없음)
```
- 함수는 작업을 수행하고 괄호() 사용. 속성은 값을 반환하며 괄호 사용 안 함

#### string 모듈
```python
import string
print(string.ascii_lowercase)  # → abcdefghijklmnopqrstuvwxyz
print(string.digits)           # → 0123456789
print(string.punctuation)      # → !"#$%&'()*+,...
```
- 비밀번호에 특수문자가 포함되어 있는지 확인할 때 유용

#### 패키지 (Packages)
- 여러 모듈의 모음 = 패키지 (라이브러리라고도 함)
- 누구나 공개적으로 사용 가능하고 무료. PyPI(pypi.org)에서 다운로드
- `$ python3 -m pip install <패키지_이름>`
- 설치 후 모듈처럼 import하여 사용

#### pandas 패키지
```python
import pandas as pd

sales = {"user_id": ["KM37","PR19","YU88"], "order_value": [197.75, 208.21, 134.99]}
sales_df = pd.DataFrame(sales)
print(sales_df.head())   # .head()는 메서드

sales_df = pd.read_csv("sales.csv")
```

#### 함수 vs 메서드
- 함수(Function): 독립적으로 호출 가능. `print(sum([1, 2, 3, 4, 5]))`
- 메서드(Method): 특정 데이터 타입에 종속된 함수. `sales_df.head()`
- 함수: `function(data)` | 메서드: `data.method()`

---

### datacamp (datacamp-02 — Chapter 1)

#### 내장 함수
- 개발자가 더 적은 코드로 기능을 구현할 수 있게 도움. 재사용 가능하고 간결하며 오류 가능성이 낮음
- `max()`, `min()`: 리스트 등 이터러블에서 최댓/최솟값 반환
- `sum()`: 전체 합계 계산
- `round(value, ndigits)`: ndigits 소수점 자리까지 반올림
- `len()`: 요소 개수 또는 문자 수 반환. 문자열에서는 공백 포함
- `sorted()`: 오름차순 정렬된 새 리스트 반환. 문자열도 가능

#### 모듈
- Python 파일(`.py`)에 담긴 재사용 가능한 코드. 함수와 속성(attribute) 포함
- `import module_name` 으로 가져옴. `help(module)` 또는 공식 문서로 내용 확인
- `os` 모듈: `os.getcwd()` — 현재 작업 디렉토리, `os.chdir(path)` — 디렉토리 변경, `os.environ` — 환경 변수(속성, 괄호 없음)
- `string` 모듈: `string.ascii_lowercase`, `string.digits`, `string.punctuation` — 텍스트 검증에 유용

#### 패키지
- 모듈의 모음. PyPI에서 무료로 다운로드 가능
- 설치: `python3 -m pip install package_name`
- 가져오기: `import pandas as pd` (별칭 사용이 관례)
- `pd.DataFrame(dict)`: 딕셔너리로 표 형태 데이터 생성
- `pd.read_csv("file.csv")`: CSV 파일 읽기
- `.head()`: 상위 5개 행 표시 (DataFrame 메서드)
- `.info()`: 데이터 개수, 열 타입, 메모리 사용량 등 개요

#### 함수 vs 메서드
- 함수: 독립적으로 호출. `sum()`, `pd.DataFrame()` 등
- 메서드: 특정 데이터 타입에 속한 함수. `.head()` — DataFrame에만 동작

---

## Chapter 2 — 사용자 정의 함수

### PPT

#### 왜 사용자 정의 함수를 만들까?
- DRY 원칙(Don't Repeat Yourself): 같은 코드를 반복 작성하지 말고, 함수로 만들어 재사용
- 코드 줄 수 감소, 코드 복잡도 감소, 자주 사용하는 코드 효율화

#### 사용자 정의 함수 만들기
```python
def average(values):
    # 평균 계산
    average_value = sum(values) / len(values)
    # 결과 반올림
    rounded_average = round(average_value, 2)
    # 결과 반환
    return rounded_average
```
- `def`: 함수 정의 키워드
- `average`: 함수 이름
- `values`: 매개변수(인자)
- `return`: 결과값 반환

#### 함수 호출
```python
print(average(preparation_times))         # 바로 출력
average_time = average(preparation_times)  # 변수에 저장
```
- 함수 내부 변수의 범위(Scope): 함수 안에서 만든 변수는 함수 내부에서만 접근 가능

#### 인자의 종류
- 위치 인자(Positional): 순서대로 전달. `round(3.1415926535, 2)`
- 키워드 인자(Keyword): 이름을 지정하여 전달. 순서 무관
  ```python
  round(number=3.14159, ndigits=2)
  ```

#### 기본 인자 (Default Arguments)
```python
def average(values, rounded=False):
    if rounded == True:
        average_value = sum(values) / len(values)
        return round(average_value, 2)
    else:
        average_value = sum(values) / len(values)
        return average_value

average(preparation_times)              # 기본값 사용 (반올림 안 함) → 28.4585714
average(preparation_times, rounded=True)  # 반올림 활성화 → 28.46
```

#### Docstring (문서화 문자열)
- 함수의 기능을 설명하는 문자열. `help(함수이름)` 또는 `함수이름.__doc__`로 접근
```python
def average(values):
    """
    시퀀스의 평균을 구하고 소수점 둘째 자리로 반올림합니다.

    Args:
        values (list): 숫자 값의 리스트

    Returns:
        rounded_average (float): 반올림된 평균값
    """
```

#### 가변 인자 (*args, **kwargs)
- `*args` (가변 위치 인자): 여러 개의 위치 인자를 하나의 튜플로 묶어 전달
  ```python
  def average(*args):
      ...
  average(15, 29, 4, 13, 11, 8)  # → 13.33
  ```
- `**kwargs` (가변 키워드 인자): 여러 개의 키워드 인자를 하나의 딕셔너리로 묶어 전달
  ```python
  def average(**kwargs):
      ...
  average(a=15, b=29, c=4)  # → 16.0
  ```

---

### datacamp (datacamp-02 — Chapter 2)

#### 언제 사용자 정의 함수를 만들까?
- DRY(Don't Repeat Yourself) 원칙: 같은 코드를 여러 번 작성하거나, 복잡한 문법을 반복하거나, 같은 작업을 자주 수행할 때
- 내장 함수나 패키지가 필요한 기능을 제공하지 않을 때

#### 함수 정의
- `def 함수명(인자):` 로 시작. 이름은 설명적이면서 간결하게
- `return 값`: 함수의 출력 값 지정
- 함수 내부에서 만든 변수는 함수 밖에서 자동으로 존재하지 않음
- 함수를 변수에 할당: `result = average(times)` → 결과 저장

#### 인자 종류
- 위치 인자: 순서대로 제공. `round(3.1415926535, 2)`
- 키워드 인자: 이름=값 형태로 제공. 순서 무관. `round(number=3.14159, ndigits=2)`
- `help(round)` 로 인자 이름 확인 가능

#### 기본 인자 (Default Arguments)
- 인자에 기본값 지정: `def func(arg=default_value):`
- 기본값 있는 인자는 생략 가능. 생략 시 기본값 사용
- `ndigits=None` → None은 "값 없음"을 의미

#### Docstring
- 함수 사용법을 설명하는 문자열. `help()`로 표시됨
- 삼중 따옴표로 정의: `"""설명"""`
- 한 줄 docstring: 간단한 설명
- 여러 줄 docstring: 요약 → 빈 줄 → Args: → Returns:
- `함수명.__doc__` 으로 docstring만 접근 가능
- `함수명.__doc__ = "새 설명"` 으로 수정 가능

#### 가변 인자
- `*args`: 임의 개수의 위치 인자 허용. 함수 내부에서 튜플로 취급
- `**kwargs`: 임의 개수의 키워드 인자 허용. 함수 내부에서 딕셔너리로 취급
- `**dict`처럼 딕셔너리 앞에 `**` 사용 시 딕셔너리를 kwargs로 전달 가능

---

## Chapter 3 — 람다 함수와 에러 처리

### PPT

#### 람다(Lambda) 함수
- 이름 없이 정의되는 익명 함수. `lambda` 키워드 사용
- 단일 표현식으로 구성. `return` 불필요 (표현식 결과가 자동 반환)
- `lambda arguments : expression`

#### 람다 함수 생성 및 호출
```python
# 람다 함수로 평균 계산 (바로 호출)
print((lambda x: sum(x) / len(x))([3, 6, 9]))  # → 6.0

# 변수에 저장하여 사용
average = lambda x: sum(x) / len(x)
print(average([3, 6, 9]))  # → 6.0

# 여러 매개변수 사용
power = lambda x, y: x ** y
print(power(2, 3))  # → 8
```

#### 람다 함수와 이터러블
- `map()` 함수: 이터러블의 모든 요소에 함수를 적용
```python
names = ["john", "sally", "leah"]
capitalize = map(lambda x: x.capitalize(), names)
print(list(capitalize))  # → ['John', 'Sally', 'Leah']
```

#### 일반 함수 vs 람다 함수
- 람다: 간단한 작업, 1회성 사용, 짧은 코드
- 일반 함수: 복잡한 로직, 여러 번 재사용, docstring 필요 시

#### 에러(Error)란?
- 파이썬의 규칙을 위반하는 코드. 에러 = 예외(Exception)
- 프로그램을 즉시 종료시킴
- 예외 계층 구조: `BaseException` → `Exception` → `TypeError`, `ValueError`, `KeyError`, `IndexError`, `NameError` 등

#### 주요 에러 유형
- `TypeError`: 호환되지 않는 데이터 타입 사용 시 (`"Hello" + 5`)
- `ValueError`: 허용 범위를 벗어나는 값 사용 시 (`float("Hello")`)

#### 트레이스백(Traceback) 읽기
- 트레이스백 = 에러가 발생한 위치와 원인을 알려주는 보고서
- 1) 추적 시작점: 가장 최근 호출이 마지막에 표시
- 2) 에러 위치: 파일명, 줄 번호, 문제 코드 표시
- 3) 에러 메시지: 에러 유형과 구체적인 원인 설명
- 핵심: 자신이 작성한 코드 부분과 마지막 에러 메시지에 집중

#### try-except 구문
```python
def average(values):
    try:
        # 에러가 발생할 수 있는 코드
        average_value = sum(values) / len(values)
        return average_value
    except:
        # 에러 발생 시 실행할 코드
        print("average()는 리스트 또는 집합을 인자로 받습니다.")
```
- try-except 사용 시: 에러가 발생해도 프로그램이 계속 실행됨

#### raise 구문
```python
def average(values):
    if type(values) in (list, set):
        average_value = sum(values) / len(values)
        return average_value
    else:
        raise TypeError("average()는 리스트 또는 집합만 허용합니다.")
```
- raise 사용 시: 의도적으로 에러를 발생시켜 후속 코드 실행 중단

#### try-except vs raise
- `try-except`: 에러를 방지하고 후속 코드를 계속 실행
- `raise`: 에러를 발생시켜 후속 코드 실행을 중단

---

### datacamp (datacamp-02 — Chapter 3)

#### 람다 함수
- 이름이 필요 없는 익명 함수. `lambda` 키워드 사용
- `lambda x: sum(x) / len(x)` — x는 인자, 뒤는 표현식(함수 본문). return 불필요
- 변수에 저장해 재사용 가능: `average = lambda x: sum(x) / len(x)`
- 여러 인자: `power = lambda x, y: x ** y`
- `map(lambda_func, iterable)`: 이터러블의 모든 요소에 함수 적용. `list()` 로 변환 필요
- 단순하거나 1회성 작업에 사용. 복잡한 로직에는 일반 함수 권장

#### 에러
- 에러 = 예외(Exception). 규칙 위반 코드 실행 시 프로그램 종료
- `TypeError`: 데이터 타입 불일치. `"Hello" + 5`
- `ValueError`: 값이 허용 범위 밖. `float("Hello")`
- 트레이스백(Traceback): 에러 위치와 종류를 알려주는 보고서
  - 패키지 사용 시 길어질 수 있음. 자신의 코드 부분과 마지막 에러 메시지에 집중

#### 에러 처리
- `try-except`: 에러 발생 시 대체 코드 실행. 프로그램이 종료되지 않음. 비순차적 코드에 유용
- `raise`: 의도적으로 에러 발생. 잘못된 사용 방지. 후속 코드 실행 중단
- `raise TypeError("커스텀 메시지")`: 에러 타입과 커스텀 메시지로 디버깅 용이
- 설계적 사고: 함수가 어떻게 잘못 사용될 수 있는지 미리 생각하고 에러 처리 추가
