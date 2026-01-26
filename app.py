from flask import Flask, render_template, request, redirect, url_for, abort, make_response, jsonify
from forms import BookForm
from models.models import *



app = Flask(__name__)
app.config["SECRET_KEY"] = "qwerty"


@app.route("/books/", methods=["GET", "POST"])
def books_list():
    form = BookForm()
    if request.method == "POST":
        if form.validate_on_submit():
            books.create(form.data)
            books.save_all()
        return redirect(url_for("books_list"))
    
    if request.method == "GET":
        return render_template("books.html", form=form, books=books.all())


@app.route("/books/<int:book_id>/", methods=["GET", "POST"])
def book_details(book_id):
    books.load_all()
    book = books.get_by_id(book_id)
    if not book:
        abort(404)

    form = BookForm(data=book)
    if request.method == "POST":
        if form.validate_on_submit():
            books.update_by_id(book_id, form.data)
            return redirect(url_for("books_list"))
    return render_template("book.html", form=form, book_id=book_id)


@app.route("/books/sorted/", methods=["GET"])
def books_sorted():
    return render_template("books.html", form=BookForm(), books=books.sort_by_title())


@app.errorhandler(404)
def not_found(error):
    return make_response(jsonify({'error': 'Not found', 'status_code': 404}), 404)


@app.route("/books/<int:book_id>", methods=['DELETE'])
def delete_book_api(book_id):
    books.load_all()
    result = books.delete_by_id(book_id)
    if not result:
        abort(404)
    books.save_all()
    return jsonify({'result': result})



@app.route("/books/<int:book_id>/delete/", methods=['POST'])
def delete_book(book_id):
    result = books.delete_by_id(book_id)
    if not result:
        abort(404)
    return redirect(url_for("books_list"))

from api.books_api import api_create_book, update_book
app.add_url_rule('/api/v1/books/', view_func=api_create_book, methods=['GET', 'POST'])
app.add_url_rule('/api/v1/books/<int:book_id>', view_func=update_book, methods=['PUT'])


if __name__ == "__main__":
    app.run(debug=True)
