
import os
from uuid import uuid4

from flask import (
    Flask, render_template, request,
    jsonify, send_from_directory
)

from database import create_table, add_pdf_column
from operations import (
    add_book,
    get_all_books,
    get_book_by_pdf,
    update_book,
    delete_book
)

app = Flask(__name__)

UPLOAD_FOLDER = os.path.join(
    app.root_path, "uploads"
)

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
app.config["MAX_CONTENT_LENGTH"] = 20 * 1024 * 1024

create_table()
add_pdf_column()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/books")
def books():
    return jsonify(get_all_books())


@app.route("/upload", methods=["POST"])
def upload_book():

    title = request.form.get("title", "").strip()
    author = request.form.get("author", "").strip()
    year = request.form.get("year", "").strip()
    pdf = request.files.get("pdf")

    if not title or not author or not year.isdigit():
        return jsonify({"error": "Invalid book information"}), 400

    if not pdf or not pdf.filename:
        return jsonify({"error": "Please select a PDF"}), 400

    if not pdf.filename.lower().endswith(".pdf"):
        return jsonify({"error": "Only PDF files are allowed"}), 400

    # Check actual PDF signature
    if pdf.stream.read(5) != b"%PDF-":
        return jsonify({"error": "Invalid PDF file"}), 400

    pdf.stream.seek(0)

    filename = f"{uuid4().hex}.pdf"
    filepath = os.path.join(UPLOAD_FOLDER, filename)

    try:
        pdf.save(filepath)

        add_book(title, author, int(year), filename)

        return jsonify({
            "message": "Book uploaded successfully!"
        }), 201

    except Exception:
        if os.path.exists(filepath):
            os.remove(filepath)

        app.logger.exception("Book upload failed")
        return jsonify({"error": "Could not save the book"}), 500


def send_pdf(filename, download=False):

    # Only serve files registered in the database
    if not filename.endswith(".pdf") or not get_book_by_pdf(filename):
        return jsonify({"error": "Book not found"}), 404

    return send_from_directory(
        UPLOAD_FOLDER,
        filename,
        mimetype="application/pdf",
        as_attachment=download,
        download_name="book.pdf"
    )


@app.route("/pdf/<filename>")
def view_pdf(filename):
    return send_pdf(filename, download=False)


@app.route("/download/<filename>")
def download_pdf(filename):
    return send_pdf(filename, download=True)


@app.errorhandler(413)
def file_too_large(error):
    return jsonify({"error": "PDF size must not exceed 20 MB"}), 413


@app.route("/update/<int:book_id>", methods=["PUT"])
def update_book_route(book_id):

    data = request.get_json()

    title = data.get("title", "").strip()
    author = data.get("author", "").strip()
    year = data.get("year")

    if not title or not author:
        return jsonify({"error": "Title and author are required"}), 400

    if not str(year).isdigit():
        return jsonify({"error": "Invalid publication year"}), 400

    updated = update_book(
        book_id,
        title,
        author,
        int(year)
    )

    if not updated:
        return jsonify({"error": "Book not found"}), 404

    return jsonify({"message": "Book updated successfully!"})


@app.route("/delete/<int:book_id>", methods=["DELETE"])
def delete_book_route(book_id):

    pdf_file = delete_book(book_id)

    if pdf_file is None:
        return jsonify({"error": "Book not found"}), 404

    if pdf_file:
        filepath = os.path.join(UPLOAD_FOLDER, pdf_file)

        if os.path.isfile(filepath):
            os.remove(filepath)

    return jsonify({"message": "Book deleted successfully!"})

if __name__ == "__main__":
    app.run(debug=True)
