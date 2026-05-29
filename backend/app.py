from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)

# CORS configuration - allows React frontend on port 5173
CORS(app, origins=["http://localhost:5173", "http://localhost:5174"])

# Sample product data
products = [
    {"id": 1, "name": "Wireless Headphones", "price": 59.99, "category": "Electronics", "image": "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=400", "rating": 4.5},
    {"id": 2, "name": "Running Shoes", "price": 89.99, "category": "Footwear", "image": "https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=400", "rating": 4.2},
    {"id": 3, "name": "Leather Backpack", "price": 120.00, "category": "Accessories", "image": "https://images.unsplash.com/photo-1553062407-98eeb64c6a62?w=400", "rating": 4.7},
    {"id": 4, "name": "Smart Watch", "price": 199.99, "category": "Electronics", "image": "https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=400", "rating": 4.3},
    {"id": 5, "name": "Cotton T-Shirt", "price": 24.99, "category": "Clothing", "image": "https://images.unsplash.com/photo-1521572163474-6864f9cf17ab?w=400", "rating": 4.0},
    {"id": 6, "name": "Sunglasses", "price": 45.00, "category": "Accessories", "image": "https://images.unsplash.com/photo-1572635196237-14b3f281503f?w=400", "rating": 4.6},
    {"id": 7, "name": "Bluetooth Speaker", "price": 79.99, "category": "Electronics", "image": "https://images.unsplash.com/photo-1608043152269-423dbba4e7e1?w=400", "rating": 4.1},
    {"id": 8, "name": "Denim Jacket", "price": 65.00, "category": "Clothing", "image": "https://images.unsplash.com/photo-1576995853123-5a10305d93c0?w=400", "rating": 4.4},
    {"id": 9, "name": "Yoga Mat", "price": 35.00, "category": "Sports", "image": "https://images.unsplash.com/photo-1601925260368-ae2f83cf8b7f?w=400", "rating": 4.8},
    {"id": 10, "name": "Water Bottle", "price": 18.99, "category": "Sports", "image": "https://images.unsplash.com/photo-1602143407151-7111542de6e8?w=400", "rating": 4.3},
    {"id": 11, "name": "Desk Lamp", "price": 42.00, "category": "Home", "image": "https://images.unsplash.com/photo-1507473885765-e6ed057ab6fe?w=400", "rating": 4.0},
    {"id": 12, "name": "Canvas Sneakers", "price": 55.00, "category": "Footwear", "image": "https://images.unsplash.com/photo-1525966222134-fcfa99b8ae77?w=400", "rating": 4.5},
    {"id": 13, "name": "Ceramic Mug Set", "price": 28.00, "category": "Home", "image": "https://images.unsplash.com/photo-1514228742587-6b1558fcca3d?w=400", "rating": 4.2},
    {"id": 14, "name": "Wireless Mouse", "price": 32.99, "category": "Electronics", "image": "https://images.unsplash.com/photo-1527864550417-7fd91fc51a46?w=400", "rating": 4.1},
    {"id": 15, "name": "Hiking Boots", "price": 135.00, "category": "Footwear", "image": "https://images.unsplash.com/photo-1520219306100-ec4afeeefe58?w=400", "rating": 4.6},
    {"id": 16, "name": "Throw Pillow Set", "price": 38.00, "category": "Home", "image": "https://images.unsplash.com/photo-1584100936595-c0654b55a2e2?w=400", "rating": 4.3},
    {"id": 17, "name": "Fitness Tracker", "price": 49.99, "category": "Electronics", "image": "https://images.unsplash.com/photo-1575311373937-040b8e1fd5b6?w=400", "rating": 4.0},
    {"id": 18, "name": "Wool Scarf", "price": 29.99, "category": "Accessories", "image": "https://images.unsplash.com/photo-1520903920243-00d872a2d1c9?w=400", "rating": 4.4},
    {"id": 19, "name": "Jump Rope", "price": 14.99, "category": "Sports", "image": "https://images.unsplash.com/photo-1434682881908-b43d0467b798?w=400", "rating": 4.2},
    {"id": 20, "name": "Hoodie", "price": 48.00, "category": "Clothing", "image": "https://images.unsplash.com/photo-1556821840-3a63f95609a7?w=400", "rating": 4.5},
]


@app.route("/api/products", methods=["GET"])
def get_products():
    """
    GET /api/products
    Query params: search, category, min_price, max_price, sort, page, limit
    """
    # Get query parameters
    search = request.args.get("search", "").lower()
    category = request.args.get("category", "")
    min_price = request.args.get("min_price", type=float)
    max_price = request.args.get("max_price", type=float)
    sort = request.args.get("sort", "")
    page = request.args.get("page", 1, type=int)
    limit = request.args.get("limit", 8, type=int)

    # Filter products
    filtered = products[:]

    if search:
        filtered = [p for p in filtered if search in p["name"].lower()]

    if category:
        filtered = [p for p in filtered if p["category"] == category]

    if min_price is not None:
        filtered = [p for p in filtered if p["price"] >= min_price]

    if max_price is not None:
        filtered = [p for p in filtered if p["price"] <= max_price]

    # Sort
    if sort == "price_asc":
        filtered.sort(key=lambda p: p["price"])
    elif sort == "price_desc":
        filtered.sort(key=lambda p: p["price"], reverse=True)
    elif sort == "rating":
        filtered.sort(key=lambda p: p["rating"], reverse=True)

    # Pagination
    total = len(filtered)
    start = (page - 1) * limit
    end = start + limit
    paginated = filtered[start:end]

    return jsonify({
        "products": paginated,
        "total": total,
        "page": page,
        "pages": -(-total // limit),  # ceiling division
    })


@app.route("/api/categories", methods=["GET"])
def get_categories():
    """Returns all unique categories."""
    cats = sorted(set(p["category"] for p in products))
    return jsonify(cats)


if __name__ == "__main__":
    app.run(debug=True, port=5000)
