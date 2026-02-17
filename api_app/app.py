from flask import Flask, jsonify, request, abort
from models.models import Books

books = Books(app_type="api_app")

app = Flask(__name__)


@app.route("/api/v1/books/", methods=["GET"])
def get_books():
    books.load_all()
    return jsonify(books.all())


@app.route("/api/v1/books/<int:book_id>/", methods=["GET"])
def get_book(book_id):
    books.load_all()
    book = books.get_by_id(book_id)
    if not book:
        abort(404)
    return jsonify(book)


@app.route("/api/v1/books/", methods=["POST"])
def create_book():
    if not request.json or not all(key in request.json for key in ("title", "author", "description")):
        abort(400)

    books.load_all()
    new_book = {
        "title": request.json["title"],
        "author": request.json["author"],
        "description": request.json["description"],
        "read": False
    }

    books.create(new_book)
    books.save_all()

    return jsonify(new_book), 201


@app.route("/api/v1/books/<int:book_id>/", methods=["PUT"])
def update_book(book_id):
    books.load_all()
    book = books.get_by_id(book_id)
    if not book:
        abort(404)

    if not request.json:
        abort(400)

    data = request.json

    book['title'] = data.get('title', book['title'])
    book['author'] = data.get('author', book['author'])
    book['description'] = data.get('description', book['description'])
    book['read'] = data.get('read', book['read'])

    books.update_by_id(book_id, book)

    return jsonify(book)


@app.route("/api/v1/books/<int:book_id>/", methods=["DELETE"])
def delete_book(book_id):
    books.load_all()
    result = books.delete_by_id(book_id)
    if not result:
        abort(404)
    return jsonify({"result": result})


if __name__ == "__main__":
    app.run(debug=True, port=5001)
