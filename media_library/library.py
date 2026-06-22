"""컬렉션 관리 클래스 ``Library`` 정의.

``Library`` 는 여러 ``Media`` 항목(Book/Movie)을 담는 컨테이너다. 추가·삭제·검색·
필터·정렬·통계·JSON 영속화를 담당한다. 표현(``summary``)은 항목 객체의 몫이고,
``Library`` 는 데이터 제공에 집중한다(SRP).
"""

import json

from .models import Book, Movie
from .utils import media_from_dict


class Library:
    """도서/영화 컬렉션 관리자.

    :ivar items: 보유 항목 리스트(list[Media]).
    """

    def __init__(self):
        """빈 컬렉션과 ID 카운터(1부터)를 준비한다."""
        self.items = []
        # 다음에 부여할 정수 ID. 삭제해도 줄지 않아 ID 재사용을 막는다.
        self._next_id = 1

    def add(self, media):
        """항목을 추가하고 정수 ID를 자동 부여한다.

        :param media: 추가할 Media(Book/Movie) 인스턴스.
        :return: ID가 부여된 동일 인스턴스.
        """
        media.id = self._next_id
        self._next_id += 1
        self.items.append(media)
        return media

    def remove(self, item_id):
        """ID로 항목 하나를 삭제한다.

        :param item_id: 삭제할 항목의 정수 ID.
        :return: 삭제하면 True, 해당 ID가 없으면 False(예외를 던지지 않음).
        """
        for item in self.items:
            if item.id == item_id:
                self.items.remove(item)
                return True
        # 끝까지 못 찾으면 False. 조건문으로 쓰기 쉽고 테스트가 간단하다.
        return False

    def list_all(self):
        """보유 항목 전체를 반환한다(사람이 읽는 문자열이 아니라 객체 리스트).

        :return: 항목 객체의 얕은 복사 리스트(외부 변형으로부터 보호).
        """
        return list(self.items)

    def search_by_title(self, keyword):
        """제목 부분 일치(대소문자 무시) 검색.

        :param keyword: 검색어.
        :return: 매칭된 항목 리스트.
        """
        key = keyword.lower()
        return [item for item in self.items if key in item.title.lower()]

    def search_by_creator(self, keyword):
        """저자(Book)·감독(Movie) 부분 일치(대소문자 무시) 검색.

        :param keyword: 검색어.
        :return: 매칭된 항목 리스트.
        """
        key = keyword.lower()
        result = []
        for item in self.items:
            # 타입에 따라 저자(Book) 또는 감독(Movie) 속성을 고른다.
            # (stats()와 같은 isinstance 방식으로 통일 — 강의 범위 내 기법)
            if isinstance(item, Book):
                creator = item.author
            elif isinstance(item, Movie):
                creator = item.director
            else:
                continue
            if key in creator.lower():
                result.append(item)
        return result

    def filter_by_genre(self, genre):
        """장르가 정확히 일치하는 항목을 반환한다.

        :param genre: 장르 문자열.
        :return: 매칭된 항목 리스트.
        """
        return [item for item in self.items if item.genre == genre]

    def sort_by(self, key):
        """주어진 기준으로 정렬된 새 리스트를 반환한다(원본 보존).

        평점 정렬은 평가된 항목을 높은 순으로 앞에 두고, 미평가(0)는 뒤로 모은다.

        :param key: 'rating' | 'title' | 'year'.
        :return: 정렬된 항목 리스트.
        :raises ValueError: 허용되지 않은 정렬 기준인 경우.
        """
        if key == "rating":
            rated = sorted(
                [i for i in self.items if i.rating > 0],
                key=lambda x: x.rating,
                reverse=True,
            )
            unrated = [i for i in self.items if i.rating == 0]
            return rated + unrated
        if key == "title":
            return sorted(self.items, key=lambda x: x.title)
        if key == "year":
            return sorted(self.items, key=lambda x: x.year)
        raise ValueError("sort key must be 'rating', 'title', or 'year'")

    def save_json(self, path):
        """컬렉션을 JSON 파일로 저장한다.

        :param path: 저장할 파일 경로.
        :return: None.
        """
        records = [item.to_dict() for item in self.items]
        with open(path, "w", encoding="utf-8") as f:
            json.dump(records, f, ensure_ascii=False, indent=2)

    def load_json(self, path):
        """JSON 파일에서 컬렉션을 불러온다(기존 항목을 대체).

        불러온 항목의 최대 ID를 기준으로 ID 카운터도 복원한다.

        :param path: 불러올 파일 경로.
        :return: None.
        """
        with open(path, "r", encoding="utf-8") as f:
            records = json.load(f)
        self.items = [media_from_dict(record) for record in records]
        # ID 재사용을 막기 위해 카운터를 (최대 ID + 1)로 복원한다.
        max_id = max((i.id for i in self.items if i.id is not None), default=0)
        self._next_id = max_id + 1

    def stats(self):
        """컬렉션 통계를 dict로 반환한다(빈 컬렉션에서도 안전).

        평균 평점은 평가된 항목(rating>0)만으로 계산하며, 없으면 0으로 둔다
        (0으로 나누기 방지).

        :return: total/books/movies/average_rating/consumed 키를 가진 dict.
        """
        total = len(self.items)
        books = sum(1 for i in self.items if isinstance(i, Book))
        movies = sum(1 for i in self.items if isinstance(i, Movie))
        rated = [i.rating for i in self.items if i.rating > 0]
        average = round(sum(rated) / len(rated), 2) if rated else 0
        # _consumed는 같은 패키지 내부 상태. 읽음/시청 완료 개수를 센다.
        consumed = sum(1 for i in self.items if i._consumed)
        return {
            "total": total,
            "books": books,
            "movies": movies,
            "average_rating": average,
            "consumed": consumed,
        }
