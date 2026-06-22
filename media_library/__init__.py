"""media_library — 도서·영화 컬렉션 관리 패키지.

주요 클래스를 ``from media_library import Media`` 형태로 바로 쓸 수 있게 노출한다.
(Book/Movie/Library는 해당 모듈 구현 후 순차적으로 추가한다.)
"""

from .core import Media

__all__ = ["Media"]
