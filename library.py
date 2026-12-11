import json
import os
from book import Book


class Library:

    def __init__(self):
        self.books = {}
        self.load_books()

    # Load books from JSON file
    def load_books(self):
        if os.path.exists("books.json"):
            try:
                with open("books.json", "r") as file:
                    data = json.load(file)

                for item in data:
                    book = Book(
                        item["book_id"],
                        item["title"],
                        item["author"]
                    )

                    book.is_available = item["is_available"]
                    self.books[book.book_id] = book

            except (json.JSONDecodeError, KeyError, TypeError):
                print("Error: Invalid book data in JSON file.")

    # Save books into JSON file
    def save_books(self):
        data = []

        for book in self.books.values():
            data.append({
                "book_id": book.book_id,
                "title": book.title,
                "author": book.author,
                "is_available": book.is_available
            })

        with open("books.json", "w") as file:
            json.dump(data, file, indent=4)

    # Add book
    def add_book(self, book):
        if book.book_id in self.books:
            raise ValueError("Book ID already exists!")

        self.books[book.book_id] = book
        self.save_books()

        print("Book added successfully!")

    # Remove book
    def remove_book(self, book_id):
        if book_id not in self.books:
            raise ValueError("Book not found!")

        if not self.books[book_id].is_available:
            raise ValueError("Cannot remove a borrowed book!")

        del self.books[book_id]
        self.save_books()

        print("Book removed successfully!")

    # Search book
    def search_book(self, title):
        found = False

        for book in self.books.values():
            if title.lower() in book.title.lower():
                book.display_info()
                found = True

        if not found:
            print("Book not found!")

    # Display all books
    def display_books(self):
        if not self.books:
            print("No books available!")
            return

        for book in self.books.values():
            book.display_info()

    # Borrow book
    def borrow_book(self, book_id, user):
        if book_id not in self.books:
            raise ValueError("Book not found!")

        book = self.books[book_id]

        if not book.is_available:
            raise ValueError("Book is already borrowed!")

        book.is_available = False
        user.borrow_book(book)

        self.save_books()

        print("Book borrowed successfully!")

    # Return book
    def return_book(self, book_id, user):
        if book_id not in self.books:
            raise ValueError("Book not found!")

        book = self.books[book_id]

        if book.is_available:
            raise ValueError("Book is already available!")

        if book_id not in user.borrowed_books:
            raise ValueError("This user did not borrow this book!")

        book.is_available = True
        user.return_book(book)

        self.save_books()

        print("Book returned successfully!")

        # Display borrowed books
    def display_borrowed_books(self):
        borrowed_books = [
            book for book in self.books.values()
            if not book.is_available
        ]

        if not borrowed_books:
            print("No borrowed books found!")
            return

        print("\n--- BORROWED BOOKS ---")

        for book in borrowed_books:
            book.display_info()