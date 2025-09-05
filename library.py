import json
from generators import popular_books_generator, book_search_generator

class Library:
    def __init__(self):
        self.users = {}
        self.books = {}

    def add_a_book(self, isbn, title, author, year, genre, copies):
        if isbn not in self.books:
            self.books[isbn] = {
                'title': title,
                'author': author,
                'year': year,
                'genre': genre,
                'copies': copies,
                'available': copies,
                'borrowed_by': []
            }
            print(f"'{title}' kitabı kütüphaneye eklendi.")
        else:
            self.books[isbn]['copies'] += copies
            self.books[isbn]['available'] += copies
            print(f"'{title}' kitabının stoklarına {copies} adet daha eklendi.")

    def add_user(self, user_id, name, email):
        if user_id not in self.users:
            self.users[user_id] = {
                'name': name,
                'email': email,
                'borrowed_books': [],
                'history': []
            }
            print(f'{name} kişisi kütüphaneye kaydoldu.')
        else:
            print('Kullanıcı zaten var')

    def borrow_book(self, user_id, isbn):
        if user_id not in self.users:
            print(f'Hata: {user_id} ID li kullanıcı bulunamadı.')
            return
        if isbn not in self.books:
            print(f'Hata: {isbn} bulunamadı')
            return
        if self.books[isbn]['available'] <= 0:
            print(f'Hata: kitap kalmadı.')
            return

        self.books[isbn]['available'] -= 1
        self.books[isbn]['borrowed_by'].append(user_id)
        self.users[user_id]['borrowed_books'].append(isbn)

        print(f"'{self.books[isbn]['title']}' kitabı {self.users[user_id]['name']} tarafından ödünç alındı.")

    def return_book(self, user_id, isbn):
        if not (isbn in self.users[user_id]['borrowed_books']) and (
                user_id in self.books[isbn]['borrowed_by']):
            print('Kullanıcı bu kitabı almamış')
            return

        self.books[isbn]['available'] += 1
        self.books[isbn]['borrowed_by'].remove(user_id)
        self.users[user_id]['borrowed_books'].remove(isbn)

        print(f"'{self.books[isbn]['title']}' kitabı {self.users[user_id]['name']} tarafından getirildi.")

    def save_to_file(self, filename):
        data = {'books': self.books, 'users': self.users}
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=4)
        print("Kütüphane başarıyla dosyaya kaydedildi.")

    def load_from_file(self, filename):
        with open(filename, 'r', encoding='utf-8') as f:
            data = json.load(f)
            self.books = data['books']
            self.users = data['users']
        print("Kütüphane başarıyla dosyadan yüklendi.")

    def generate_full_report(self):
        print("--- KÜTÜPHANE TAM RAPORU ---")
        print(f"Toplam Kitap Sayısı: {len(self.books)}")
        print(f"Toplam Kullanıcı Sayısı: {len(self.users)}")
        print("\n--- En Popüler 3 Kitap ---")

        populer_kitaplar = popular_books_generator(self)
        for i, book in enumerate(populer_kitaplar):
            if i >= 3:
                break
            print(f"{i + 1}. {book['title']} - {len(book['borrowed_by'])} kez ödünç alındı.")

        print("\n--- 2020 Sonrası Kitaplar (Örnek Arama) ---")
        aranan_kitaplar = book_search_generator(self, {'year': 2021})
        for book in aranan_kitaplar:
            print(f"- {book['title']} ({book['year']})")
        print("--- RAPOR SONU ---")