import sqlite3

def connect_db():
    connection = sqlite3.connect("library.db")
    return connection


def create_table():

    connection = connect_db()

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            author TEXT NOT NULL,
            year INTEGER
        )
    """)

    connection.commit()

    connection.close()


def add_pdf_column():

    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("PRAGMA table_info(books)")
    columns = [column[1] for column in cursor.fetchall()]

    if "pdf_file" not in columns:
        cursor.execute(
            "ALTER TABLE books ADD COLUMN pdf_file TEXT"
        )

    connection.commit()
    connection.close()

