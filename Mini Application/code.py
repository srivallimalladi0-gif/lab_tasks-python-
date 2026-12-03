
class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)
        print(book, "added successfully")

    def display_books(self):
        print("Available Books:")
        for book in self.books:
            print(book)

lib = Library()

lib.add_book("Python")
lib.add_book("Java")
lib.add_book("C Programming")

lib.display_books()
