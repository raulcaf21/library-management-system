# Kütüphane Yönetim Sistemi

Python ile geliştirilen terminal tabanlı örnek kütüphane uygulaması. Projede iki yapısal tasarım kalıbı kullanılır: **Composite** ve **Facade**.

## Özellikler

- Kitap ve kategori ekleme; kategori içinde alt kategori oluşturma
- Kitap adı veya yazar ile arama, sadece müsait kitapları filtreleme
- Üye kaydı ve üye başına aktif ödünç sayısı
- Kitap ödünç verme ve iade alma
- 14 günlük ödünç süresi ve üye başına en fazla 3 kitap
- Geciken kitapların listelenmesi; gecikmiş kitabı olan üyenin yeni ödünç almasının engellenmesi
- İade geçmişi ve kategori bazında kitap/müsaitlik sayımı

Uygulama eğitim amacıyla bellekte çalışır. Veriler program kapanınca silinir.

## Kullanım

Python 3.8 veya üzeri yeterlidir. Ek paket gerekmez.

```bash
python main.py
```

Başlangıçta beş örnek kitap ve iki örnek üye bulunur. Örneğin menüde 6'yı seçip K01 numaralı kitabı U01 numaralı üyeye verin. 8 ile aktif ödünçleri, 12 ile kategori durumunu görüntüleyin. 7 ile iade alın ve 11 ile geçmişi inceleyin.

Kategori yolları, örneğin `Bilim/Teknoloji` biçiminde yazılır; boş yol tüm kütüphaneyi temsil eder.

## Composite

`CatalogComponent`, `Book` ve `Category` ortak bir arayüzle çalışır. Bir kategori içinde hem kitap hem de başka kategoriler bulunabilir. `display()` ve `list_books()` işlemleri kategori ağacını özyinelemeli olarak dolaşır.

Decorator, tek nesneye davranış eklemek için onu sarar. Composite ise parça-bütün ilişkisini temsil eder.

## Facade

`LibraryFacade`, katalog, üye kaydı ve ödünç alt sistemlerinin işlemlerini tek noktada sunar.

Örnek:

```python
library.borrow_book("K01", "U01")
```

İstemci; kitabı bulma, üyeyi bulma, ödünç sınırını ve gecikmeyi kontrol etme, ödünç kaydını oluşturma ve kitap durumunu değiştirme gibi işlemlerin ayrıntılarını bilmez.

Adapter uyumsuz bir arayüzü beklenen arayüze dönüştürür. Facade birden fazla alt sistemin kullanımını basitleştirir.

## Dosyalar

| Dosya | Görevi |
|---|---|
| composite.py | Katalog bileşenleri ve kategori ağacı |
| services.py | Üye, ödünç kaydı, süre ve geçmiş |
| facade.py | Alt sistemleri birleştiren arayüz |
| main.py | Kullanıcı menüsü ve örnek veriler |
| test_library.py | Otomatik birim testleri |
| uml.png / uml.dot | UML diyagramı ve düzenlenebilir kaynağı |
| ornek_cikti.txt | Örnek terminal çıktısı |

## Testler

```bash
python -m unittest -v
```

21 test; kategori ağacı, arama, ödünç alma, iade, gecikme ve hatalı işlemleri kontrol eder. Testlerde sabit tarih kullanıldığı için sonuçlar çalıştırılan güne bağlı değildir.
