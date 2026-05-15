from library_system.library import Library

library = Library()

# Add Books
library.add_book("Python Basics", "John", "101")
library.add_book("Data Structures", "Mike", "102")

# Add Member
library.add_member("Aman", 1)

print("\nAll Books:")
library.show_books()

# Borrow
member = library.members[0]
book = library.search_book("Python Basics")

member.borrow_book(book)

print("\nAfter Borrowing:")
library.show_books()

# Return
member.return_book(book)

print("\nAfter Returning:")
library.show_books()