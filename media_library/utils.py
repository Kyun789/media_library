"""순수 도우미 함수 모음.

이 모듈의 함수들은 입력만으로 출력이 정해지는 순수 함수다(외부 상태에 의존하지
않음). 그래서 doctest와 단위 테스트를 걸기에 적합하다.
"""

# 별점 그림에 쓰는 별 개수(만점). magic number를 상수화한다.
MAX_STARS = 5

# 별 그림 문자: 꽉 찬 별 / 반 별 / 빈 별.
FULL_STAR = "★"
HALF_STAR = "⯪"
EMPTY_STAR = "☆"


def render_stars(rating):
    """숫자 평점을 별 그림 문자열로 변환한다(0.5 단위 내림).

    표시용 변환만 담당한다. 평점값 자체는 바꾸지 않으며, 0.5 단위로 내림(floor)해
    꽉 찬 별/반 별/빈 별을 합쳐 항상 ``MAX_STARS``(5)개의 문자를 만든다.
    예: 3.0~3.4 -> ★★★☆☆, 3.5~3.9 -> ★★★⯪☆.

    :param rating: 0.0 이상 5.0 이하의 평점(미평가는 0). 이미 검증된 값을 가정한다.
    :return: 길이 5의 별 그림 문자열.

    >>> render_stars(3.0)
    '★★★☆☆'
    >>> render_stars(3.7)
    '★★★⯪☆'
    >>> render_stars(0)
    '☆☆☆☆☆'
    """
    # rating*2 의 정수부 = 0.5 단위 개수. rating>=0 이므로 int()는 내림과 같다.
    half_units = int(rating * 2)

    full = half_units // 2          # 꽉 찬 별 개수
    half = half_units % 2           # 반 별(0 또는 1)
    empty = MAX_STARS - full - half  # 나머지는 빈 별

    return FULL_STAR * full + HALF_STAR * half + EMPTY_STAR * empty
