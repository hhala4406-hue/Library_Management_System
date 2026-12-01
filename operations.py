from database import connect_db

#إضافة كتاب
def add_book(title, author, year):

    connection = connect_db()

    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO books (title, author, year)
        VALUES (?, ?, ?)
    """, (title, author, year))

    connection.commit()

    connection.close()

    print("Book added successfully!")

#عرض كل الكتب
def show_books():

    connection = connect_db()

    cursor = connection.cursor()

    cursor.execute("SELECT * FROM books")

    books = cursor.fetchall()

    connection.close()

    for book in books:
        print(book)

#البحث عن كتاب
def search_book(title):

    connection = connect_db()

    cursor = connection.cursor()

#الفاصلة في نهاية الأمر بين الأقواس لتوضيح أن القيمة داخلها هو
#tuple مكون من عنصر واحد
    cursor.execute(
        "SELECT * FROM books WHERE title LIKE ?",
        ('%' + title + '%',)
    )

    results = cursor.fetchall()

    connection.close()

    for book in results:
        print(book)

    if not results:
        print("Book not found!")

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

