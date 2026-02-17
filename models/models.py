import json

class Books:
    def __init__(self, app_type):
        self.app_type = app_type
        self.db = f"{app_type}/books.json"
        self.load_all()

    def all(self):
        return self.books

    def get_by_id(self, book_id):
        self.load_all()
        for book in self.books:
            if int(book["id"]) == int(book_id):
                return book
        return None

    def create(self, data):
        self.load_all()
        if self.books:
            new_id = max(book['id'] for book in self.books) + 1
        else:
            new_id = 1
        data['id'] = new_id
        self.books.append(data)
        self.save_all()

    def update_by_id(self, book_id, data):
        for i, book in enumerate(self.books):
            if book['id'] == int(book_id):
                data['id'] = book_id
                self.books[i] = data
                self.save_all()
                return
    
    def sort_by_title(self):
        self.load_all()
        return sorted(self.books, key=lambda book: book['title'].lower())

    def save_all(self):
        with open(self.db, "w") as f:
            json.dump(self.books, f, indent=4)

    def load_all(self):
        try:
            with open(self.db, "r") as f:
                self.books = json.load(f)
        except FileNotFoundError:
            self.books = []

    def delete_by_id(self, book_id):
        self.load_all()
        for i, book in enumerate(self.books):
            if int(book['id']) == int(book_id):
                del self.books[i]
                self.save_all()
                return True
        return False

