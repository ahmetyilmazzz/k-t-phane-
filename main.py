from library import Library
def main():
    kutuphane = Library()
    try:
        kutuphane.load_from_file('library_data.json')
        print(">> Kayıtlı veriler yüklendi.")
    except FileNotFoundError:
        print(">> Kayıtlı veri bulunamadı. Yeni bir kütüphane ile başlıyoruz.")

    while True:
        print("\n=== ANA MENÜ ===")
        print("1: Kitap Ekle")
        print("2: Kullanıcı Ekle")
        print("3: Kitap Ödünç Al")
        print("4: Kitap İade Et")
        print("5: Tam Rapor Oluştur")
        print("6: Kaydet ve Çık")

        secim = input("Seçiminiz: ").strip()

        if secim == '1':
            # Kitap Ekle
            print("\n[Kitap Ekle]")
            isbn = input("ISBN: ").strip()
            title = input("Başlık: ").strip()
            author = input("Yazar: ").strip()
            year = input("Yıl: ").strip()
            copies_in = input("Adet (boş bırakılırsa 1): ").strip()
            try:
                copies = int(copies_in) if copies_in else 1
            except ValueError:
                print("Geçersiz adet değeri. 1 olarak ayarlanıyor.")
                copies = 1

            try:
                kutuphane.add_a_book(isbn=isbn, title=title, author=author, year=year, copies=copies)
                print(">> Kitap eklendi.")
            except TypeError:
                kutuphane.add_a_book(isbn, title)
                print(">> Kitap eklendi (minimal imza ile).")

        elif secim == '2':
            print("\n[Kullanıcı Ekle]")
            user_id = input("Kullanıcı ID: ").strip()
            name = input("Ad Soyad: ").strip()
            email = input("E-posta: ").strip()

            try:
                kutuphane.add_user(user_id=user_id, name=name, email=email)
            except TypeError:
                kutuphane.add_user(user_id, name)
            print(">> Kullanıcı eklendi.")

        elif secim == '3':
            print("\n[Kitap Ödünç Al]")
            user_id = input("Kullanıcı ID: ").strip()
            isbn = input("ISBN: ").strip()
            try:
                kutuphane.borrow_book(user_id=user_id, isbn=isbn)
            except TypeError:
                kutuphane.borrow_book(user_id, isbn)
            print(">> Ödünç alma işlemi tamam.")

        elif secim == '4':
            print("\n[Kitap İade Et]")
            user_id = input("Kullanıcı ID: ").strip()
            isbn = input("ISBN: ").strip()
            try:
                kutuphane.return_book(user_id=user_id, isbn=isbn)
            except TypeError:
                kutuphane.return_book(user_id, isbn)
            print(">> İade işlemi tamam.")

        elif secim == '5':
            print("\n[Tam Rapor]")
            rapor = kutuphane.generate_full_report()
            if rapor is not None:
                print(rapor)

        elif secim == '6':
            kutuphane.save_to_file('library_data.json')
            print("Sistem kapatılıyor.")
            break

        else:
            print("Geçersiz seçim. 1-6 arasında bir değer girin.")

if __name__ == "__main__":
    main()
