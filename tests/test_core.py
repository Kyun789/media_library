"""core/models/library 통합 단위 테스트."""

import pytest

from media_library import Library, Book, Movie


def make_library():
    """테스트용 샘플 컬렉션을 만든다(헬퍼, test_ 아님 → 수집되지 않음)."""
    lib = Library()
    lib.add(Book("Dune", 1965, "SF", author="Herbert", pages=412))
    lib.add(Movie("Sicario", 2015, "Thriller",
                  director="Villeneuve", runtime=121))
    lib.add(Book("It", 1986, "Horror", author="King", pages=1138))
    return lib


# ── 정상 케이스 ─────────────────────────────────────────

def test_add_assigns_sequential_ids():
    """추가 시 1,2,3 순으로 ID가 부여된다."""
    lib = make_library()
    assert [item.id for item in lib.list_all()] == [1, 2, 3]


def test_remove_existing_returns_true():
    """존재하는 ID 삭제는 True를 반환하고 항목을 지운다."""
    lib = make_library()
    assert lib.remove(2) is True
    assert [item.id for item in lib.list_all()] == [1, 3]


def test_removed_id_is_not_reused():
    """삭제된 ID는 재사용되지 않는다."""
    lib = make_library()
    lib.remove(2)
    lib.add(Movie("Arrival", 2016, "SF",
                  director="Villeneuve", runtime=116))
    assert [item.id for item in lib.list_all()] == [1, 3, 4]


def test_search_by_title_partial_and_case_insensitive():
    """제목 부분 일치(대소문자 무시) 검색."""
    lib = make_library()
    assert [i.title for i in lib.search_by_title("du")] == ["Dune"]


def test_search_by_creator_matches_director():
    """저자/감독 검색이 타입에 맞는 속성을 본다."""
    lib = make_library()
    assert [i.title for i in lib.search_by_creator("villeneuve")] \
        == ["Sicario"]


def test_filter_by_genre():
    """장르 정확 일치 필터."""
    lib = make_library()
    assert [i.title for i in lib.filter_by_genre("SF")] == ["Dune"]


def test_sort_by_rating_puts_unrated_last():
    """평점 정렬: 평가된 항목이 높은 순 앞, 미평가는 뒤."""
    lib = make_library()
    items = lib.list_all()
    items[0].set_rating(3.0)   # Dune
    items[2].set_rating(5.0)   # It
    ordered = [i.title for i in lib.sort_by("rating")]
    assert ordered == ["It", "Dune", "Sicario"]


def test_sort_by_title_alphabetical():
    """제목 정렬은 사전순."""
    lib = make_library()
    assert [i.title for i in lib.sort_by("title")] \
        == ["Dune", "It", "Sicario"]


def test_book_mark_read_updates_is_read():
    """mark_read 호출 후 is_read가 True가 된다."""
    book = Book("Dune", 1965, "SF", author="Herbert", pages=412)
    assert book.is_read() is False
    book.mark_read()
    assert book.is_read() is True


def test_movie_summary_override_contains_director():
    """Movie.summary는 감독·상영시간·별점을 담는다."""
    movie = Movie("Sicario", 2015, "Thriller",
                  director="Villeneuve", runtime=121)
    movie.set_rating(4.0)
    assert movie.summary() == "Sicario dir. Villeneuve, 121min ★★★★"


def test_stats_counts_types_and_average():
    """통계: 타입별 개수와 (평가 항목만의) 평균 평점."""
    lib = make_library()
    items = lib.list_all()
    items[0].set_rating(4.0)   # Dune (book)
    items[1].set_rating(2.0)   # Sicario (movie)
    stats = lib.stats()
    assert stats["total"] == 3
    assert stats["books"] == 2
    assert stats["movies"] == 1
    assert stats["average_rating"] == 3.0


def test_json_roundtrip_preserves_types(tmp_path):
    """JSON 저장→불러오기 후 타입·평점·소비상태·ID 카운터가 보존된다."""
    lib = make_library()
    items = lib.list_all()
    items[0].set_rating(4.5)
    items[0].mark_read()
    path = tmp_path / "lib.json"
    lib.save_json(str(path))

    restored = Library()
    restored.load_json(str(path))
    loaded = restored.list_all()
    assert [type(i).__name__ for i in loaded] == ["Book", "Movie", "Book"]
    assert loaded[0].rating == 4.5
    assert loaded[0].is_read() is True
    # 카운터 복원 확인: 최대 ID(3) + 1 = 4
    restored.add(Book("New", 2020, "G", author="Z", pages=1))
    assert restored.list_all()[-1].id == 4


# ── 엣지 케이스 ─────────────────────────────────────────

def test_remove_missing_returns_false():
    """없는 ID 삭제는 False(예외 아님). (엣지)"""
    lib = make_library()
    assert lib.remove(99) is False
    assert len(lib.list_all()) == 3


def test_empty_library_is_safe():
    """빈 컬렉션에서 list/sort/stats가 안전하다(0 나누기 없음). (엣지)"""
    lib = Library()
    assert lib.list_all() == []
    assert lib.sort_by("rating") == []
    stats = lib.stats()
    assert stats["total"] == 0
    assert stats["average_rating"] == 0


def test_sort_by_invalid_key_raises():
    """허용되지 않은 정렬 기준은 ValueError. (엣지)"""
    lib = make_library()
    with pytest.raises(ValueError):
        lib.sort_by("author")


def test_set_rating_rejects_out_of_range():
    """범위 밖(5.1, -1) 평점은 ValueError. (엣지)"""
    book = Book("X", 2000, "G", author="A", pages=1)
    with pytest.raises(ValueError):
        book.set_rating(5.1)
    with pytest.raises(ValueError):
        book.set_rating(-1)


def test_set_rating_rejects_two_decimals():
    """소수 둘째 자리(3.75)는 ValueError. (엣지)"""
    book = Book("X", 2000, "G", author="A", pages=1)
    with pytest.raises(ValueError):
        book.set_rating(3.75)


def test_set_rating_rejects_wrong_type():
    """숫자가 아니면(문자열·None·불리언) TypeError. (엣지)"""
    book = Book("X", 2000, "G", author="A", pages=1)
    for bad in ("good", None, True):
        with pytest.raises(TypeError):
            book.set_rating(bad)


def test_rating_boundaries_are_valid():
    """경계값 0.0과 5.0은 유효하다. (엣지)"""
    book = Book("X", 2000, "G", author="A", pages=1)
    book.set_rating(0.0)
    assert book.rating == 0.0
    book.set_rating(5.0)
    assert book.rating == 5.0
