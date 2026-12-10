class Library:
    def __init__(self):
        self.books = {}

    def add_book(self):
        title = input("Enter book title: ")
        author = input("Enter author: ")
        self.books[title] = [author, 1]
        print("Book added successfully!")

    def search_book(self):
        title = input("Enter book title: ")
        if title in self.books:
            print("Title:", title)
            print("Author:", self.books[title][0])
            print("Available:", self.books[title][1])
        else:
            print("Book not found!")

    def issue_book(self):
        title = input("Enter book title: ")
        if title in self.books and self.books[title][1] > 0:
            self.books[title][1] -= 1
            print("Book issued successfully!")
        else:
            print("Book not available!")

    def return_book(self):
        title = input("Enter book title: ")
        if title in self.books:
            self.books[title][1] += 1
            print("Book returned successfully!")
        else:
            print("Book not found!")

library = Library()

while True:
    print("\n--- LIBRARY MENU ---")
    print("1. Add Book")
    print("2. Search Book")
    print("3. Issue Book")
    print("4. Return Book")
    print("5. Exit")
    choice = int(input("Enter your choice: "))

    if choice == 1:
        library.add_book()
    elif choice == 2:
        library.search_book()
    elif choice == 3:
        library.issue_book()
    elif choice == 4:
        library.return_book()
    elif choice == 5:
        print("Thank you!")
        break
    else:
        print("Invalid choice!")