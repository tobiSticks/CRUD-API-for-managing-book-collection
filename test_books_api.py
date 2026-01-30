from books_api import app


def test_api():
    client = app.test_client()
    print("--- Starting Tests with Flask Test Client ---")

    print("Testing GET /books...")
    response = client.get('/books')
    print(f"Status: {response.status_code}, Books: {response.get_json()}")
    assert response.status_code == 200

    print("\nTesting POST /books...")
    new_book = {
        "title": "Clean Code",
        "author": "Robert C. Martin",
        "isbn": "9780132350884",
        "year": 2008
    }
    response = client.post('/books', json=new_book)
    data = response.get_json()
    print(f"Status: {response.status_code}, New Book: {data}")
    assert response.status_code == 201
    book_id = data.get("id")

    print(f"\nTesting GET /books/{book_id}...")
    response = client.get(f'/books/{book_id}')
    print(f"Status: {response.status_code}, Found Book: {response.get_json()}")
    assert response.status_code == 200

    print(f"\nTesting PUT /books/{book_id}...")
    update_data = {"year": 2009}
    response = client.put(f'/books/{book_id}', json=update_data)
    print(f"Status: {response.status_code}, Updated Book: {response.get_json()}")
    assert response.status_code == 200
    assert response.get_json()["year"] == 2009

    print(f"\nTesting DELETE /books/{book_id}...")
    response = client.delete(f'/books/{book_id}')
    print(f"Status: {response.status_code}")
    assert response.status_code == 204

    print(f"\nTesting GET /books/{book_id} (Should fail)...")
    response = client.get(f'/books/{book_id}')
    print(f"Status: {response.status_code}, Error: {response.get_json()}")
    assert response.status_code == 404

    print("\n--- All Tests Passed! ---")

if __name__ == "__main__":
    try:
        test_api()
    except Exception as e:
        print(f"\nTest failed: {e}")
