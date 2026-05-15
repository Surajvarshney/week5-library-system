from library_system.book import Book
from library_system.member import Member


class Library:
    def __init__(self):
        self.books = []
        self.members = []

    def add_book(self, title, author, isbn):
        book = Book(title, author, isbn)
        self.books.append(book)

    def add_member(self, name, member_id):
        member = Member(name, member_id)
        self.members.append(member)

    def search_book(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                return book
        return None

    def show_books(self):
        for book in self.books:
            print(book)