"""
Module 3 Project: Library Management System
library_system.py — Database models and query functions

Your job: Implement the SQLAlchemy models and all functions marked with # TODO.
"""

from sqlalchemy import create_engine, String, Integer, Boolean, ForeignKey, Table, Column, Date, func
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship, Session
from datetime import date, timedelta
from typing import Optional

engine = create_engine("sqlite:///library.db", echo=False)

class Base(DeclarativeBase):
    pass

# TODO: Create the association table for Book <-> Genre (many-to-many)
# book_genres = Table(
#     "book_genres",
#     Base.metadata,
#     Column("book_id",  Integer, ForeignKey("books.id"),  primary_key=True),
#     Column("genre_id", Integer, ForeignKey("genres.id"), primary_key=True),
# )
book_genres = Table(#creates the association table between book and genre
        "book_genres",
        Base.metadata,
        Column("book_id", Integer, ForeignKey("books.id"), primary_key=True),
        Column("genre_id", Integer, ForeignKey("genres.id"), primary_key=True),
    )

# TODO: Implement the Author model
# Attributes: id (PK), name (required), bio (optional)
class Author(Base):#implements the author model
    __tablename__ = "authors"
    # TODO: define columns
    pass
    id: Mapped[int] = mapped_column(primary_key=True)#maps id
    name: Mapped[str] = mapped_column(nullable=False)#maps name - is required
    bio: Mapped[Optional[str]] = mapped_column()#maps bio - is optional

    books: Mapped[list["Book"]] = relationship(back_populates="author")

# TODO: Implement the Genre model
# Attributes: id (PK), name (required, unique)
class Genre(Base):#implements the genre model
    __tablename__ = "genres"
    # TODO: define columns
    pass
    id: Mapped[int] = mapped_column(primary_key=True) #maps id
    name: Mapped[str] = mapped_column(nullable=False, unique=True) #maps name - is unique and required

    books: Mapped[list["Book"]] = relationship(
        secondary=book_genres,
        back_populates="genres"
    )

# TODO: Implement the Book model
# Attributes: id (PK), title (required), isbn (unique, required),
#             published_year (optional), author_id (FK), available (bool, default True)
# Relationships: author (many-to-one), genres (many-to-many via book_genres)
class Book(Base):
    __tablename__ = "books"
    # TODO: define columns and relationships
    pass
    id: Mapped[int] = mapped_column(primary_key=True)#maps id
    title: Mapped[str] = mapped_column(nullable=False)#maps title - is required
    isbn: Mapped[str] = mapped_column(nullable=False, unique=True)#maps isbn number - is unqiue and required
    published_year: Mapped[int] = mapped_column(nullable=True)#maps published year - is nullable
    author_id: Mapped[int] = mapped_column(ForeignKey("authors.id")) #maps author id 
    available: Mapped[bool] = mapped_column(default=True)#maps available - default is set to True

    author: Mapped["Author"] = relationship(back_populates="books")

    genres: Mapped[list["Genre"]] = relationship(
        secondary=book_genres,
        back_populates="books"
    )


# TODO: Implement the Borrower model
# Attributes: id (PK), name (required), email (unique, required), phone (optional)
class Borrower(Base):
    __tablename__ = "borrowers"
    # TODO: define columns
    pass
    id: Mapped[int] = mapped_column(primary_key=True)#maps id
    name: Mapped[str] = mapped_column(nullable=False)#maps name - is required
    email: Mapped[str] = mapped_column(nullable=False, unique=True) #maps email - is unique and required
    phone: Mapped[str | None] = mapped_column(nullable=True)#maps phone - is optional

# TODO: Implement the Checkout model
# Attributes: id (PK), book_id (FK), borrower_id (FK),
#             checkout_date (date), due_date (date), return_date (date, nullable)
# Relationships: book, borrower
class Checkout(Base):
    __tablename__ = "checkouts"
    # TODO: define columns and relationships
    pass
    id: Mapped[int] = mapped_column(primary_key=True)#maps id
    book_id: Mapped[int] = mapped_column(ForeignKey("books.id")) #maps book id 
    borrower_id: Mapped[int] = mapped_column(ForeignKey("borrowers.id")) #maps borrower id
    checkout_date: Mapped[date] = mapped_column(Date) #maps checkout date
    due_date: Mapped[date] = mapped_column(Date) #maps due date
    return_date: Mapped[date | None] = mapped_column(Date, nullable=True) #maps return date

    book: Mapped["Book"] = relationship()
    borrower: Mapped["Borrower"] = relationship()

def init_db():
    """Create all database tables. Call this before using any other functions."""
    # TODO: Base.metadata.create_all(engine)
    pass
    Base.metadata.create_all(engine)
    print("\nTables created successfully!")



# ============================================================
# CRUD FUNCTIONS — implement each one
# ============================================================

def add_author(name: str, bio: str = None):
    """Add a new author. Returns the created Author object."""
    # TODO: open Session, create Author, add + commit, return it
    pass
    with Session(engine) as session:
        author = Author(name=name,bio=bio)
        session.add(author)
        session.commit()
        session.refresh(author)  # Populates the auto-generated id
        print(f"  Created: {author} (id={author.id})")
        return author

def add_book(title: str, isbn: str, author_id: int,
             published_year: int = None, genre_names: list = None):
    """
    Add a new book. Assigns genres by name (creates genre if it doesn't exist yet).
    Returns the created Book object.
    """
    # TODO: implement
    pass
    with Session(engine) as session:
            book = Book(title=title,isbn=isbn, author_id=author_id, published_year=published_year)

            for genre_name in genre_names or []:
                genre = session.query(Genre).filter_by(name=genre_name).first()

                if genre is None:
                    genre = Genre(name=genre_name)
                    session.add(genre)

                book.genres.append(genre)
            session.add(book)
            session.commit()
            session.refresh(book)  # Populates the auto-generated id
            print(f"  Created: {book} (id={book.id})")
            return book

def add_borrower(name: str, email: str, phone: str = None):
    """Register a new borrower. Returns the created Borrower object."""
    # TODO: implement
    pass
    with Session(engine) as session: #create the session
        borrower = Borrower(name=name, email=email, phone=phone)#define borrower
        session.add(borrower)#add the borrower
        session.commit()#commit the changes
        session.refresh(borrower)
        print(f"Created Borrower: {borrower} (id = {borrower.id})") #print the borrower
        return borrower
    

def checkout_book(book_id: int, borrower_id: int, days: int = 14):
    """
    Check out a book. Sets book.available = False. due_date = today + days.
    Raises ValueError if the book is not available.
    Returns the created Checkout object.
    """
    # TODO: implement
    pass
    with Session(engine) as session: #creates the session
        book = session.get(Book, book_id)
        if book is None:#value error if the book isnt found
                    raise ValueError("Book not found.")
        if not book.available:#value error if the book is not available
            raise ValueError("Book is not available. Please try again later")
        today = date.today() #finds todays date
        due_date = today + timedelta(days=days) #calculates the due date

        checkout_book = Checkout(book_id=book_id,borrower_id=borrower_id, checkout_date=today, due_date=due_date)#checks the book out
        book.available = False #sets the book as checked out

        session.add(checkout_book) 
        session.commit()
        session.refresh(checkout_book)
        return checkout_book

        
def return_book(checkout_id: int):
    """
    Return a book. Sets book.available = True, sets return_date = today.
    Returns the updated Checkout object.
    """
    # TODO: implement
    pass
    with Session(engine) as session: #creates the session
            checkout = session.get(Checkout, checkout_id)
    
            if checkout is None:
                raise ValueError("checkout not found.")

            book = checkout.book

            if book.available:
                raise ValueError("Book is not currently checked out.")

            today = date.today()
            checkout.return_date = today
            book.available = True

            session.commit()
            session.refresh(checkout)

            return checkout
            
    

# ============================================================
# QUERY FUNCTIONS
# ============================================================

def find_books_by_author(author_name: str) -> list:
    """Return all books whose author name contains author_name (case-insensitive)."""
    # TODO: implement — use LIKE or ilike for partial matching
    pass
    with Session(engine) as session:
        books = (
            session.query(Book)
            .join(Author)
            .filter(Author.name.ilike(f"%{author_name}%"))
            .all()
        )

        return books

def get_overdue_books() -> list:
    """Return all Checkout objects where due_date < today and return_date is None."""
    # TODO: implement
    pass
    with Session(engine) as session:
        today = date.today()

        overdue = (
            session.query(Checkout)
            .filter(
                Checkout.due_date < today,
                Checkout.return_date.is_(None)
            )
            .all()
        )

        return overdue

def get_popular_genres(limit: int = 3) -> list:
    """Return the top `limit` genres by checkout count."""
    # TODO: implement — needs a join through Book to Checkout
    pass
    with Session(engine) as session:
        popular = (
            session.query(
                Genre,
                func.count(Checkout.id).label("checkout_count")
            )
            .join(Genre.books)
            .join(Checkout)
            .group_by(Genre.id)
            .order_by(func.count(Checkout.id).desc())
            .limit(limit)
            .all()
        )

        return popular


def get_available_books() -> list:
    """Return all Book objects where available == True."""
    # TODO: implement
    pass
    with Session(engine) as session:
        books = (
            session.query(Book)
            .filter(Book.available == True)
            .all()
        )

        return books