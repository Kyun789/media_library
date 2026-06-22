"""media_library — 도서·영화 컬렉션 관리 패키지.

주요 클래스를 ``from media_library import Book`` 형태로 바로 쓸 수 있게 노출한다.
(Library는 해당 모듈 구현 후 추가한다.)
"""

from .core import Media
from .models import Book, Movie

__all__ = ["Media", "Book", "Movie"]
