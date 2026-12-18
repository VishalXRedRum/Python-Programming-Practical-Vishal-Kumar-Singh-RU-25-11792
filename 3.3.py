# Name: Vishal Kumar Singh  Roll No: RU-25-11792 Unit: 3  Question: 3.3
# OOP library management system

class Book:
    def __init__(self, title, author, isbn):
        self.title, self.author, self.isbn = title, author, isbn
        self.available = True

    @staticmethod
    def valid_isbn(isbn):
        return isbn.isdigit() and len(isbn) == 13

class Member:
    def __init__(self, name):
        self.name = name
        self.borrowed = []
        self.fine = 0

class Library:
    loan_days = 14

    def __init__(self):
        self.books = []
        self.log = []

    def add_book(self, book):
        self.books.append(book)

    def search(self, keyword):
        for book in self.books:
            if keyword.lower() in book.title.lower() or keyword.lower() in book.author.lower():
                print(book.title, "-", book.author, "- Available:", book.available)

    def issue(self, book, member):
        if book in self.books and book.available and len(member.borrowed) < 3:
            book.available = False
            member.borrowed.append(book)
            self.log.append(f"{member.name} borrowed {book.title}")
            print("Book issued")
        else:
            print("Book unavailable or borrowing limit reached")

    def return_book(self, book, member, days_kept):
        if book in member.borrowed:
            member.borrowed.remove(book)
            book.available = True
            late_days = max(0, days_kept - self.loan_days)
            member.fine += late_days * 2
            self.log.append(f"{member.name} returned {book.title}")
            print("Book returned; fine:", late_days * 2)
        else:
            print("This member did not borrow that book")

    @classmethod
    def set_loan_days(cls, days):
        cls.loan_days = days

library = Library()
member = Member("Aman")
book = Book("Python Basics", "Guido", "1234567890123")
library.add_book(book)
library.search("Python")
library.issue(book, member)
library.return_book(book, member, 20)
print("Member fine:", member.fine)
print("Transactions:", library.log)
