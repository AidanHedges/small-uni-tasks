class Book:
    def __init__(self, title: str, author: str):
        self.title = title
        self.author = author

    def __str__(self):
        return f"{self.title} by {self.author}"


class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book: Book):
        self.books.append(book)

    def remove_book(self, book: Book):
        if book in self.books:
            self.books.remove(book)
        else:
            print("Book is not in the library.")


library = Library()
book = Book("1984", "George Orwell")
library.add_book(book)
print(*library.books, sep="\n")
library.remove_book(book)
print(library.books)
