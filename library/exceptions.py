class LibraryError(Exception):
    """Base class for library exceptions."""
    pass

class BookNotFoundError(LibraryError):
    """Raised when a book is not found."""
    pass

class MemberNotFoundError(LibraryError):
    """Raised when a member is not found."""
    pass

class BookNotAvailableError(LibraryError):
    """Raised when a book has no available copies."""
    pass