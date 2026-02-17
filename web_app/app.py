from flask import Flask, render_template, request, redirect, url_for, abort
from web_app.forms import BookForm
from models.models import Books

books = Books(app_type="web_app")

app = Flask(__name__)
app.config["SECRET_KEY"] = "qwerty"


@app.route("/books/", methods=["GET", "POST"])
def books_list():
    books.load_all()
    form = BookForm()

    if request.method == "POST":
        if form.validate_on_submit():
            books.create(form.data)
            books.save_all()
        return redirect(url_for("books_list"))

    return render_template("books.html", form=form, books=books.all())


@app.route("/books/<int:book_id>/", methods=["GET", "POST"])
def book_details(book_id):
    book = books.get_by_id(book_id)
    if not book:
        abort(404)

    form = BookForm(data=book)

    if request.method == "POST":
        if form.validate_on_submit():
            books.update_by_id(book_id, form.data)
            return redirect(url_for("books_list"))

    return render_template("book.html", form=form, book_id=book_id)


@app.route("/books/<int:book_id>/delete/", methods=["POST"])
def delete_book(book_id):
    result = books.delete_by_id(book_id)
    if not result:
        abort(404)
    return redirect(url_for("books_list"))

@app.route("/books/sorted/", methods=["GET"])
def books_sorted():
    books.load_all()
    sorted_books = books.sort_by_title()
    return render_template("books.html", form=BookForm(), books=sorted_books)

if __name__ == "__main__":
    app.run(debug=True, port=5000)
