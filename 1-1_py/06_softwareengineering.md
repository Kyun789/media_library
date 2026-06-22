# 06_softwareengineering

소프트웨어 공학 강의 자료 정리.  
PPT: 01se ~ 04se  
datacamp: datacamp-08

---

## Chapter 1 — 소프트웨어 공학 개요 / 모듈성 / 문서화 / 테스트

### PPT

#### 데이터 과학이란 무엇인가?
- 세 가지 핵심 역량이 만나는 지점
  - 수학·통계·알고리즘: 문제를 풀어내는 이론적 기반
  - 소프트웨어 공학: 코드를 견고하게 만드는 기술
  - 의사소통: 분석 결과를 전달하는 능력

#### 소프트웨어 공학의 4가지 핵심 개념
- 모듈성(Modularity): 코드를 재사용 가능한 단위로 분리하여 작성
- 문서화(Documentation): 다른 사람과 미래의 나를 위해 설명을 남김
- 테스트(Testing): 코드가 의도대로 동작하는지 자동으로 검증
- 버전 관리(Version Control): Git으로 변경 이력을 추적하고 협업을 가능하게 함

#### 모듈성의 이점
- 가독성 향상: 함수와 모듈로 나뉜 코드는 읽기 쉽고 이해하기 빠름
- 유지보수 용이: 한 곳만 수정하면 전체에 반영되어 버그 수정이 쉬워짐
- 한 번만 풀면 끝: 동일한 문제를 매번 다시 풀 필요 없음

#### Python에서의 모듈성
- 패키지(Package): 관련된 코드의 묶음. 예) pandas, numpy
- 클래스(Class): 데이터와 동작을 함께 묶은 객체 설계도
- 메서드(Method): 클래스 안에서 동작을 수행하는 함수

```python
import pandas as pd

data = {'x': [1, 2, 3, 4], 'y': [20.1, 62.5, 34.8, 42.7]}
df = pd.DataFrame(data)
df.plot('x', 'y')
```

#### 문서화의 이점
- 사용자에게 사용법을 안내: 프로젝트를 처음 보는 사람도 혼자 따라 해볼 수 있음
- 동료의 혼란을 예방: 팀원이 함수의 의도를 다르게 해석할 여지를 없앰
- 미래의 나를 구원: 6개월 뒤의 내가 코드를 다시 읽을 때 시간을 아낄 수 있음

#### 자동화 테스트의 이점
- 수동 테스트보다 빠름: 버튼 한 번이면 수백 개의 검사를 자동으로 실행
- 버그를 더 많이 찾음: 사람이 놓치기 쉬운 경계 조건도 빠짐없이 검증
- 언제 어디서나 실행: 코드를 수정할 때마다 즉시 모든 기능을 다시 점검
- `pytest`: Python의 대표적인 자동화 테스트 도구

#### Python 패키지와 PyPI
- PyPI (Python Package Index): 누구나 무료로 사용할 수 있는 Python 패키지가 모여 있는 공식 저장소 (pypi.org)
- 60만+ 공개 패키지, 1억+ 월간 다운로드, 무료 오픈소스
- numpy, pandas, scikit-learn, matplotlib, requests 등 모두 PyPI에서

#### pip — 패키지 설치 도구
```bash
pip install numpy
# Collecting numpy
# Successfully installed numpy-1.26.4
```
- `pip install 패키지명` → PyPI에서 다운로드 → `import`로 바로 사용

#### help()로 문서 읽기
```python
import numpy as np
help(np.busday_count)
# busday_count(begindates, enddates)
# Counts the number of valid days between begindates and enddates...
```
- 함수에 사용: 인자와 반환값 설명
- 모듈에 사용: 전체 기능 개요
- 타입에 사용: 클래스 동작 방식

#### 코딩 컨벤션과 PEP 8
- 컨벤션: 팀이 함께 작업할 때 따르는 "코드를 쓰는 방식의 약속"
- PEP 8 (Python Enhancement Proposal #8): Python 코드 스타일에 관한 공식 가이드
- "코드는 작성되는 것보다 훨씬 더 자주 읽힙니다" — PEP 8

#### PEP 8 위반 예시 vs 준수 예시
```python
# ✗ BAD
#define our data
my_dict ={'a' : 10,'b': 3,'c' :  4}
import numpy as np
def DictToArray(d):
    """Convert dictionary values to array"""
    x=np.array(d.values())
    return x

# ✓ GOOD
# Import needed package
import numpy as np

# Define our data
my_dict = {'a': 10, 'b': 3, 'c': 4}

# Helper function
def dict_to_array(d):
    """Convert dictionary values to numpy array"""
    x = np.array(d.values())
    return x
```
- 개선된 점: 주석에 `#` 다음 한 칸 공백, `=` 주위 일관된 한 칸 공백, 4칸 들여쓰기, 함수 이름은 snake_case, import는 파일 맨 위에, 함수 위·아래 2줄 공백

#### PEP 8 자동 검사 도구: pycodestyle
```bash
pip install pycodestyle
pycodestyle my_script.py
# dict_to_array.py:5:9: E203 whitespace before ':'
# dict_to_array.py:9:1: E402 module level import not at top
```
- 출력 형식: `[파일]:[줄]:[열]: [에러코드] [설명]`

---

### datacamp (datacamp-08 — Chapter 1)

#### 왜 소프트웨어 공학인가?
- 데이터 과학자는 수학/통계에서 시작하지만 코딩 자체도 중요한 기술
- 많은 데이터 과학자가 독학 프로그래머로 코딩을 목표를 위한 수단으로만 봄
- 소프트웨어 공학은 학습하고 실천해야 할 가치 있는 기술
- 핵심 개념: 모듈성(Modularity), 문서화(Documentation), 테스트(Testing), 버전 관리(Version Control)

#### 모듈성의 이점
- 비모듈적 코드: 길고 복잡하고 읽기 어려운 스크립트와 함수
- 모듈적 코드: 짧은 기능 단위로 나누어 더 읽기 쉽고, 버그 수정이 쉬움
- 이전 프로젝트에서 해결한 문제를 다시 풀 필요 없이 코드 재사용

#### 패키지와 PyPI
- PyPI를 통해 모듈성의 혜택을 누림. 이미 해결된 문제를 재작성할 필요 없음
- `pip install numpy` — pip는 패키지를 설치하고 의존성도 함께 설치
- `help(np.busday_count)`: 함수 사용법, 파라미터, 출력, 예제를 포함한 문서 출력
- `help(np)`, `help(2)` 등 어떤 Python 객체에도 `help()` 사용 가능

#### PEP 8 컨벤션
- Python의 공식 코드 스타일 가이드 (Python Enhancement Protocol 8)
- "코드는 작성보다 훨씬 더 자주 읽힘" — 가독성이 핵심
- PEP 8 위반: 일관성 없는 공백/들여쓰기, 잘못된 임포트 위치, 잘못된 함수 이름 규칙
- 준수 후: 동일한 기능이지만 훨씬 읽기 쉬운 코드
- `pycodestyle` 패키지: 코드를 자동으로 검사. 파일명, 줄 번호, 열 번호, 위반 설명 출력

---

## Chapter 2 — Python 패키지 작성하기

### PPT

#### 패키지(Package)란 무엇인가?
- 관련된 Python 코드(모듈)들을 하나의 폴더로 묶은 것
- 여러 사람과 코드를 공유하고, 재사용하기 쉽도록 만들어 줌
- 코드 정리, 재사용, 다른 프로젝트에서 `import` 가능

#### 기본 패키지 구조
```
my_package/
    __init__.py    # Python에게 이 디렉토리가 패키지임을 알림
    utils.py       # 서브모듈 (기능 추가)
setup.py           # 설치 방법 정의
requirements.txt   # 의존성 목록
```

#### __init__.py의 역할
- Python에게 해당 디렉토리가 패키지임을 알림
- 패키지의 핵심 기능을 임포트해 쉽게 접근할 수 있게 함
- 상대 임포트 사용: `from .utils import we_need_to_talk`

```python
# __init__.py
from .utils import we_need_to_talk

# 사용자 코드
import my_package
my_package.we_need_to_talk("yes")  # utils 없이 바로 접근 가능
```

#### 서브모듈 추가
```python
# utils.py
def we_need_to_talk(s):
    if s == "yes":
        print("Let's talk!")
    else:
        print("Maybe later.")

# 서브모듈 직접 접근
import my_package
my_package.utils.we_need_to_talk("yes")
```

#### 서브패키지
- 패키지 안에 또 다른 패키지를 만들 수 있음 (서브패키지)
- 서브패키지도 동일하게 `__init__.py` 포함

#### requirements.txt
```
matplotlib        # 버전 미지정
numpy==1.19.5     # 특정 버전
pandas>=1.0.0     # 최소 버전
```
- 패키지를 올바르게 사용하는 데 필요한 환경을 재현하는 방법
- `pip install -r requirements.txt`로 모든 패키지 설치

#### setup.py
```python
from setuptools import setup

setup(
    name='my_package',
    version='0.0.1',
    description='My first Python package',
    author='my_name',
    packages=['my_package'],
    install_requires=['matplotlib', 'numpy==1.19.5', 'pandas>=1.0.0']
)
```
- pip에게 패키지를 어떻게 설치할지 알려주는 파일
- `packages`: 모든 `__init__.py`의 위치 목록
- `install_requires`: 의존성 목록

#### 패키지 설치
```bash
pip install .   # setup.py가 있는 디렉토리 안에서 실행
```

---

### datacamp (datacamp-08 — Chapter 2)

#### 패키지 구조
- 최소한: 디렉토리(이름 = 패키지명) + `__init__.py` 파일
- PEP 8: 패키지명은 짧고 전체 소문자. 가독성 향상 시에만 밑줄 허용
- `__init__.py`: Python에게 디렉토리가 패키지임을 알림. Python 3.3+ 에서는 없어도 임포트 가능하지만 이 구조를 따라야 함

#### 기능 추가
- `utils.py` 같은 서브모듈에 함수 정의. 파일명도 소문자+밑줄 규칙
- `package.submodule.function()` 형태로 접근 가능
- `__init__.py`에서 임포트하면 더 짧은 경로로 접근 가능: `package.function()`
- 상대 임포트(`from .utils import func`)는 Python 3에서 필수

#### 패키지 이식성
- `requirements.txt`: 환경 재현용. `pip install -r requirements.txt`
- `setup.py`: pip 설치 설정. `name`, `version`, `packages`, `install_requires`
- `install_requires`와 `requirements.txt`의 차이: 설치 출처 지정 여부
- `pip install .`: setup.py 기반으로 패키지 설치. 환경 어디서든 `import` 가능

---

## Chapter 3 — 클래스와 OOP (객체 지향 프로그래밍)

### PPT

#### 객체 지향 프로그래밍 (OOP)
- 클래스(Class): 데이터와 동작을 함께 묶은 객체 설계도
- OOP = 모듈 코드를 작성하는 훌륭한 방법. 이해하고 확장하기 쉬운 코드

#### 클래스의 기본 구조
```python
class Document:
    """A class for text analysis."""

    def __init__(self, text):
        self.text = text
        self.tokens = self._tokenize()

    def _tokenize(self):
        """내부 전용 메서드 — 앞에 _ 사용"""
        return text_to_tokens(self.text)
```
- PEP 8: 클래스 이름은 CamelCase(PascalCase). 밑줄 사용 안 함
- `__init__`: 인스턴스 생성 시 자동으로 호출되는 초기화 메서드
- `self`: 클래스 인스턴스 자신을 참조. 인스턴스 메서드의 첫 번째 인자로 항상 포함
- 비공개 메서드(Non-public): 이름 앞에 `_` 붙임. 내부 전용임을 표시

#### 클래스 사용
```python
my_instance = Document("Hello world this is a test")
my_instance.text      # 텍스트 접근
my_instance.tokens    # 토큰 접근
```
- 클래스를 함수처럼 호출하면 인스턴스 생성
- `self` 는 사용자가 직접 전달하지 않아도 자동으로 처리됨

#### __init__.py에 클래스 추가
```python
# __init__.py
from .Document import Document  # 상대 임포트

# 사용자 코드
import my_package
doc = my_package.Document("text here")
```

#### DRY 원칙과 상속 (Inheritance)
- DRY = Don't Repeat Yourself: 코드 중복 방지
- 복사-붙여넣기는 DRY 위반. 버그 수정 시 모든 복사본을 수정해야 함
- 상속(Inheritance): 부모 클래스의 기능을 자식 클래스가 물려받음

```python
class SocialMedia(Document):
    """Document 클래스를 상속한 소셜미디어 특화 클래스."""

    def __init__(self, text):
        Document.__init__(self, text)  # 부모 클래스 __init__ 호출
        self.hashtags = self._find_hashtags()

    def _find_hashtags(self):
        ...
```
- 자식 클래스는 부모의 모든 메서드와 속성을 물려받음
- 부모 클래스를 건드리지 않고 추가 기능 구현 가능

#### super() 사용
```python
class ChildClass(ParentClass):
    def __init__(self, value):
        super().__init__(value)  # super()로 부모 __init__ 호출
        self.child_attr = "child"
```
- `super()`는 부모 클래스를 참조하는 더 유지보수하기 좋은 방법
- 다중 상속에서 특히 유용

#### 다단계 상속 (Multilevel Inheritance)
```python
class Tweet(SocialMedia):
    def __init__(self, text):
        SocialMedia.__init__(self, text)  # or super().__init__(text)
        self.retweet_count = 0
```
- Document → SocialMedia → Tweet 로 계층 구조 형성
- 각 단계의 기능을 모두 물려받음
- `help(instance)`: 공개 메서드만 표시
- `dir(instance)`: 더 광범위한 속성과 메서드 목록 표시

---

### datacamp (datacamp-08 — Chapter 3)

#### OOP와 클래스
- 클래스 정의: `class ClassName:` + PascalCase 이름 + `__init__` 메서드
- `__init__`: 인스턴스 생성 시 자동 실행. 첫 인자는 항상 `self`
- `self`: 클래스 인스턴스에 대한 참조. 메서드 내에서 속성 접근/정의에 사용
- 관례적으로 `self` 사용. 다른 이름 가능하지만 PEP 8에서 강하게 권장
- 인스턴스 생성: `instance = MyClass(value)`. `self`는 자동으로 전달
- 속성 접근: `instance.attribute`

#### 클래스 확장
- `__init__` 에 더 많은 속성과 메서드 추가 가능
- 비공개 메서드(non-public): 이름 앞에 `_` 붙임. 사용자가 직접 호출하지 않아야 함을 표시
  - 문서나 인터페이스 보장 없음. 패키지 업데이트 시 변경 가능
- 복잡한 기능을 __init__에서 자동으로 호출하도록 구조화 가능

#### DRY 원칙과 상속
- DRY: 코드 복사-붙여넣기 지양. 버그 수정 시 한 곳만 수정하면 됨
- 상속: 기존 클래스의 기능을 물려받아 확장. `class Child(Parent):`
- `Parent.__init__(self, ...)` 호출로 부모 클래스 초기화
- 자식 클래스는 부모의 모든 메서드와 속성을 자동으로 가짐
- 추가적인 속성과 메서드는 자식 클래스에만 정의

#### 다단계 상속과 super()
- Grandchild → Child → Parent 구조로 기능 축적
- `super()`: 부모 클래스를 참조하는 더 유지보수하기 좋은 방법
- `help(instance)`: 공개 메서드만 표시
- `dir(instance)`: 내부 메서드 포함 광범위한 목록. 콘솔에서 대화형으로 사용 권장

---

## Chapter 4 — 문서화와 테스트

### PPT

#### 문서화 (Documentation)
- 주석(Comment): `#` 기호로 시작. 코드 내에 인라인으로 설명 추가
- Docstring: 삼중 따옴표 `"""텍스트"""` 사용. 함수, 클래스, 스크립트 문서화

#### 문서화와 테스팅 도구
```bash
# 자동화 테스트
pytest test_module.py

# 자동 문서 생성 (Sphinx)
# GitHub/GitLab에 호스팅 가능
```

---

### datacamp (datacamp-08 — Chapter 4)

#### 주석 (Comments)
- `#` 기호로 시작. 특정 코드 줄이 무엇을 하는지와 왜 하는지 설명
- 코드와 같은 줄 끝에도 작성 가능
- 사용자는 소스 코드를 보지 않는 한 주석을 보지 못함
- 과도한 주석보다 주석 부족이 더 큰 문제. 의심스러우면 주석 추가 권장
- 좋은 주석: 코드가 *무엇*을 하는지보다 *왜* 하는지 설명

#### Docstrings
- 사용자를 위한 문서. `help()` 함수 호출 시 표시됨
- 삼중 따옴표로 정의. 들여쓰기 필수
- 구조:
  1. 기능 설명 (첫 번째 줄)
  2. `Parameters:` 섹션: `param_name (type): 설명`
  3. `Returns:` 섹션: `return_var (type): 설명`
  4. `Examples:` 섹션: `>>>` 로 호출 예시, 다음 줄에 예상 출력

```python
def square(x):
    """
    Returns the square of a value.

    Parameters:
    x (int or float): A numeric value

    Returns:
    x_squared (int or float): The square of x

    Examples:
    >>> square(2)
    4
    """
    x_squared = x ** 2
    return x_squared
```

#### 가독성 있는 코드 작성
- Zen of Python: `import this` — 파이썬 코딩 철학. "가독성이 중요하다(Readability counts)"
- 서술적 이름(Descriptive naming): 코드가 스스로를 설명하는 "자기 문서화 코드"
  - 예: `is_boiling(temp)` vs `temp_check(x)`
  - 단, 너무 길면 가독성 저하. 균형 필요
- 단순하게 유지(Keep it simple): 큰 함수는 작은 단위로 분해
  - 경고 신호: 함수가 화면에 다 안 보임, 여러 프로세스가 함께 있음, 주석을 "섹션 헤더"로 사용
  - 함수는 하나의 일만 수행하도록 설계

#### doctest
```python
import doctest
doctest.testmod()  # 모듈의 모든 docstring 예제를 테스트
```
- docstring에 작성한 `>>>` 예제를 자동으로 실행하고 검증
- 테스트 통과 시 출력 없음. 실패 시 어느 예제가 어떻게 실패했는지 표시
- 소규모 테스트에 적합. 큰 반환값(예: DataFrame) 포함 시 불편

#### pytest
```bash
# 실행 방법
pytest                     # 모든 테스트 실행
pytest tests/test_doc.py   # 특정 파일 테스트
```

```python
# tests/test_document.py
from my_package import Document

def test_creation():
    """Document 인스턴스 생성 테스트."""
    test_doc = Document("test")
    assert test_doc.text == "test"
    assert test_doc.tokens  # 비어있지 않음

def test_blank_doc():
    """빈 Document 테스트."""
    blank_doc = Document("")
    assert blank_doc.tokens == []
```
- 파일명과 함수명이 `test_`로 시작해야 pytest가 자동 감지
- `assert` 키워드: 조건이 True이면 테스트 통과
- 클래스 객체 두 개를 `==`로 비교하면 안 됨. 속성을 비교해야 함
- 실패 시 정확히 어느 테스트가 어떻게 실패했는지 표시

#### 추가 도구 (심화)
- Sphinx: docstring으로부터 아름다운 HTML 문서 자동 생성. GitHub/GitLab에 무료로 호스팅 가능
- Travis CI: 지속적 통합(Continuous Integration) 도구. 코드 추가 시 자동으로 pytest 실행. 스케줄 빌드로 의존성 업데이트에 의한 버그 자동 감지
- Codecov: 코드의 어느 부분이 테스트되고 있는지 시각화 (테스트 커버리지)
- Code Climate: 코드 가독성 분석. 너무 긴 함수나 복잡한 코드 지적

---

## 부록 — PEP 8 핵심 규칙 요약

### PPT (01se 기준)

#### PEP 8 주요 위반 패턴
- 주석에 공백이 없음: `#define` → `# define`
- `=` 주변 공백이 일관되지 않음
- 들여쓰기 깊이가 제각각 (4칸 스페이스로 통일)
- 함수 이름이 CamelCase → snake_case 권장
- `import`가 파일 중간에 위치 → 파일 맨 위에
- 함수 정의 위·아래 빈 줄 부족 (2줄 권장)

#### pycodestyle 에러 코드 예시
- `E203`: whitespace before ':'
- `E131`: continuation line unaligned
- `E265`: block comment should start with `# `
- `E402`: module level import not at top
- `E302`: expected 2 blank lines, found 0
- `E111`: indentation is not a multiple of four
