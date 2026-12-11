from book import Book
from user import User
from library import Library


library = Library()

user = User(1, "Parth")


while True:

    print("\n--- LIBRARY MANAGEMENT SYSTEM ---")

    print("1. Add Book")
    print("2. Remove Book")
    print("3. Search Book")
    print("4. Display All Books")
    print("5. Borrow Book")
    print("6. Return Book")
    print("7. view borrow books")
    print("8. Exit")

    choice = input("Enter your choice: ")

    try:

        if choice == "1":

            book_id = int(input("Enter Book ID: "))
            title = input("Enter Book Title: ")
            author = input("Enter Author Name: ")

            book = Book(book_id, title, author)

            library.add_book(book)

        elif choice == "2":

            book_id = int(input("Enter Book ID: "))

            library.remove_book(book_id)

        elif choice == "3":

            title = input("Enter Book Title: ")

            library.search_book(title)

        elif choice == "4":

            library.display_books()

        elif choice == "5":

            book_id = int(input("Enter Book ID: "))

            library.borrow_book(book_id, user)

        elif choice == "6":

            book_id = int(input("Enter Book ID: "))

            library.return_book(book_id, user)

        elif choice == "7":

            library.display_borrowed_books()

        elif choice == "8":

            print("Thank you for using Library Management System!")
            break

        else:

            print("Invalid choice! Please try again.")

    except ValueError as e:

        print("Error:", e)