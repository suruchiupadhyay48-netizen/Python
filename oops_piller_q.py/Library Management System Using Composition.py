#  Library Management System Using Composition
# Create a class named Book with attributes title, author, and is_available.
# Create a class named Library that stores a collection of Book objects.
# Requirements:
# • Add books using add_book(book).
# • Display all available books using show_available_books().
# • Borrow a book using borrow_book(title); mark it unavailable if it exists and is available.
# • Return a book using return_book(title); mark it available again.
# • Display a helpful message if a book is missing or already borrowed.

class Book:
    def __init__(self,title,author,is_available):
        self.title=title
        self.author=author
        self.is_available=is_available

class Library:
    def __init__(self):
        self.books = []
    #add book
    def add_book(self,book):
        self.books.append(book)
        print(book.title,"Book added successfully")

    #show available books
    def show_availble_books(self):
        found = False

        for book in self.books:
            if book.is







b1=Book()