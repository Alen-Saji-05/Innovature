"""Unit & integration tests for all API routes."""
import json


# ── Helper ──
def post_json(client, url, data):
    return client.post(url, json=data)


# ─────────── Category Tests ───────────

def test_create_category(client, init_db):
    r = post_json(client, "/api/categories", {"name": "Electronics"})
    assert r.status_code == 201
    assert r.get_json()["name"] == "Electronics"


def test_get_categories(client, init_db):
    post_json(client, "/api/categories", {"name": "Books"})
    r = client.get("/api/categories")
    assert r.status_code == 200
    assert len(r.get_json()) == 1


# ─────────── Product Tests ───────────

def test_create_product(client, init_db):
    post_json(client, "/api/categories", {"name": "Tech"})
    r = post_json(client, "/api/products", {
        "name": "Phone", "price": 499.99, "stock": 10, "category_id": 1
    })
    assert r.status_code == 201
    assert r.get_json()["name"] == "Phone"


def test_get_products(client, init_db):
    post_json(client, "/api/products", {"name": "A", "price": 10})
    r = client.get("/api/products")
    data = r.get_json()
    assert data["total"] == 1


def test_get_product_by_id(client, init_db):
    post_json(client, "/api/products", {"name": "B", "price": 20})
    r = client.get("/api/products/1")
    assert r.status_code == 200
    assert r.get_json()["name"] == "B"


def test_get_product_not_found(client, init_db):
    r = client.get("/api/products/999")
    assert r.status_code == 404


def test_update_product(client, init_db):
    post_json(client, "/api/products", {"name": "C", "price": 30})
    r = client.put("/api/products/1", json={"name": "C Updated", "price": 35})
    assert r.get_json()["name"] == "C Updated"
    assert r.get_json()["price"] == 35


def test_delete_product(client, init_db):
    post_json(client, "/api/products", {"name": "D", "price": 40})
    r = client.delete("/api/products/1")
    assert r.status_code == 204
    r = client.get("/api/products/1")
    assert r.status_code == 404


def test_product_search(client, init_db):
    post_json(client, "/api/products", {"name": "Laptop", "price": 999})
    post_json(client, "/api/products", {"name": "Phone", "price": 499})
    r = client.get("/api/products?search=lap")
    assert r.get_json()["total"] == 1


def test_product_filter_by_category(client, init_db):
    post_json(client, "/api/categories", {"name": "A"})
    post_json(client, "/api/categories", {"name": "B"})
    post_json(client, "/api/products", {"name": "X", "price": 10, "category_id": 1})
    post_json(client, "/api/products", {"name": "Y", "price": 20, "category_id": 2})
    r = client.get("/api/products?category_id=1")
    assert r.get_json()["total"] == 1


def test_product_filter_by_price(client, init_db):
    post_json(client, "/api/products", {"name": "Cheap", "price": 5})
    post_json(client, "/api/products", {"name": "Mid", "price": 50})
    post_json(client, "/api/products", {"name": "Pricey", "price": 500})
    r = client.get("/api/products?min_price=10&max_price=100")
    assert r.get_json()["total"] == 1


def test_product_sorting(client, init_db):
    post_json(client, "/api/products", {"name": "A", "price": 30})
    post_json(client, "/api/products", {"name": "B", "price": 10})
    r = client.get("/api/products?sort=price&order=desc")
    items = r.get_json()["products"]
    assert items[0]["price"] >= items[1]["price"]


def test_product_pagination(client, init_db):
    for i in range(7):
        post_json(client, "/api/products", {"name": f"P{i}", "price": i + 1})
    r = client.get("/api/products?page=1&per_page=3")
    data = r.get_json()
    assert len(data["products"]) == 3
    assert data["has_next"] is True
    assert data["total"] == 7


def test_product_stats(client, init_db):
    post_json(client, "/api/products", {"name": "A", "price": 10, "stock": 5})
    post_json(client, "/api/products", {"name": "B", "price": 20, "stock": 15})
    r = client.get("/api/products/stats")
    data = r.get_json()
    assert data["total_products"] == 2
    assert data["min_price"] == 10
    assert data["max_price"] == 20


# ─────────── User Tests ───────────

def test_create_user(client, init_db):
    r = post_json(client, "/api/users", {"username": "alice", "email": "a@t.com"})
    assert r.status_code == 201
    assert r.get_json()["username"] == "alice"


def test_get_users(client, init_db):
    post_json(client, "/api/users", {"username": "bob", "email": "b@t.com"})
    r = client.get("/api/users")
    assert r.status_code == 200
    assert len(r.get_json()) == 1


# ─────────── Cart Tests ───────────

def _setup_user_and_product(client):
    post_json(client, "/api/users", {"username": "u1", "email": "u1@t.com"})
    post_json(client, "/api/products", {"name": "Item", "price": 10})


def test_get_cart(client, init_db):
    _setup_user_and_product(client)
    r = client.get("/api/cart/1")
    assert r.status_code == 200
    assert r.get_json()["products"] == []


def test_add_to_cart(client, init_db):
    _setup_user_and_product(client)
    r = client.post("/api/cart/1/add/1")
    assert r.get_json()["msg"] == "Added to cart"
    assert len(r.get_json()["products"]) == 1


def test_add_to_cart_duplicate(client, init_db):
    _setup_user_and_product(client)
    client.post("/api/cart/1/add/1")
    client.post("/api/cart/1/add/1")  # duplicate
    r = client.get("/api/cart/1")
    assert len(r.get_json()["products"]) == 1


def test_remove_from_cart(client, init_db):
    _setup_user_and_product(client)
    client.post("/api/cart/1/add/1")
    r = client.delete("/api/cart/1/remove/1")
    assert r.get_json()["msg"] == "Removed from cart"


# ─────────── Wishlist Tests ───────────

def test_get_wishlist(client, init_db):
    _setup_user_and_product(client)
    r = client.get("/api/wishlist/1")
    assert r.status_code == 200


def test_add_to_wishlist(client, init_db):
    _setup_user_and_product(client)
    r = client.post("/api/wishlist/1/add/1")
    assert r.get_json()["msg"] == "Added to wishlist"


def test_add_to_wishlist_duplicate(client, init_db):
    _setup_user_and_product(client)
    client.post("/api/wishlist/1/add/1")
    client.post("/api/wishlist/1/add/1")
    r = client.get("/api/wishlist/1")
    assert len(r.get_json()["products"]) == 1


def test_remove_from_wishlist(client, init_db):
    _setup_user_and_product(client)
    client.post("/api/wishlist/1/add/1")
    r = client.delete("/api/wishlist/1/remove/1")
    assert r.get_json()["msg"] == "Removed from wishlist"
