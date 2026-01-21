class Member:
    """Represents a library member."""
    def __init__(self, member_id, name):
        self._member_id = member_id
        self._name = name
        self._borrowed_books = [] # List of Book objects

    def borrow_book(self, book):
        if book in self._borrowed_books:
            return False
        self._borrowed_books.append(book)
        return True

    def return_book(self, book):
        if book in self._borrowed_books:
            self._borrowed_books.remove(book)
            return True
        return False

    def to_dict(self):
        return {
            "member_id": self._member_id,
            "name": self._name,
            "borrowed_book_ids": [b.book_id for b in self._borrowed_books]
        }

    def __str__(self):
        return f"Member: {self._name} (ID: {self._member_id})"