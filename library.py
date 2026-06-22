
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


