from media_library import Library, Book, Movie

lib = Library()
lib.add(Book("Dune", 1965, "SF", author="Frank Herbert", pages=412))
lib.add(Movie("Dune", 2021, "SF", director="Denis Villeneuve", runtime=155))

# 평점 설정 / 읽음 표시 (id로 구분되며, 같은 제목도 타입으로 구분됨)
first = lib.list_all()[0]
first.set_rating(4.5)
first.mark_read()

# 목록 출력
for item in lib.list_all():
    print(item.id, item.summary())

# 검색 / 정렬 / 통계
print([b.title for b in lib.search_by_creator("Villeneuve")])
print([m.title for m in lib.sort_by("rating")])
print(lib.stats())

# 저장 / 불러오기
lib.save_json("my_library.json")
lib2 = Library()
lib2.load_json("my_library.json")