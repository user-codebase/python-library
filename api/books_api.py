from flask import jsonify, abort, request
from models.models import *
from app import app

@app.route("/api/v1/books/<int:book_id>/", methods=["GET"])
def api_get_book(book_id):
    book = books.get_by_id(book_id)
    if not book:
        abort(404)
    return jsonify(book)

@app.route("/api/v1/books/<int:book_id>/", methods=["DELETE"])
def api_delete_book(book_id):
    result = books.delete_by_id(book_id)
    if not result:
        abort(404)
    books.save_all()
    return jsonify({"result": result})

@app.route("/api/v1/books/", methods=["GET", "POST"])
def api_create_book():

    if request.method == "GET":
        return jsonify(books.all()), 200
    
    if not request.json or not all(key in request.json for key in ("title", "author", "description")):
        abort(400)

    new_book = {
        "id": len(books.all()) + 1,
        "title": request.json["title"],
        "author": request.json["author"],
        "description": request.json["description"],
        "read": False
    }
    
    books.create(new_book)
    books.save_all()

    return jsonify(new_book), 201


@app.route("/api/v1/books/<int:book_id>", methods=["PUT"])
def update_book(book_id):
    book = books.get_by_id(book_id)
    if not book:
        abort(404)

    if not request.json:
        abort(400)

    data = request.json

    if any([
        'title' in data and not isinstance(data.get('title'), str),
        'author' in data and not isinstance(data.get('author'), str),
        'description' in data and not isinstance(data.get('description'), str),
        'read' in data and not isinstance(data.get('read'), bool)
    ]):
        abort(400)

    book['title'] = data.get('title', book['title'])
    book['author'] = data.get('author', book['author'])
    book['description'] = data.get('description', book['description'])
    book['read'] = data.get('read', book['read'])

    books.update_by_id(book_id, book)

    return jsonify({'book': book}), 200
