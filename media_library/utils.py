"""순수 도우미 함수 모음.

이 모듈의 함수들은 입력만으로 출력이 정해지는 순수 함수다(외부 상태에 의존하지
않음). 그래서 doctest와 단위 테스트를 걸기에 적합하다.
"""

# 별 그림 문자. 빈 자리는 아예 표시하지 않으므로 두 글자만 쓴다.
FULL_STAR = "★"   # 꽉 찬 별 = 1.0점
HALF_STAR = "☆"   # 가장자리만 칠해진 별 = 0.5점(반 개)


def render_stars(rating):
    """숫자 평점을 별 그림 문자열로 변환한다(0.5 단위 내림).

    표시용 변환만 담당하며 평점값 자체는 바꾸지 않는다. 0.5 단위로 내림(floor)해
    꽉 찬 별(★)과 반 별(☆)만 그리고, **빈 자리는 표시하지 않는다.** 미평가(0)는
    빈 문자열이 된다. (특수 문자를 쓰지 않아 한글 Windows 콘솔에서도 안전하다.)
    예: 3.0~3.4 -> ★★★, 3.5~3.9 -> ★★★☆.

    :param rating: 0.0 이상 5.0 이하의 평점(미평가는 0). 이미 검증된 값을 가정한다.
    :return: ★/☆ 로 이뤄진 문자열(미평가는 빈 문자열).

    >>> render_stars(3.0)
    '★★★'
    >>> render_stars(3.7)
    '★★★☆'
    >>> render_stars(0)
    ''
    """
    # rating*2 의 정수부 = 0.5 단위 개수. rating>=0 이므로 int()는 내림과 같다.
    half_units = int(rating * 2)

    full = half_units // 2   # 꽉 찬 별 개수
    half = half_units % 2    # 반 별(0 또는 1)

    return FULL_STAR * full + HALF_STAR * half


def media_from_dict(data):
    """dict로부터 Book/Movie 객체를 복원한다(JSON 불러오기용).

    ``"type"`` 키로 어느 자식 클래스인지 판별한다. id와 소비 상태도 함께 복원한다.

    :param data: ``to_dict()`` 형식의 dict.
    :return: 복원된 Book 또는 Movie 인스턴스.
    :raises ValueError: ``"type"`` 이 'book'/'movie'가 아닌 경우.
    """
    # 지역 import: utils <- models <- (core,utils) 순환 import를 피하기 위함.
    from .models import Book, Movie

    media_type = data.get("type")
    if media_type == "book":
        obj = Book(data["title"], data["year"], data["genre"],
                   author=data["author"], pages=data["pages"],
                   rating=data["rating"])
    elif media_type == "movie":
        obj = Movie(data["title"], data["year"], data["genre"],
                    director=data["director"], runtime=data["runtime"],
                    rating=data["rating"])
    else:
        raise ValueError("unknown media type: {}".format(media_type))

    # 생성자로는 복원되지 않는 상태(id, 소비 여부)를 따로 되돌린다.
    obj.id = data["id"]
    obj._set_consumed(data["consumed"])
    return obj
