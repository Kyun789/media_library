"""utils 모듈 단위 테스트(render_stars, media_from_dict)."""

import pytest

from media_library.utils import render_stars, media_from_dict


def test_render_stars_full_stars():
    """정수 평점은 꽉 찬 별만 만든다."""
    assert render_stars(4.0) == "★★★★"


def test_render_stars_half_star():
    """0.5 단위는 가장자리 별(☆) 하나를 덧붙인다."""
    assert render_stars(3.5) == "★★★☆"


def test_render_stars_floors_to_half_unit():
    """3.7은 3.5로, 3.4는 3.0으로 내림된다."""
    assert render_stars(3.7) == "★★★☆"
    assert render_stars(3.4) == "★★★"


def test_render_stars_unrated_is_empty():
    """미평가(0)는 빈 문자열이다. (엣지)"""
    assert render_stars(0) == ""


def test_media_from_dict_restores_book():
    """dict로부터 Book을 타입·id·소비상태까지 복원한다."""
    data = {
        "id": 7, "title": "Dune", "year": 1965, "genre": "SF",
        "rating": 4.5, "consumed": True,
        "author": "Herbert", "pages": 412, "type": "book",
    }
    obj = media_from_dict(data)
    assert type(obj).__name__ == "Book"
    assert obj.id == 7
    assert obj.author == "Herbert"
    assert obj.is_read() is True


def test_media_from_dict_unknown_type_raises():
    """알 수 없는 type은 ValueError. (엣지)"""
    with pytest.raises(ValueError):
        media_from_dict({"type": "game"})
