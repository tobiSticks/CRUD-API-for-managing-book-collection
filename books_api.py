from flask import Flask, jsonify, request, abort

app = Flask(__name__)

books = [
    {"id": 1, "title": "The Great Gatsby", "author": "F. Scott Fitzgerald", "isbn": "9780743273565", "year": 1925},
    {"id": 2, "title": "1984", "author": "George Orwell", "isbn": "9780451524935", "year": 1949}
]

def find_book(book_id):
    return next((book for book in books if book["id"] == book_id), None)

@app.route('/books', methods=['GET'])
def get_books():
    return jsonify(books), 200

@app.route('/books/<int:book_id>', methods=['GET'])
def get_book(book_id):
    book = find_book(book_id)
    if book is None:
        return jsonify({"error": "Book not found"}), 404
    return jsonify(book), 200

@app.route('/books', methods=['POST'])
def add_book():
    if not request.json or not all(k in request.json for k in ("title", "author", "isbn", "year")):
        return jsonify({"error": "Missing required fields (title, author, isbn, year)"}), 400
    
    new_book = {
        "id": books[-1]["id"] + 1 if books else 1,
        "title": request.json["title"],
        "author": request.json["author"],
        "isbn": request.json["isbn"],
        "year": request.json["year"]
    }
    books.append(new_book)
    return jsonify(new_book), 201

@app.route('/books/<int:book_id>', methods=['PUT'])
def update_book(book_id):
    book = find_book(book_id)
    if book is None:
        return jsonify({"error": "Book not found"}), 404
    
    if not request.json:
        return jsonify({"error": "Request body must be JSON"}), 400
        
    book["title"] = request.json.get("title", book["title"])
    book["author"] = request.json.get("author", book["author"])
    book["isbn"] = request.json.get("isbn", book["isbn"])
    book["year"] = request.json.get("year", book["year"])
    
    return jsonify(book), 200

@app.route('/books/<int:book_id>', methods=['DELETE'])
def delete_book(book_id):
    book = find_book(book_id)
    if book is None:
        return jsonify({"error": "Book not found"}), 404
    
    books.remove(book)
    return '', 204 t

if __name__ == '__main__':
    app.run(debug=True, port=5001) ``