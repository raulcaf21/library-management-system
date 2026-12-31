from facade import LibraryFacade


def create_demo_library():
    library = LibraryFacade()
    library.add_category("Bilim")
    library.add_category("Teknoloji", "Bilim")
    library.add_category("Edebiyat")
    library.add_category("Roman", "Edebiyat")
    library.add_category("Tarih")
    library.add_book("K01", "Python Temelleri", "Örnek Yazar", "Bilim/Teknoloji")
    library.add_book("K02", "Algoritmaya Giriş", "Örnek Yazar", "Bilim/Teknoloji")
    library.add_book("K03", "Küçük Prens", "Antoine de Saint-Exupéry", "Edebiyat/Roman")
    library.add_book("K04", "İnce Memed", "Yaşar Kemal", "Edebiyat/Roman")
    library.add_book("K05", "Nutuk", "Mustafa Kemal Atatürk", "Tarih")
    library.register_member("U01", "Deniz Kaya")
    library.register_member("U02", "Ece Yılmaz")
    return library


def read(prompt):
    return input(prompt).strip()


def show_rows(rows):
    if not rows:
        print("Kayıt bulunamadı.")
    for row in rows:
        print(row)


def main():
    library = create_demo_library()
    while True:
        print("""
=== KÜTÜPHANE YÖNETİM SİSTEMİ ===
 1. Kataloğu göster
 2. Kitap ara
 3. Kategori ekle
 4. Kitap ekle
 5. Üye kaydet
 6. Kitap ödünç ver
 7. Kitap iade al
 8. Aktif ödünçleri göster
 9. Üyeleri listele
10. Gecikmiş kitaplar
11. Ödünç işlem geçmişi
12. Kategori istatistikleri
 0. Çıkış
""")
        try:
            choice = read("Seçim: ")
            if choice == "1":
                print(library.display_catalog())
            elif choice == "2":
                keyword = read("Kitap adı veya yazar: ")
                available = read("Yalnızca müsait kitaplar? (e/h): ").lower()
                show_rows(library.search_books(keyword, available == "e"))
            elif choice == "3":
                name = read("Kategori adı: ")
                path = read("Üst kategori yolu (kök ise boş): ")
                library.add_category(name, path)
                print("Kategori eklendi.")
            elif choice == "4":
                book_id = read("Kitap no: ")
                title = read("Kitap adı: ")
                author = read("Yazar: ")
                path = read("Kategori yolu: ")
                library.add_book(book_id, title, author, path)
                print("Kitap eklendi.")
            elif choice == "5":
                library.register_member(read("Üye no: "), read("Ad soyad: "))
                print("Üye kaydedildi.")
            elif choice == "6":
                print(library.borrow_book(read("Kitap no: "), read("Üye no: ")))
            elif choice == "7":
                print(library.return_book(read("Kitap no: "), read("Üye no: ")))
            elif choice == "8":
                member_id = read("Üye no (tümü için boş): ")
                show_rows(library.active_loans(member_id or None))
            elif choice == "9":
                show_rows(library.list_members())
            elif choice == "10":
                show_rows(library.overdue_loans())
            elif choice == "11":
                member_id = read("Üye no (tümü için boş): ")
                show_rows(library.loan_history(member_id or None))
            elif choice == "12":
                path = read("Kategori yolu (tüm katalog için boş): ")
                print(library.category_summary(path))
            elif choice == "0":
                print("Program kapatıldı.")
                break
            else:
                print("Geçersiz seçim.")
        except ValueError as error:
            print("Hata:", error)
        except (EOFError, KeyboardInterrupt):
            break


if __name__ == "__main__":
    main()
