class Book:
    def __init__(self, tittle, author):
        self.tittle = tittle
        self.author = author
        self.is_available = True
    def __str__(self):
        satus = "Available" if self.is_available else "Not Available"
        return f"{self.tittle} by {self.author} [{status}]"

class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)
        print(f"'{book.tittle}' added to the library.")

    def remove_book(self, tittle):
        for book in self.books:
            if book.tittle.lower() == title.lower():
                self.books.remove(book)
                print(f"'{title}' removed from the library.")
                return
        print(f"'{title}' not found in the library.")
    def search_book(self, tittle):
        for book in self.books:
            if book.tittle.lower() == title.lower():
                print(f"'{title}' not found.")
                return None
    def borrow_book(self, tittle):
        book = self.search_book(tittle)
    if book and book.is_available:
        book.is_available = False
        print(f"You borrowed '{book.tittle}'.")
    elif book:
        print(f"'{book.tittle}' is already borrowed.")
    def return_book(self, tittle):
        book = self.search_book(tittle)
        if book and not book.is_available:
            book.is_available = True
            print(f"You returned '{book.tittle}'.")
        elif book:
            print(f"'{book.tittle}' was not borrowed.")

lib = Library()
lib.add_book(Book("Python Bascis", "Jhon Doe"))
lib.add_book(Book("Data Science", "Jane Smith"))
lib.add_book(Book("Machine Learnig", "Alan Turing"))


while True:
    choice = int(input(' ' '
    ===== Library Menu ======
    1 -> Display All Books
    2 -> Add a Book
    3 -> Remove a Book
    4 -> Search a Book
    5 -> Borrow a Book
    6 -> Return a Book
    7 -> Exit
     Enter choice: '''))
if Choice == 1:
   print("\nLibrary Collection:")
   for b in lib.bboks:
        print(b)

elif Choice ==2:
     title = input("Enter book tittle:" )
     author = input("Enter author name: ")
     lib.add_book(Book(title, author)
                       
