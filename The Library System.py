class Book:

    def __init__(self, title,author):
        self.title = title
        self.author = author
        self.is_borrowed = False

    def borrow(self):
        if not self.is_borrowed:
            self.is_borrowed = True
            print(f"You have successfully borrowed '{self.title}' by '{self.author}'.")
        else:
            print(f"Sorry, '{self.title}' is currently borrowed.")

    def return_book(self):
        if self.is_borrowed:
            self.is_borrowed = False
            print(f"THank you for returning '{self.title}'.")
        else:
            print(f"'{self.title}' was not borrowed so it can't be returned.")

book1 = Book("Harry Potter and The Philosopher's Stone", "J.K. Rowling")
book2 = Book("A Good Girl's Guide To Murder", "Holly Jackson")
book3 = Book("Looking Glass-Girl", "Cathy Cassidy")

print("---Borrowing Books---")
book1.borrow()
book2.borrow()
book3.borrow()

print("\n---Returning Books---")
book1.return_book()
book2.return_book()

print("\n---Borrowing Again---")
book1.borrow()