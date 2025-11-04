class Library: 
    def __init__(self): 
        self.books = []          # Available books 
        self.borrowed_books = {} # Track borrowed books 
 
    def addBook(self, book): 
        if book not in self.books: 
            self.books.append(book) 
            print(f" '{book}' added to library.") 
        else: 
            print(f" '{book}' is already in the library.") 
 
    def showBooks(self): 
        if not self.books: 
            print(" No books available in the library right now.") 
        else: 
            print("\n Available books:") 
            for book in self.books: 
                print(f" - {book}") 
 
    def borrowBook(self, book, user): 
        if book in self.books: 
            self.books.remove(book) 
            self.borrowed_books[book] = user 
            print(f" {user} borrowed '{book}'.") 
        else: 
            print(f" '{book}' is not available.") 
 
    def returnBook(self, book, user): 
        if book in self.borrowed_books and self.borrowed_books[book] == user: 
            self.books.append(book) 
            del self.borrowed_books[book] 
            print(f" {user} returned '{book}'.") 
        else: 
            print(f" '{book}' was not borrowed by {user}.") 
 
library = Library() 
  
library.addBook("Learning Python") 
library.addBook("Python Crash Course") 
library.addBook("Fluent Python") 
library.addBook("Automate the Boring Stuff with Python") 
library.addBook("Effective Python") 
 
while True: 
    print("\n===== Library Menu =====") 
    print("1. Show available books") 
    print("2. Add a new book") 
    print("3. Borrow a book") 
    print("4. Return a book") 
    print("5. Exit") 
 
    choice = input("Enter your choice (1-5): ").strip() 
 
    if choice == "1": 
        library.showBooks() 
 
    elif choice == "2": 
        book = input("Enter book name to add: ").title().strip() 
        library.addBook(book) 
 
    elif choice == "3": 
        book = input("Enter book name to borrow: ").title().strip() 
        user = input("Enter your name: ").title().strip() 
        library.borrowBook(book, user) 
 
    elif choice == "4": 
        book = input("Enter book name to return: ").title().strip() 
        user = input("Enter your name: ").title().strip() 
        library.returnBook(book, user) 
 
    elif choice == "5": 
        print(" Thank You!") 
        break 
 
    else: 
        print("Invalid choice, please try again.") 