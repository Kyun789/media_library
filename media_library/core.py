"""부모 클래스 ``Media`` 정의.

``Media`` 는 도서/영화가 공통으로 갖는 데이터(제목·연도·장르·평점)와 동작을 모은
부모 클래스다. ``Book`` 과 ``Movie`` 가 이를 상속해 고유 속성을 덧붙인다.
"""

from .utils import render_stars

# 평점 상·하한(magic number 상수화). 미평가는 0으로 표현한다.
RATING_MIN = 0.0
RATING_MAX = 5.0


class Media:
    """도서/영화의 공통 부모 클래스.

    :ivar title: 작품 제목.
    :ivar year: 발행/개봉 연도.
    :ivar genre: 장르.
    :ivar rating: 0.0~5.0 평점(소수 첫째 자리까지, 미평가는 0).
    :ivar id: Library가 추가 시 부여하는 정수 ID. 단독 생성 시엔 None.
    """

    def __init__(self, title, year, genre, rating=0):
        """공통 속성을 초기화한다.

        :param title: 작품 제목.
        :param year: 발행/개봉 연도(정수).
        :param genre: 장르 문자열.
        :param rating: 초기 평점(기본 0 = 미평가). 검증을 거쳐 저장된다.
        """
        self.title = title
        self.year = year
        self.genre = genre
        # _consumed: 읽음/시청 여부의 내부 저장. 자식이 도메인 이름으로 감싼다.
        self._consumed = False
        # id는 Library.add()가 부여한다. 단독 생성 단계에선 미할당.
        self.id = None
        # 초기 평점도 동일 규칙으로 검증해 저장한다.
        self.set_rating(rating)

    def set_rating(self, value):
        """평점을 검증 후 설정한다.

        규칙 위반(범위 밖, 소수 둘째 자리 이상)이면 값을 바꾸지 않고 예외를 던진다.
        즉 예외가 나면 ``self.rating`` 은 이전 값을 유지한다.

        :param value: 0.0~5.0, 소수 첫째 자리까지의 숫자.
        :return: None.
        :raises TypeError: 숫자가 아닌 값을 넘긴 경우.
        :raises ValueError: 범위 밖이거나 소수 둘째 자리 이상인 경우.

        >>> m = Media("Dune", 1965, "SF")
        >>> m.set_rating(4.5)
        >>> m.rating
        4.5
        >>> m.set_rating(3.75)
        Traceback (most recent call last):
            ...
        ValueError: rating must have at most one decimal place
        """
        # 검증을 통과한 float만 저장한다(검증 실패 시 예외로 흐름이 끊김).
        self.rating = self._validate_rating(value)

    def to_dict(self):
        """JSON 직렬화용 dict를 반환한다.

        자식 클래스는 ``super().to_dict()`` 결과에 고유 필드를 더한다(DRY).

        :return: 공통 속성을 담은 dict.
        """
        return {
            "id": self.id,
            "title": self.title,
            "year": self.year,
            "genre": self.genre,
            "rating": self.rating,
            "consumed": self._consumed,
        }

    def summary(self):
        """사람이 읽는 한 줄 표현(기본형). 자식이 오버라이드한다.

        :return: "제목 (연도) [장르] 별점" 형식의 문자열.
        """
        # 미평가(별점 빈 문자열)면 끝 공백이 남으므로 rstrip으로 정리한다.
        return "{} ({}) [{}] {}".format(
            self.title, self.year, self.genre, render_stars(self.rating)
        ).rstrip()

    def _validate_rating(self, value):
        """평점값의 타입·범위·소수 자리를 검증한다.

        :param value: 검증할 평점.
        :return: 검증을 통과한 값을 float로 변환해 반환.
        :raises TypeError: 숫자가 아닌 경우.
        :raises ValueError: 범위 밖이거나 소수 둘째 자리 이상인 경우.
        """
        # bool은 int의 하위 타입이라, True/False가 숫자로 새는 것을 명시적으로 막는다.
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise TypeError("rating must be a number")
        if value < RATING_MIN or value > RATING_MAX:
            raise ValueError("rating must be between 0.0 and 5.0")
        # round(value, 1) 과 원래 값이 다르면 소수 둘째 자리 이상이 있다는 뜻.
        if round(value, 1) != value:
            raise ValueError("rating must have at most one decimal place")
        return float(value)

    def _set_consumed(self, flag):
        """소비(읽음/시청) 상태를 설정하는 공유 헬퍼.

        자식의 ``mark_read``/``mark_watched`` 가 이 메서드를 호출한다(DRY).

        :param flag: True면 소비 완료, False면 미소비.
        :return: None.
        """
        self._consumed = bool(flag)
