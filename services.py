from dataclasses import dataclass
from datetime import date, timedelta
from typing import Optional


@dataclass
class Member:
    member_id: str
    name: str


class MemberRegistry:
    def __init__(self):
        self._members = {}

    def register(self, member_id, name):
        if member_id in self._members:
            raise ValueError("Bu üye numarası zaten kullanılıyor.")
        self._members[member_id] = Member(member_id, name)

    def find(self, member_id):
        return self._members.get(member_id)

    def list_members(self):
        return list(self._members.values())


@dataclass
class Loan:
    book_id: str
    member_id: str
    borrowed_on: date
    due_on: date
    returned_on: Optional[date] = None

    def overdue(self, today):
        return self.returned_on is None and today > self.due_on


class LoanService:
    LOAN_DAYS = 14
    MAX_BOOKS = 3

    def __init__(self):
        self._loans = {}
        self._history = []

    def borrow(self, book, member, today=None):
        today = today or date.today()
        if not book.available:
            raise ValueError("Bu kitap zaten ödünç verilmiş.")
        member_loans = self.active_loans(member.member_id)
        if len(member_loans) >= self.MAX_BOOKS:
            raise ValueError("Bir üye en fazla 3 kitap ödünç alabilir.")
        if any(loan.overdue(today) for loan in member_loans):
            raise ValueError("Üyenin gecikmiş kitabı var.")
        loan = Loan(book.book_id, member.member_id, today,
                    today + timedelta(days=self.LOAN_DAYS))
        self._loans[book.book_id] = loan
        book.available = False
        return loan

    def return_book(self, book, member, today=None):
        today = today or date.today()
        loan = self._loans.get(book.book_id)
        if loan is None or loan.member_id != member.member_id:
            raise ValueError("Bu üyeye ait ödünç kaydı bulunamadı.")
        if today < loan.borrowed_on:
            raise ValueError("İade tarihi ödünç tarihinden önce olamaz.")
        loan.returned_on = today
        self._history.append(loan)
        del self._loans[book.book_id]
        book.available = True
        return loan

    def active_loans(self, member_id=None):
        loans = list(self._loans.values())
        if member_id is not None:
            loans = [loan for loan in loans if loan.member_id == member_id]
        return loans

    def overdue_loans(self, today=None):
        today = today or date.today()
        return [loan for loan in self.active_loans() if loan.overdue(today)]

    def history(self, member_id=None):
        if member_id is None:
            return list(self._history)
        return [loan for loan in self._history if loan.member_id == member_id]
