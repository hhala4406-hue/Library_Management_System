
import os
from uuid import uuid4
from flask import (
    Flask, render_template, request,
    jsonify, send_from_directory
)
from werkzeug.utils import secure_filename

from database import create_table, add_pdf_column
from operations import add_book, show_books

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
app.config["MAX_CONTENT_LENGTH"] = 20 * 1024 * 1024

ALLOWED_EXTENSIONS = {"pdf"}

create_table()
add_pdf_column()


def allowed_file(filename):
    return (
        "." in filename
        and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS
    )


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/upload", methods=["POST"])
def upload_book():

    title = request.form.get("title", "").strip()
    author = request.form.get("author", "").strip()
    year = request.form.get("year", "").strip()
    pdf = request.files.get("pdf")

    if not title or not author or not year or not year.isdigit():
        return jsonify({"error": "Invalid book information"}), 400

    if not pdf or not pdf.filename or not allowed_file(pdf.filename):
        return jsonify({"error": "Please select a PDF file"}), 400

    if pdf.mimetype != "application/pdf":
        return jsonify({"error": "Invalid PDF content type"}), 400

    filename = secure_filename(pdf.filename)

    if not filename:
        return jsonify({"error": "Invalid filename"}), 400

    unique_filename = f"{uuid4().hex}.pdf"
    pdf.save(os.path.join(UPLOAD_FOLDER, unique_filename))

    # Save book information and PDF filename in SQLite
    # We will connect this to the updated add_book function.

    return jsonify({
        "message": "PDF uploaded successfully!",
        "filename": unique_filename
    })


@app.route("/pdf/<filename>")
def view_pdf(filename):

    if not filename.endswith(".pdf"):
        return jsonify({"error": "Invalid file"}), 400

    return send_from_directory(
        UPLOAD_FOLDER,
        filename,
        mimetype="application/pdf"
    )


if __name__ == "__main__":
    app.run(debug=True)




#old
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
#old
