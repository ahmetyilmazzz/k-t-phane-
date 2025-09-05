from library import Library
class BookIterator:
    def __init__(self, library, criteria):
        self.library = library
        self.criteria = criteria
        self.book_isbns = list(self.library.books.keys())
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):
        while self.index <= len(self.library.books):
            if self.index >= len(self.book_isbns):
                raise StopIteration
            current_isbn = self.book_isbns[self.index]
            that_book = self.library.books[current_isbn]

            kitap_uygun = True
            if self.criteria:
                for kriter_adi, kriter_degeri in self.criteria.items():
                    if kriter_adi not in that_book or that_book[kriter_adi] != kriter_degeri:
                        kitap_uygun = False

            self.index += 1
            if kitap_uygun:
                return that_book


kütüphane = Library()
kütüphane.add_a_book(12, 'python', 'me', 2025, 'programming', 4)
kütüphane.add_a_book(11, 'learn english', 'me', 2021, 'language learnig', 4)
kitap_iteratoru = BookIterator(kütüphane, {})

for that_book in kitap_iteratoru:
    print(that_book['title'])