class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.is_issued = False

    def __str__(self):
        return f"{self.title} by {self.author}"


class Member:
    def __init__(self, name):
        self.name = name
        self.borrowed_books = []


class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def issue_book(self, book, member):
        if book.is_issued:
            print("Book already issued")
        else:
            book.is_issued = True
            member.borrowed_books.append(book)
            print("Book issued successfully")

    def return_book(self, book, member):
        if book in member.borrowed_books:
            book.is_issued = False
            member.borrowed_books.remove(book)
            print("Book returned successfully")
        else:
            print("This member has not borrowed this book")

    def show_books(self):
        for book in self.books:
            status = "Issued" if book.is_issued else "Available"
            print(book, "-", status)


library = Library()

book1 = Book("Python Basics", "John")
book2 = Book("OOP in Python", "James")

member1 = Member("Asha")

library.add_book(book1)
library.add_book(book2)

library.issue_book(book1, member1)
library.return_book(book1, member1)

library.show_books()