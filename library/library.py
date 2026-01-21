import json
from .book import PhysicalBook, EBook
from .member import Member
from .loan import Loan
from .exceptions import BookNotFoundError, MemberNotFoundError, BookNotAvailableError

class Library:
    def __init__(self):
        self._books = {}
        self._members = {}
        self._loans = []

    def add_book(self, book):
        self._books[book.book_id] = book

    def add_member(self, member):
        self._members[member._member_id] = member

    def borrow_book(self, member_id, book_id):
        book = self._books.get(book_id)
        member = self._members.get(member_id)

        if not book: raise BookNotFoundError(f"Book ID {book_id} not found.")
        if not member: raise MemberNotFoundError(f"Member ID {member_id} not found.")

        if book.borrow():
            if member.borrow_book(book):
                self._loans.append(Loan(book, member))
                return f"Successfully borrowed {book._title}"
            else:
                book.return_book()
                return "Member already has this book."
        raise BookNotAvailableError(f"Book {book_id} is out of stock.")

    def return_book(self, member_id, book_id):
        book = self._books.get(book_id)
        member = self._members.get(member_id)
        if book and member and member.return_book(book):
            book.return_book()
            self._loans = [l for l in self._loans if not (l.book.book_id == book_id and l.member._member_id == member_id)]
            return True
        return False

    def get_all_books(self):
        if not self._books: return ["No books available."]
        return [str(b) for b in self._books.values()]

    def get_all_members(self):
        if not self._members: return ["No members registered."]
        return [str(m) for m in self._members.values()]

    def save_to_file(self, filename):
        data = {
            "books": [b.to_dict() for b in self._books.values()],
            "members": [m.to_dict() for m in self._members.values()],
            "loans": [l.to_dict() for l in self._loans]
        }
        with open(filename, 'w') as f:
            json.dump(data, f, indent=4)

    def load_from_file(self, filename):
        try:
            with open(filename, 'r') as f:
                data = json.load(f)
                for b in data['books']:
                    if b['type'] == "PhysicalBook":
                        self.add_book(PhysicalBook(b['id'], b['title'], b['author'], b['available_copies']))
                    else:
                        self.add_book(EBook(b['id'], b['title'], b['author'], b['file_size_mb']))
                for m in data['members']:
                    self.add_member(Member(m['member_id'], m['name']))
                for l in data['loans']:
                    book = self._books[l['book_id']]
                    member = self._members[l['member_id']]
                    self._loans.append(Loan(book, member, l['date']))
                    member._borrowed_books.append(book)
        except FileNotFoundError:
            pass