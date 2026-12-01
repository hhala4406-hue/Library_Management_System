from database import create_table, add_pdf_column

from operations import (
    add_book,
    show_books,
    search_book,
    delete_book,
    update_book
)


create_table()
add_pdf_column()

while True:

    print("\n===== LIBRARY SYSTEM =====")

    print("1. Add Book")
    print("2. Show Books")
    print("3. Search Book")
    print("4. Delete Book")
    print("5. Update Book")
    print("6. Exit")

    choice = input("Choose an option: ")

    if choice == "1":

        title = input("Book title: ")

        author = input("Author: ")

        year = int(input("Year: "))

        add_book(title, author, year)

    elif choice == "2":

        show_books()

    elif choice == "3":

        title = input("Enter book title: ")

        search_book(title)

    elif choice == "4":

        book_id = int(input("Enter book ID: "))

        delete_book(book_id)

    elif choice == "5":

        book_id = int(input("Enter book ID: "))

        title = input("New title: ")

        author = input("New author: ")

        year = int(input("New year: "))

        update_book(book_id, title, author, year)

    elif choice == "6":

        print("Goodbye!")

        break

    else:

        print("Invalid choice!")
