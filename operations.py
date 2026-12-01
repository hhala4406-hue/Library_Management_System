from database import connect_db

#إضافة كتاب

def add_book(title, author, year, pdf_file=None):
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO books (title, author, year, pdf_file)
        VALUES (?, ?, ?, ?)
    """, (title, author, year, pdf_file))

    book_id = cursor.lastrowid

    connection.commit()
    connection.close()

    return book_id


def get_all_books():
    connection = connect_db()
    connection.row_factory = __import__("sqlite3").Row

    cursor = connection.cursor()
    cursor.execute("SELECT * FROM books ORDER BY id DESC")

    books = [dict(row) for row in cursor.fetchall()]

    connection.close()
    return books


def get_book_by_pdf(filename):
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT id FROM books WHERE pdf_file = ?",
        (filename,)
    )

    book = cursor.fetchone()
    connection.close()

    return book


#حذف كتاب
def delete_book(book_id):

    connection = connect_db()

    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM books WHERE id = ?",
        (book_id,)
    )

    connection.commit()

    print("Book deleted successfully!")

    connection.close()

#تعديل بيانات كتاب
def update_book(book_id, title, author, year):

    connection = connect_db()

    cursor = connection.cursor()

    cursor.execute("""
        UPDATE books
        SET title = ?, author = ?, year = ?
        WHERE id = ?
    """, (title, author, year, book_id))

    connection.commit()

    print("Book updated successfully!")

    connection.close()


def update_book(book_id, title, author, year):
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        UPDATE books
        SET title = ?, author = ?, year = ?
        WHERE id = ?
    """, (title, author, year, book_id))

    updated = cursor.rowcount > 0

    connection.commit()
    connection.close()

    return updated


def delete_book(book_id):
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT pdf_file FROM books WHERE id = ?",
        (book_id,)
    )

    book = cursor.fetchone()

    if book is None:
        connection.close()
        return None

    pdf_file = book[0]

    cursor.execute(
        "DELETE FROM books WHERE id = ?",
        (book_id,)
    )

    connection.commit()
    connection.close()

    return pdf_file

