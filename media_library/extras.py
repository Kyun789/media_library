"""보너스 기능 모음 — 핵심(main)과 분리된 확장 라이브러리.

``ExtendedLibrary`` 는 ``Library`` 를 상속해 중복 감지·태그·위시리스트를 더한다.
핵심 패키지의 동작은 그대로 두고 상속으로만 확장하므로(super 재사용), main의
테스트를 깨지 않는다. (설계 §7의 feature/extras 브랜치 산출물)
"""

from .library import Library


class ExtendedLibrary(Library):
    """중복 감지·태그·위시리스트를 더한 확장 컬렉션.

    :ivar wishlist: 아직 보유하지 않은 '갖고 싶은' 항목 리스트.
    :ivar _tags: 항목 ID -> 태그 집합(set) 매핑(내부 저장).
    """

    def __init__(self):
        """기본 컬렉션에 위시리스트와 태그 저장소를 추가한다."""
        super().__init__()
        self.wishlist = []
        self._tags = {}

    def remove(self, item_id):
        """항목을 삭제하면서 해당 항목의 태그도 함께 정리한다.

        :param item_id: 삭제할 항목 ID.
        :return: 삭제되면 True, 없으면 False.
        """
        removed = super().remove(item_id)
        if removed:
            # 남은 태그가 떠다니지 않도록 같이 지운다.
            self._tags.pop(item_id, None)
        return removed

    def load_json(self, path):
        """파일에서 컬렉션을 불러온다(태그는 초기화).

        태그/위시리스트는 JSON에 저장되지 않고, 불러오면 항목 구성이 통째로 바뀌어
        기존 id→태그 매핑이 무의미해진다. 그래서 불러온 뒤 태그를 비운다(stale 방지).

        :param path: 불러올 파일 경로.
        :return: None.
        """
        super().load_json(path)
        self._tags = {}

    # ── 중복 감지 ───────────────────────────────────────

    def _work_key(self, media):
        """동일 작품 판단용 보조 키 (타입, 제목, 연도)를 만든다(설계 §5.2)."""
        return (type(media).__name__, media.title, media.year)

    def has_duplicate(self, media):
        """같은 (타입, 제목, 연도)의 항목이 이미 있는지 검사한다.

        :param media: 검사할 항목.
        :return: 중복이 있으면 True.
        """
        target = self._work_key(media)
        return any(self._work_key(item) == target for item in self.items)

    def find_duplicates(self):
        """(타입, 제목, 연도)가 겹치는 항목들을 그룹으로 묶어 반환한다.

        :return: 2개 이상 겹치는 그룹들의 리스트(list[list[Media]]).
        """
        groups = {}
        for item in self.items:
            groups.setdefault(self._work_key(item), []).append(item)
        return [group for group in groups.values() if len(group) > 1]

    # ── 태그 ────────────────────────────────────────────

    def add_tag(self, item_id, tag):
        """항목에 태그를 단다.

        :param item_id: 대상 항목 ID.
        :param tag: 태그 문자열.
        :return: 추가되면 True, 해당 ID가 없으면 False.
        """
        if not any(item.id == item_id for item in self.items):
            return False
        self._tags.setdefault(item_id, set()).add(tag)
        return True

    def tags_of(self, item_id):
        """항목의 태그 집합을 반환한다.

        :param item_id: 대상 항목 ID.
        :return: 태그 set(없으면 빈 set).
        """
        return self._tags.get(item_id, set())

    def items_with_tag(self, tag):
        """주어진 태그가 달린 항목 리스트를 반환한다.

        :param tag: 찾을 태그.
        :return: 해당 태그를 가진 항목 리스트.
        """
        return [item for item in self.items
                if tag in self._tags.get(item.id, set())]

    # ── 위시리스트 ──────────────────────────────────────

    def add_to_wishlist(self, media):
        """보유 전 '갖고 싶은' 항목을 위시리스트에 추가한다.

        :param media: 위시리스트에 담을 항목.
        :return: None.
        """
        self.wishlist.append(media)

    def acquire(self, index):
        """위시리스트의 항목을 실제 보유(컬렉션)로 옮긴다.

        :param index: 위시리스트 인덱스.
        :return: 컬렉션에 추가되어 ID가 부여된 항목.
        :raises IndexError: 잘못된 인덱스.
        """
        media = self.wishlist.pop(index)
        return self.add(media)
