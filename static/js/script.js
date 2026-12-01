
const form = document.getElementById("bookForm");
const table = document.getElementById("booksTable");
const message = document.getElementById("message");
const search = document.getElementById("search");

let books = [];

async function loadBooks() {
    const response = await fetch("/api/books");

    if (!response.ok) {
        showMessage("Could not load books", "red");
        return;
    }

    books = await response.json();
    displayBooks(books);
}

function showMessage(text, color = "green") {
    message.textContent = text;
    message.style.color = color;
}

function displayBooks(data) {
    table.innerHTML = "";

    data.forEach(book => {
        const row = document.createElement("tr");

        [book.id, book.title, book.author, book.year]
            .forEach(value => {
                const cell = document.createElement("td");
                cell.textContent = value;
                row.appendChild(cell);
            });

        const pdfCell = document.createElement("td");

        if (book.pdf_file) {
            const view = document.createElement("a");
            view.href = `/pdf/${encodeURIComponent(book.pdf_file)}`;
            view.target = "_blank";
            view.rel = "noopener";
            view.textContent = "View PDF";

            const download = document.createElement("a");
            download.href = `/download/${encodeURIComponent(book.pdf_file)}`;
            download.textContent = "Download";

            pdfCell.append(view, document.createTextNode(" | "), download);
        } else {
            pdfCell.textContent = "No PDF";
        }

        row.appendChild(pdfCell);

        const actions = document.createElement("td");

        const editButton = document.createElement("button");
        editButton.textContent = "Edit";
        editButton.className = "edit-btn";
        editButton.addEventListener("click", () => openEditModal(book));

        const deleteButton = document.createElement("button");
        deleteButton.textContent = "Delete";
        deleteButton.className = "delete-btn";
        deleteButton.addEventListener("click", () => removeBook(book.id));

        actions.append(editButton, deleteButton);
        row.appendChild(actions);

        table.appendChild(row);
    });
}

// Upload a new book
form.addEventListener("submit", async event => {
    event.preventDefault();

    try {
        const response = await fetch("/upload", {
            method: "POST",
            body: new FormData(form)
        });

        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.error);
        }

        showMessage(result.message);
        form.reset();
        await loadBooks();

    } catch (error) {
        showMessage(error.message, "red");
    }
});

// Open edit window
function openEditModal(book) {
    document.getElementById("editId").value = book.id;
    document.getElementById("editTitle").value = book.title;
    document.getElementById("editAuthor").value = book.author;
    document.getElementById("editYear").value = book.year;

    document.getElementById("editModal").style.display = "flex";
}

function closeEditModal() {
    document.getElementById("editModal").style.display = "none";
}

// Save edited book
document.getElementById("editForm").addEventListener("submit", async event => {
    event.preventDefault();

    const id = document.getElementById("editId").value;

    const data = {
        title: document.getElementById("editTitle").value.trim(),
        author: document.getElementById("editAuthor").value.trim(),
        year: document.getElementById("editYear").value
    };

    try {
        const response = await fetch(`/update/${id}`, {
            method: "PUT",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(data)
        });

        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.error);
        }

        closeEditModal();
        showMessage(result.message);
        await loadBooks();

    } catch (error) {
        showMessage(error.message, "red");
    }
});

// Delete book and its PDF
async function removeBook(id) {
    const confirmed = confirm(
        "Are you sure you want to delete this book and its PDF?"
    );

    if (!confirmed) return;

    try {
        const response = await fetch(`/delete/${id}`, {
            method: "DELETE"
        });

        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.error);
        }

        showMessage(result.message);
        await loadBooks();

    } catch (error) {
        showMessage(error.message, "red");
    }
}

// Search books
search.addEventListener("input", function() {
    const value = this.value.toLowerCase();

    const filtered = books.filter(book =>
        book.title.toLowerCase().includes(value) ||
        book.author.toLowerCase().includes(value)
    );

    displayBooks(filtered);
});

loadBooks();
