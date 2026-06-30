import sqlite3

DB_PATH = "database/library.db"


def get_connection():
    return sqlite3.connect(DB_PATH)


def add_book():
    conn = get_connection()
    cursor = conn.cursor()

    title = input("Enter Book Title: ")
    author = input("Enter Author Name: ")
    category = input("Enter Category: ")
    quantity = int(input("Enter Quantity: "))

    cursor.execute(
        "INSERT INTO books(title, author, category, quantity) VALUES (?, ?, ?, ?)",
        (title, author, category, quantity)
    )

    conn.commit()
    conn.close()

    print("\n✅ Book added successfully!\n")


def view_books():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM books")
    books = cursor.fetchall()

    print("\n------ BOOK LIST ------")

    if not books:
        print("No books found.")
    else:
        for book in books:
            print(f"""
ID       : {book[0]}
Title    : {book[1]}
Author   : {book[2]}
Category : {book[3]}
Quantity : {book[4]}
-----------------------------
""")

    conn.close()


def search_book():
    conn = get_connection()
    cursor = conn.cursor()

    keyword = input("Enter book title: ")

    cursor.execute(
        "SELECT * FROM books WHERE title LIKE ?",
        ('%' + keyword + '%',)
    )

    books = cursor.fetchall()

    if books:
        for book in books:
            print(book)
    else:
        print("❌ Book not found.")

    conn.close()


def update_book():
    conn = get_connection()
    cursor = conn.cursor()

    book_id = int(input("Enter Book ID: "))

    title = input("New Title: ")
    author = input("New Author: ")
    category = input("New Category: ")
    quantity = int(input("New Quantity: "))

    cursor.execute("""
        UPDATE books
        SET title=?, author=?, category=?, quantity=?
        WHERE id=?
    """, (title, author, category, quantity, book_id))

    conn.commit()
    conn.close()

    print("✅ Book updated successfully!")


def delete_book():
    conn = get_connection()
    cursor = conn.cursor()

    book_id = int(input("Enter Book ID to delete: "))

    cursor.execute(
        "DELETE FROM books WHERE id=?",
        (book_id,)
    )

    conn.commit()
    conn.close()

    print("✅ Book deleted successfully!")