class Book:

    def __init__(self, title, author, total_copies):

        self.title = title
        self.author = author
        self.total_copies = total_copies
        self.borrowed_copies = 0


    def available_copies(self):

        return self.total_copies - self.borrowed_copies


    def borrow_book(self):

        if self.available_copies() > 0:

            self.borrowed_copies += 1
            print("Book borrowed successfully")

        else:
            print("No copies available")


    def return_book(self):

        if self.borrowed_copies > 0:

            self.borrowed_copies -= 1
            print("Book returned successfully")

        else:
            print("No borrowed books")


    def display_info(self):

        print("\nTitle:", self.title)
        print("Author:", self.author)
        print("Total Copies:", self.total_copies)
        print("Borrowed Copies:", self.borrowed_copies)
        print("Available Copies:", self.available_copies())


books = []


for i in range(3):

    title = input("Enter title: ")
    author = input("Enter author: ")
    total = int(input("Enter total copies: "))

    book = Book(title, author, total)

    books.append(book)


while True:

    print("\n1. Display Books")
    print("2. Borrow Book")
    print("3. Return Book")
    print("4. Exit")

    choice = input("Enter choice: ")


    if choice == "1":

        for book in books:
            book.display_info()


    elif choice == "2":

        name = input("Enter book title: ")

        for book in books:

            if book.title == name:
                book.borrow_book()


    elif choice == "3":

        name = input("Enter book title: ")

        for book in books:

            if book.title == name:
                book.return_book()


    elif choice == "4":

        break


    else:
        print("Invalid choice")