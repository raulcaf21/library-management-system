from abc import ABC, abstractmethod


class CatalogComponent(ABC):
    @abstractmethod
    def display(self, depth=0):
        """Katalog yapısını satırlar halinde döndür."""
        pass

    @abstractmethod
    def list_books(self):
        """Bu bileşenin içerdiği kitapları döndür."""
        pass


class Book(CatalogComponent):
    def __init__(self, book_id, title, author):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.available = True

    def display(self, depth=0):
        status = "Müsait" if self.available else "Ödünçte"
        return ["  " * depth + f"[{self.book_id}] {self.title} - {self.author} ({status})"]

    def list_books(self):
        return [self]


class Category(CatalogComponent):
    def __init__(self, name):
        self.name = name
        self._children = []

    def add(self, component):
        if not isinstance(component, CatalogComponent):
            raise TypeError("Yalnızca katalog bileşeni eklenebilir.")
        self._children.append(component)

    def display(self, depth=0):
        lines = ["  " * depth + f"{self.name}/"]
        for child in self._children:
            lines.extend(child.display(depth + 1))
        return lines

    def list_books(self):
        books = []
        for child in self._children:
            books.extend(child.list_books())
        return books

    def find_category(self, path):
        """Örnek: Bilim/Teknoloji. Boş yol mevcut kategoridir."""
        node = self
        for name in (part.strip() for part in path.split("/") if part.strip()):
            node = next((c for c in node._children
                         if isinstance(c, Category) and c.name == name), None)
            if node is None:
                return None
        return node

    def contains_category(self, name):
        return any(isinstance(c, Category) and c.name == name
                   for c in self._children)


class Catalog:
    """Katalog arama ve ekleme alt sistemi."""
    def __init__(self):
        self.root = Category("Kütüphane")

    def add_category(self, name, parent_path=""):
        parent = self.root.find_category(parent_path)
        name = name.strip()
        if parent is None:
            raise ValueError("Üst kategori bulunamadı.")
        if not name or "/" in name or parent.contains_category(name):
            raise ValueError("Geçersiz veya tekrarlanan kategori adı.")
        parent.add(Category(name))

    def add_book(self, book, category_path=""):
        category = self.root.find_category(category_path)
        if category is None:
            raise ValueError("Kategori bulunamadı.")
        if self.find_book(book.book_id) is not None:
            raise ValueError("Kitap numarası zaten kayıtlı.")
        category.add(book)

    def find_book(self, book_id):
        return next((book for book in self.root.list_books()
                     if book.book_id == book_id), None)

    def search(self, keyword):
        keyword = keyword.casefold()
        return [book for book in self.root.list_books()
                if keyword in book.title.casefold() or keyword in book.author.casefold()]
