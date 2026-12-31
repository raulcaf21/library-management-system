import unittest
from datetime import date, timedelta
from composite import Category, Book
from main import create_demo_library


class CompositeTests(unittest.TestCase):
    def test_nested_category(self):
        root = Category("Kütüphane")
        science = Category("Bilim")
        technology = Category("Teknoloji")
        book = Book("K1", "Python", "Yazar")
        root.add(science)
        science.add(technology)
        technology.add(book)
        self.assertEqual(root.list_books(), [book])
        self.assertEqual(root.find_category("Bilim/Teknoloji"), technology)
        self.assertIn("Python", root.display()[-1])

    def test_empty_category(self):
        self.assertEqual(Category("Boş").list_books(), [])


class LibraryTests(unittest.TestCase):
    def setUp(self):
        self.lib = create_demo_library()
        self.today = date(2026, 12, 30)

    def borrow(self, book="K01", member="U01"):
        return self.lib.borrow_book(book, member, self.today)

    def test_search(self):
        self.assertIn("Python", self.lib.search_books("python")[0])

    def test_borrow_due_date(self):
        self.assertIn("13.01.2027", self.borrow())
        self.assertEqual(len(self.lib.active_loans()), 1)
        self.assertIn("Ödünçte", self.lib.search_books("python")[0])

    def test_available_search(self):
        self.borrow()
        self.assertEqual(self.lib.search_books("python", True), [])

    def test_return_and_history(self):
        self.borrow()
        self.lib.return_book("K01", "U01", self.today + timedelta(days=2))
        self.assertEqual(self.lib.active_loans(), [])
        self.assertIn("Müsait", self.lib.search_books("python")[0])
        self.assertIn("01.01.2027", self.lib.loan_history("U01")[0])

    def test_duplicate_borrow(self):
        self.borrow()
        with self.assertRaises(ValueError):
            self.borrow("K01", "U02")

    def test_wrong_member_return(self):
        self.borrow()
        with self.assertRaises(ValueError):
            self.lib.return_book("K01", "U02", self.today)
        self.assertEqual(len(self.lib.active_loans()), 1)

    def test_missing_book_and_member(self):
        with self.assertRaises(ValueError):
            self.borrow("X", "U01")
        with self.assertRaises(ValueError):
            self.borrow("K01", "X")

    def test_limit(self):
        for book in ("K01", "K02", "K03"):
            self.borrow(book)
        with self.assertRaises(ValueError):
            self.borrow("K04")
        self.borrow("K04", "U02")

    def test_overdue_boundary(self):
        self.borrow()
        self.assertEqual(self.lib.overdue_loans(self.today + timedelta(days=14)), [])
        self.assertEqual(len(self.lib.overdue_loans(self.today + timedelta(days=15))), 1)

    def test_overdue_blocks_borrow(self):
        self.borrow()
        with self.assertRaises(ValueError):
            self.lib.borrow_book("K02", "U01", self.today + timedelta(days=15))

    def test_late_return(self):
        self.borrow()
        result = self.lib.return_book("K01", "U01", self.today + timedelta(days=17))
        self.assertIn("3 gün", result)
        self.assertEqual(self.lib.overdue_loans(self.today + timedelta(days=17)), [])

    def test_return_before_borrow(self):
        self.borrow()
        with self.assertRaises(ValueError):
            self.lib.return_book("K01", "U01", self.today - timedelta(days=1))

    def test_borrow_again_after_return(self):
        self.borrow()
        self.lib.return_book("K01", "U01", self.today)
        self.borrow("K01", "U02")
        self.assertEqual(len(self.lib.loan_history()), 1)

    def test_category_summary(self):
        self.borrow()
        self.assertEqual(self.lib.category_summary("Bilim"),
                         "Bilim: 2 kitap | Müsait: 1 | Ödünçte: 1")

    def test_add_category_and_book(self):
        self.lib.add_category("Sanat")
        self.lib.add_book("K06", "Resim", "Yazar", "Sanat")
        self.assertIn("Resim", self.lib.display_catalog())

    def test_invalid_category(self):
        with self.assertRaises(ValueError):
            self.lib.add_book("K06", "Resim", "Yazar", "Olmayan")

    def test_duplicate_book_and_member(self):
        with self.assertRaises(ValueError):
            self.lib.add_book("K01", "Tekrar", "Yazar")
        with self.assertRaises(ValueError):
            self.lib.register_member("U01", "Tekrar")

    def test_member_list(self):
        self.borrow()
        self.assertIn("1 kitap ödünçte", self.lib.list_members()[0])

    def test_member_filter(self):
        self.borrow()
        self.borrow("K02", "U02")
        self.assertEqual(len(self.lib.active_loans("U02")), 1)
        self.assertIn("K02", self.lib.active_loans("U02")[0])


if __name__ == "__main__":
    unittest.main()
