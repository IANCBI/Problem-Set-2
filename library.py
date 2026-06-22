
# ──────────────────────────────────────────
#  Week 10 미니 과제 코드
# ──────────────────────────────────────────
class Book:
    def __init__(self, title, author, pages):
        if pages < 0:
            raise ValueError("페이지 수는 0 이상이어야 합니다.")
        self.title = title
        self.author = author
        self.pages = pages

    def __lt__(self, other):
        return self.pages < other.pages

    def __str__(self):
        return f"{self.title} by {self.author} ({self.pages})"

    def reading_time(self, wpm=200):
        words = self.pages * 250
        return words // wpm


class EBook(Book):
    def __init__(self, title, author, pages, file_size):
        super().__init__(title, author, pages)
        if file_size < 0:
            raise ValueError("파일 크기는 0 이상이어야 합니다.")
        self.file_size = file_size

    def __str__(self):
        return f"[eBook] {self.title} by {self.author} ({self.pages}p, {self.file_size}MB)"

    def reading_time(self, wpm=250):
        words = self.pages * 250
        return words // wpm


class AudioBook(Book):
    def __init__(self, title, author, pages, duration):
        super().__init__(title, author, pages)
        if duration < 0:
            raise ValueError("재생 시간은 0 이상이어야 합니다.")
        self.duration = duration

    def __str__(self):
        hours = self.duration // 60
        minutes = self.duration % 60
        return f"[오디오북] {self.title} by {self.author} ({self.pages}p, {hours}h {minutes}m)"

    def reading_time(self):
        return self.duration


def print_book_info(book):
    print(book)



# ──────────────────────────────────────────
#  Library 클래스
# ──────────────────────────────────────────
class Library:
    def __init__(self, name):
        self.name = name
        self.books = []

    def __str__(self):
        return f"[{self.name}] 보유 도서 {len(self.books)}권"

    def __len__(self):
        return len(self.books)

    def __contains__(self, title):
        return any(b.title == title for b in self.books)

    def add_book(self, book):
        if not isinstance(book, Book):
            raise TypeError("Book 인스턴스만 추가할 수 있습니다.")
        self.books.append(book)

    def remove_book(self, title):
        for b in self.books:
            if b.title == title:
                self.books.remove(b)
                return
        raise ValueError(f"'{title}' 제목의 도서를 찾을 수 없습니다.")

    def search(self, keyword):
        return [b for b in self.books if keyword in b.title or keyword in b.author]

    def total_reading_time(self):
        return sum(b.reading_time() for b in self.books)

    def get_stats(self):
        stats = {"Book": 0, "EBook": 0, "AudioBook": 0}
        for b in self.books:
            if type(b) is Book:
                stats["Book"] += 1
            elif type(b) is EBook:
                stats["EBook"] += 1
            elif type(b) is AudioBook:
                stats["AudioBook"] += 1
        return stats


# ──────────────────────────────────────────
#  main 함수
# ──────────────────────────────────────────
def main():
    lib = Library("중앙 도서관")

    # 도서 추가
    lib.add_book(Book("어린왕자", "생텍쥐페리", 96))
    lib.add_book(EBook("파이썬 입문", "점프 투 파이썬", 300, 2.4))
    lib.add_book(AudioBook("해리포터", "롤링", 223, 135))
    lib.add_book(EBook("코스모스", "칼 세이건", 365, 5.1))
    lib.add_book(AudioBook("사피엔스", "유발 하라리", 638, 312))

    # __str__, __len__ 확인
    print(lib)
    print(f"보유 도서 수: {len(lib)}권")

    # add_book + __contains__ 확인
    new_book = Book("데미안", "헤르만 헤세", 215)
    lib.add_book(new_book)
    print("데미안" in lib)   # True
    print("없는 책" in lib)  # False

    # search 확인
    results = lib.search("파이썬")
    for b in results:
        print(b)

    # remove_book 확인
    lib.remove_book("데미안")
    print(f"삭제 후 보유 도서 수: {len(lib)}권")

    # total_reading_time 확인
    print(f"전체 독서 시간: {lib.total_reading_time()}분")

    # get_stats 확인
    print(lib.get_stats())

    # 예외처리 확인
    try:
        lib.add_book("이건 책이 아님")
    except TypeError as e:
        print(f"TypeError: {e}")

    try:
        lib.remove_book("없는 책")
    except ValueError as e:
        print(f"ValueError: {e}")

    # 페이지 수 기준 정렬
    for b in sorted(lib.books):
        print(b)


if __name__ == "__main__":
    main()