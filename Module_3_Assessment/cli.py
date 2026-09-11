"""
Module 3 Project: Library Management System
cli.py — Command-line interface

Your job: Implement each menu handler function below.
The main menu loop is already provided — just fill in the handlers.
"""

from library_system import (
    init_db, add_author, add_book, add_borrower,
    checkout_book, return_book, find_books_by_author,
    get_overdue_books, get_popular_genres, get_available_books
)


def menu_add_book():
    """Prompt for book details and add to the database."""
    # TODO: Use input() to collect title, isbn, author name, year, genres
    # Tip: You may need to add the author first if they don't exist
    # TODO: Call add_book() and print a confirmation message
    pass
    title = input("Enter book title: ").strip()
    isbn = input("Enter ISBN: ").strip()
    author_name = input("Enter author name: ").strip()

    year_input = input("Enter published year (optional): ").strip()
    year = int(year_input) if year_input else None

    genres_input = input("Enter genres separated by commas: ").strip()
    genres = [genre.strip() for genre in genres_input.split(",")]

    author = add_author(author_name)

    book = add_book(
        title=title,
        isbn=isbn,
        author_id=author.id,
        published_year=year,
        genre_names=genres
    )

    print(f"Book added successfully! ID: {book.id}")
    


def menu_add_borrower():
    """Prompt for borrower details and register in the database."""
    # TODO: Use input() to collect name, email, phone
    # TODO: Call add_borrower() and print a confirmation message
    pass
    name = input("Enter Name: ").strip()
    email = input("Enter email: ").strip()
    phone = input("Enter phone number: ").strip()

    borrower = add_borrower(name=name, email=email, phone=phone)

    print(f"Borrower added successfully! ID: {borrower.id}")


def menu_checkout():
    """Prompt for book ID and borrower ID, then check out the book."""
    # TODO: Show available books (call get_available_books())
    # TODO: Prompt for book_id and borrower_id
    # TODO: Call checkout_book() and handle ValueError (book not available)
    pass
    books = get_available_books()
    for book in books:
        print(f"ID: {book.id} | {book.title}")

    book_id = int(input("Enter book ID of the book you would like to borrow:"))
    borrower_id = int(input("Enter your borrower id:"))

    try:
        checkout = checkout_book(book_id, borrower_id)
        print("Book checked out successfully!")
    except ValueError as e:
        print(f"Error: {e}")


def menu_return():
    """Prompt for checkout ID and return the book."""
    # TODO: Prompt for checkout_id, call return_book(), print confirmation
    pass
    checkout_id = int(input("Enter checkout ID: "))

    try:
        checkout = return_book(checkout_id)
        print(f"Book returned successfully! Checkout ID: {checkout.id}")
    except ValueError as e:
        print(f"Error: {e}")

def menu_search_by_author():
    """Prompt for author name and display matching books."""
    # TODO: Prompt for author_name, call find_books_by_author(), print results
    pass
    author_name = input("Enter author name: ").strip()

    books = find_books_by_author(author_name)

    if not books:
        print("No books found.")
        return

    print("\nBooks by this author:")
    for book in books:
        print(f"ID: {book.id} | Title: {book.title} | ISBN: {book.isbn}")

def menu_overdue():
    """Display all overdue checkouts."""
    # TODO: Call get_overdue_books() and print results
    pass
    overdue = get_overdue_books()

    print("Books that are overdue:")

    for over in overdue:
        print(f"ID: {over.book.id} | Title: {over.book.title} | ISBN: {over.book.isbn}")


def menu_popular_genres():
    """Display the most popular genres by checkout count."""
    # TODO: Call get_popular_genres() and print results
    pass
    popular = get_popular_genres()

    print("Most popular genres:")

    for genre, count in popular:
        print(f"Genre: {genre.name} | Checkouts: {count}")


def main():
    init_db()

    while True:
        print("\n=== Library Management System ===")
        print("1. Add a book")
        print("2. Register a borrower")
        print("3. Check out a book")
        print("4. Return a book")
        print("5. Search by author")
        print("6. View overdue books")
        print("7. View popular genres")
        print("8. Quit")

        choice = input("\nChoose an option (1-8): ").strip()

        if choice == "1":
            menu_add_book()
        elif choice == "2":
            menu_add_borrower()
        elif choice == "3":
            menu_checkout()
        elif choice == "4":
            menu_return()
        elif choice == "5":
            menu_search_by_author()
        elif choice == "6":
            menu_overdue()
        elif choice == "7":
            menu_popular_genres()
        elif choice == "8":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1-8.")


if __name__ == "__main__":
    main()