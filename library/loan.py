from datetime import datetime

class Loan:
    """Represents a borrowing event."""
    def __init__(self, book, member, date=None):
        self.book = book
        self.member = member
        self.date_borrowed = date if date else datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def to_dict(self):
        return {
            "book_id": self.book.book_id,
            "member_id": self.member._member_id,
            "date": self.date_borrowed
        }