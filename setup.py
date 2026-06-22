"""media_library 패키지 설치 설정(pip install . 진입점)."""

from setuptools import setup, find_packages

setup(
    name="media_library",
    version="0.1.0",
    description="도서·영화 컬렉션 관리 패키지 "
                "(Media 부모에서 Book/Movie 상속)",
    # TODO: 제출 전 본인 학번_이름으로 수정할 것 (PDF §4.1 author 메타데이터).
    author="<학번_이름>",
    # tests 패키지는 배포에서 제외한다.
    packages=find_packages(exclude=["tests", "tests.*"]),
    python_requires=">=3.8",
    # 런타임 의존성 없음 — 표준 라이브러리(json 등)만 사용한다.
    install_requires=[],
)
