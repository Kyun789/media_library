"""media_library — 도서·영화 컬렉션 관리 패키지.

주요 클래스를 ``from media_library import Library, Book, Movie`` 형태로 바로 쓸 수
있게 노출한다. (feature/extras 브랜치에서는 ExtendedLibrary도 노출한다.)
"""

from .core import Media
from .models import Book, Movie
from .library import Library
from .extras import ExtendedLibrary

__all__ = ["Media", "Book", "Movie", "Library", "ExtendedLibrary"]
