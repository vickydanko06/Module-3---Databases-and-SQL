"""
seed_data.py — Populate the database with sample data for testing.
Run this AFTER implementing the models in library_system.py:
    python seed_data.py
"""

from library_system import init_db, add_author, add_book, add_borrower, checkout_book, return_book

def seed():
    init_db()
    print("Database initialized.")

    # Uncomment and expand once you've implemented the model functions:

    tolkien = add_author("J.R.R. Tolkien", "Author of The Lord of the Rings")
    austen = add_author("Jane Austen")
    orwell = add_author("George Orwell", "Author of 1984 and Animal Farm")

    hobbit = add_book("The Hobbit", "978-0618260300", tolkien.id, 1937, ["Fantasy", "Adventure"])
    pride = add_book("Pride and Prejudice", "978-0141439518", austen.id, 1813, ["Fiction", "Romance"])
    nineteen_eighty_four = add_book("1984", "978-0451524935", orwell.id, 1949, ["Fiction", "Dystopian"])
    animal_farm = add_book("Animal Farm", "978-0451526342", orwell.id, 1945, ["Fiction", "Political"])
    fellowship = add_book("The Fellowship of the Ring", "978-0547928210", tolkien.id, 1954, ["Fantasy", "Adventure"])

    alice = add_borrower("Alice Chen", "alice@example.com", "555-0101")
    bob = add_borrower("Bob Martinez", "bob@example.com")
    carol = add_borrower("Carol Smith", "carol@example.com", "555-0103")
    david = add_borrower("David Johnson", "david@example.com", "555-0104")

    checkout1 = checkout_book(hobbit.id, alice.id)
    return_book(checkout1.id)

    checkout2 = checkout_book(hobbit.id, bob.id)

    checkout3 = checkout_book(pride.id, carol.id)
    return_book(checkout3.id)

    checkout4 = checkout_book(nineteen_eighty_four.id, david.id)
    return_book(checkout4.id)

    checkout5 = checkout_book(animal_farm.id, alice.id)

    checkout6 = checkout_book(fellowship.id, bob.id)

    print("Seed complete! (Uncomment the lines above after implementing your models.)")

if __name__ == "__main__":
    seed()