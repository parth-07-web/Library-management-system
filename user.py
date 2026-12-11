class Person:
    def __init__(self, name):
        self.name = name


class User(Person):
    def __init__(self, user_id, name):
        super().__init__(name)
        self.user_id = user_id
        self.borrowed_books = []

    def borrow_book(self, book):
        self.borrowed_books.append(book.book_id)

    def return_book(self, book):
        self.borrowed_books.remove(book.book_id)