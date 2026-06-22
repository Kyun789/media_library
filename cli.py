"""media_library를 사용하는 간단한 CLI 앱.

input()/print() 메뉴로 컬렉션을 추가·조회·삭제·검색·저장·불러오기 한다.
강의 범위(input/print/while/if/try-except)만 사용하며, 패키지를 직접 써보면서
설계를 검증하는 용도다. (설계 §7의 응용 앱 브랜치 산출물)

실행: python cli.py
"""

from media_library import Library, Book, Movie


def print_menu():
    """메뉴를 출력한다."""
    print("\n=== media_library CLI ===")
    print("1) 추가  2) 목록  3) 삭제  4) 제목 검색")
    print("5) 저장  6) 불러오기  0) 종료")


def ask_int(prompt):
    """정수를 입력받는다. 잘못된 입력이면 다시 묻는다.

    :param prompt: 안내 문구.
    :return: 입력된 정수.
    """
    while True:
        try:
            return int(input(prompt).strip())
        except ValueError:
            # 숫자가 아니면 안내 후 재입력(강의 02 Ch3 try-except).
            print("  숫자를 입력하세요.")


def ask_rating(media):
    """평점을 입력받아 설정한다(빈 입력이면 미평가로 둔다).

    :param media: 평점을 매길 항목.
    :return: None.
    """
    raw = input("평점(0.0~5.0, 생략 가능)> ").strip()
    if not raw:
        return
    try:
        media.set_rating(float(raw))
    except ValueError as exc:
        # 패키지가 던진 예외 메시지를 그대로 안내하고 미평가로 둔다.
        print("  평점 무시(", exc, ")")


def add_item(lib):
    """항목을 추가한다(도서/영화 선택)."""
    kind = input("종류(book/movie)> ").strip().lower()
    title = input("제목> ").strip()
    year = ask_int("연도> ")
    genre = input("장르> ").strip()
    if kind == "book":
        author = input("저자> ").strip()
        pages = ask_int("페이지 수> ")
        item = Book(title, year, genre, author=author, pages=pages)
    elif kind == "movie":
        director = input("감독> ").strip()
        runtime = ask_int("상영시간(분)> ")
        item = Movie(title, year, genre, director=director, runtime=runtime)
    else:
        print("  book 또는 movie만 가능합니다.")
        return
    ask_rating(item)
    lib.add(item)
    print("  추가됨: id", item.id)


def list_items(lib):
    """전체 목록을 출력한다."""
    items = lib.list_all()
    if not items:
        print("  (비어 있음)")
        return
    for item in items:
        print(" ", item.id, item.summary())


def remove_item(lib):
    """ID로 항목을 삭제한다."""
    item_id = ask_int("삭제할 id> ")
    if lib.remove(item_id):
        print("  삭제됨")
    else:
        print("  해당 id가 없습니다.")


def search_items(lib):
    """제목으로 검색한다."""
    keyword = input("검색어> ").strip()
    found = lib.search_by_title(keyword)
    if not found:
        print("  검색 결과 없음")
        return
    for item in found:
        print(" ", item.id, item.summary())


def main():
    """CLI 메인 루프."""
    lib = Library()
    while True:
        print_menu()
        choice = input("선택> ").strip()
        if choice == "1":
            add_item(lib)
        elif choice == "2":
            list_items(lib)
        elif choice == "3":
            remove_item(lib)
        elif choice == "4":
            search_items(lib)
        elif choice == "5":
            try:
                lib.save_json(input("저장 경로> ").strip())
                print("  저장됨")
            except OSError as exc:
                # 잘못된 경로/권한 등으로 저장 실패해도 앱은 계속 돈다.
                print("  저장 실패(", exc, ")")
        elif choice == "6":
            try:
                lib.load_json(input("불러올 경로> ").strip())
                print("  불러옴")
            except (OSError, ValueError) as exc:
                print("  불러오기 실패(", exc, ")")
        elif choice == "0":
            print("종료합니다.")
            break
        else:
            print("  메뉴 번호를 확인하세요.")


if __name__ == "__main__":
    main()
