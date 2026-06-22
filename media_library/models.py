"""자식 클래스 ``Book``, ``Movie`` 정의.

둘 다 ``Media`` 를 상속하며, ``super()`` 로 공통 속성을 초기화하고 고유 속성만
추가한다. 소비 상태는 부모의 ``_set_consumed``/``_consumed`` 를 그대로 쓰되,
바깥에는 도메인 용어(``is_read``/``is_watched``)로 노출한다.
"""

from .core import Media
from .utils import render_stars


class Book(Media):
    """도서. ``Media`` 에 저자/페이지 수를 더한다.

    :ivar author: 저자명.
    :ivar pages: 페이지 수(정수).
    """

    def __init__(self, title, year, genre, author, pages, rating=0):
        """공통 속성은 부모에 위임하고 도서 고유 속성을 추가한다.

        :param title: 제목.
        :param year: 출간 연도.
        :param genre: 장르.
        :param author: 저자명.
        :param pages: 페이지 수.
        :param rating: 초기 평점(기본 0 = 미평가).
        """
        super().__init__(title, year, genre, rating)
        self.author = author
        self.pages = pages

    def mark_read(self):
        """도서를 '읽음'으로 표시한다(부모의 공유 헬퍼 호출).

        :return: None.
        """
        self._set_consumed(True)

    @property
    def is_read(self):
        """읽음 여부.

        :return: 읽었으면 True, 아니면 False.
        """
        return self._consumed

    def summary(self):
        """도서용 한 줄 표현으로 오버라이드한다.

        :return: "제목 by 저자, 페이지p 별점" 형식의 문자열.

        >>> b = Book("Dune", 1965, "SF", author="Herbert", pages=412)
        >>> b.set_rating(4.5)
        >>> b.summary()
        'Dune by Herbert, 412p ★★★★☆'
        """
        return "{} by {}, {}p {}".format(
            self.title, self.author, self.pages, render_stars(self.rating)
        ).rstrip()

    def to_dict(self):
        """부모 dict에 도서 고유 필드를 더한다(DRY, super 재사용).

        :return: 직렬화용 dict("type": "book" 포함).
        """
        data = super().to_dict()
        data["author"] = self.author
        data["pages"] = self.pages
        data["type"] = "book"
        return data


class Movie(Media):
    """영화. ``Media`` 에 감독/상영시간을 더한다.

    :ivar director: 감독명.
    :ivar runtime: 상영시간(분).
    """

    def __init__(self, title, year, genre, director, runtime, rating=0):
        """공통 속성은 부모에 위임하고 영화 고유 속성을 추가한다.

        :param title: 제목.
        :param year: 개봉 연도.
        :param genre: 장르.
        :param director: 감독명.
        :param runtime: 상영시간(분).
        :param rating: 초기 평점(기본 0 = 미평가).
        """
        super().__init__(title, year, genre, rating)
        self.director = director
        self.runtime = runtime

    def mark_watched(self):
        """영화를 '시청 완료'로 표시한다(부모의 공유 헬퍼 호출).

        :return: None.
        """
        self._set_consumed(True)

    @property
    def is_watched(self):
        """시청 여부.

        :return: 시청했으면 True, 아니면 False.
        """
        return self._consumed

    def summary(self):
        """영화용 한 줄 표현으로 오버라이드한다.

        :return: "제목 dir. 감독, 상영시간min 별점" 형식의 문자열.
        """
        return "{} dir. {}, {}min {}".format(
            self.title, self.director, self.runtime, render_stars(self.rating)
        ).rstrip()

    def to_dict(self):
        """부모 dict에 영화 고유 필드를 더한다(DRY, super 재사용).

        :return: 직렬화용 dict("type": "movie" 포함).
        """
        data = super().to_dict()
        data["director"] = self.director
        data["runtime"] = self.runtime
        data["type"] = "movie"
        return data
