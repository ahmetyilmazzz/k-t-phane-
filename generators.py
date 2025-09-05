def book_search_generator(library, criteria):

    for book in library.books.values():
        kitap_uygun = True
        if criteria:
            for kriter_adi, kriter_degeri in criteria.items():
                if kriter_adi not in book or book[kriter_adi] != kriter_degeri:
                    kitap_uygun = False
                    break
        if kitap_uygun:
            yield book

def popular_books_generator(library):
    sirali_kitaplar = sorted(library.books.values(), key=lambda book: len(book['borrowed_by']), reverse=True)
    for book in sirali_kitaplar:
        yield book
