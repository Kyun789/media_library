"""ExtendedLibrary(보너스 기능) 단위 테스트."""

from media_library import ExtendedLibrary, Book, Movie


def make_extended():
    """테스트용 확장 컬렉션 헬퍼."""
    lib = ExtendedLibrary()
    lib.add(Book("Dune", 1965, "SF", author="Herbert", pages=412))
    lib.add(Movie("Dune", 2021, "SF", director="Villeneuve", runtime=155))
    return lib


def test_has_duplicate_distinguishes_type():
    """같은 제목·연도라도 타입이 다르면 중복이 아니다."""
    lib = make_extended()
    same_book = Book("Dune", 1965, "SF", author="Herbert", pages=412)
    diff_movie = Movie("Arrival", 2016, "SF",
                       director="Villeneuve", runtime=116)
    assert lib.has_duplicate(same_book) is True
    assert lib.has_duplicate(diff_movie) is False


def test_find_duplicates_groups_same_work():
    """(타입,제목,연도)가 겹치는 항목을 그룹으로 묶는다."""
    lib = make_extended()
    lib.add(Book("Dune", 1965, "SF", author="Herbert", pages=412))
    groups = lib.find_duplicates()
    assert len(groups) == 1
    assert len(groups[0]) == 2


def test_add_tag_and_lookup():
    """태그를 달고 태그로 항목을 조회한다."""
    lib = make_extended()
    assert lib.add_tag(1, "favorite") is True
    assert lib.add_tag(99, "favorite") is False  # 없는 ID
    assert [i.id for i in lib.items_with_tag("favorite")] == [1]


def test_remove_clears_tags():
    """항목 삭제 시 태그도 함께 정리된다."""
    lib = make_extended()
    lib.add_tag(1, "favorite")
    lib.remove(1)
    assert lib.tags_of(1) == set()


def test_wishlist_acquire_moves_to_library():
    """위시리스트 항목을 acquire하면 컬렉션으로 옮겨지고 ID가 붙는다."""
    lib = make_extended()
    lib.add_to_wishlist(Book("It", 1986, "Horror",
                             author="King", pages=1138))
    assert len(lib.wishlist) == 1
    acquired = lib.acquire(0)
    assert len(lib.wishlist) == 0
    assert acquired.id == 3  # 기존 2개 다음
    assert acquired in lib.list_all()


def test_load_json_clears_stale_tags(tmp_path):
    """load_json 후에는 이전 항목의 태그가 남지 않는다. (엣지)"""
    lib = make_extended()
    lib.add_tag(1, "old")
    path = tmp_path / "e.json"
    lib.save_json(str(path))

    other = ExtendedLibrary()
    other.add(Book("Z", 2000, "G", author="A", pages=1))
    other.add_tag(1, "stale")   # 불러오기 전 id=1에 태그
    other.load_json(str(path))  # 항목 교체 → 태그는 비워져야 함
    assert other.tags_of(1) == set()
