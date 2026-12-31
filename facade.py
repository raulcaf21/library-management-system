from composite import Book, Catalog
from services import MemberRegistry, LoanService


class LibraryFacade:
    """Menü ile katalog, üye ve ödünç alt sistemleri arasındaki arayüz."""

    def __init__(self):
        self._catalog = Catalog()
        self._members = MemberRegistry()
        self._loans = LoanService()

    def add_category(self, name, parent_path=""):
        self._catalog.add_category(name.strip(), parent_path)

    def add_book(self, book_id, title, author, category_path=""):
        book_id, title, author = book_id.strip(), title.strip(), author.strip()
        if not book_id or not title or not author:
            raise ValueError("Kitap bilgileri boş bırakılamaz.")
        book = Book(book_id, title, author)
        self._catalog.add_book(book, category_path)

    def register_member(self, member_id, name):
        member_id, name = member_id.strip(), name.strip()
        if not member_id or not name:
            raise ValueError("Üye bilgileri boş bırakılamaz.")
        self._members.register(member_id, name)

    def borrow_book(self, book_id, member_id, today=None):
        book, member = self._find_book_and_member(book_id, member_id)
        loan = self._loans.borrow(book, member, today)
        return (f"{book.title}, {member.name} adlı üyeye verildi. "
                f"Son iade: {loan.due_on:%d.%m.%Y}")

    def return_book(self, book_id, member_id, today=None):
        book, member = self._find_book_and_member(book_id, member_id)
        loan = self._loans.return_book(book, member, today)
        late_days = max(0, (loan.returned_on - loan.due_on).days)
        message = f"{book.title} iade alındı."
        if late_days:
            message += f" Gecikme: {late_days} gün."
        return message

    def search_books(self, keyword, only_available=False):
        books = self._catalog.search(keyword.strip())
        if only_available:
            books = [book for book in books if book.available]
        return [book.display()[0] for book in books]

    def display_catalog(self):
        return "\n".join(self._catalog.root.display())

    def category_summary(self, category_path=""):
        category = self._catalog.root.find_category(category_path)
        if category is None:
            raise ValueError("Kategori bulunamadı.")
        books = category.list_books()
        available = sum(1 for book in books if book.available)
        return (f"{category.name}: {len(books)} kitap | "
                f"Müsait: {available} | Ödünçte: {len(books) - available}")

    def list_members(self):
        result = []
        for member in self._members.list_members():
            count = len(self._loans.active_loans(member.member_id))
            result.append(f"[{member.member_id}] {member.name} - {count} kitap ödünçte")
        return result

    def active_loans(self, member_id=None):
        self._check_member(member_id)
        return [self._loan_text(loan) for loan in self._loans.active_loans(member_id)]

    def overdue_loans(self, today=None):
        return [self._loan_text(loan) for loan in self._loans.overdue_loans(today)]

    def loan_history(self, member_id=None):
        self._check_member(member_id)
        return [self._loan_text(loan) for loan in self._loans.history(member_id)]

    def _check_member(self, member_id):
        if member_id is not None and self._members.find(member_id) is None:
            raise ValueError("Üye bulunamadı.")

    def _find_book_and_member(self, book_id, member_id):
        book = self._catalog.find_book(book_id.strip())
        member = self._members.find(member_id.strip())
        if book is None:
            raise ValueError("Kitap bulunamadı.")
        if member is None:
            raise ValueError("Üye bulunamadı.")
        return book, member

    def _loan_text(self, loan):
        book = self._catalog.find_book(loan.book_id)
        member = self._members.find(loan.member_id)
        text = (f"[{book.book_id}] {book.title} - {member.name} "
                f"| Alış: {loan.borrowed_on:%d.%m.%Y} "
                f"| Son iade: {loan.due_on:%d.%m.%Y}")
        if loan.returned_on is not None:
            text += f" | İade: {loan.returned_on:%d.%m.%Y}"
        return text
