class Book:
    def __init__(self, title, author, is_borrowed=False):
        self.title = title
        self.author = author
        self.is_borrowed = is_borrowed

    def borrow(self):
        if not self.is_borrowed:
            self.is_borrowed = True
            print(f"You have borrowed '{self.title}' by {self.author}.")
        else:
            print(f"'{self.title}' is currently borrowed and unavailable.")

    def return_book(self):
        if self.is_borrowed:
            self.is_borrowed = False
            print(f"You have returned '{self.title}' by {self.author}.")
        else:
            print(f"'{self.title}' is already available in the library.")

    def __str__(self):
        status = "Borrowed" if self.is_borrowed else "Available"
        return f"'{self.title}' by {self.author} [{status}]"

book1 = Book("1984", "George Orwell")
book2 = Book("To Kill a Mockingbird", "Harper Lee")
book3 = Book("The Hobbit", "J.R.R. Tolkien")

print("--- Initial Status ---")
for book in (book1, book2, book3):
    print(book)

print("\n--- Borrowing Books ---")
book1.borrow()
book2.borrow()
book1.borrow() 

print("\n--- Returning Books ---")
book1.return_book()
book3.return_book()

print("\n--- Final Status ---")
for book in (book1, book2, book3):
    print(book)
