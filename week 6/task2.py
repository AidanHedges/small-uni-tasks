class Book:
    def __init__(self, title: str, author: str, pages: int, price: float):
        self.title = title
        self.author = author
        self.pages = pages
        self.price = price

    def book_info(self):
        print(f"Title: {self.title}")
        print(f"Author: {self.author}")
        print(f"Pages: {self.pages}")
        print(f"Price: GBP {self.price:.2f}")

    def apply_discount(self, discount: float):
        if 0 <= discount <= 100:
            self.price *= (100 - discount) / 100
        else:
            print("Discount must be between 0 and 100.")


book = Book("The Hobbit", "J. R. R. Tolkien", 310, 12.99)
book.apply_discount(10)
book.book_info()
