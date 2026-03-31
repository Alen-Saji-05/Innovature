from flask import Blueprint, request, jsonify
from extensions import db
from models import Category, Product, User, Cart, Wishlist
from schemas import (category_schema, categories_schema,
                     product_schema, products_schema,
                     user_schema, users_schema)

api = Blueprint("api", __name__)


# ─────────────── CATEGORY ROUTES ───────────────

@api.route("/categories", methods=["GET"])
def get_categories():
    return jsonify(categories_schema.dump(Category.query.all()))


@api.route("/categories", methods=["POST"])
def create_category():
    cat = Category(name=request.json["name"])
    db.session.add(cat)
    db.session.commit()
    return category_schema.dump(cat), 201


# ─────────────── PRODUCT ROUTES (search + filter + pagination) ───────────────

@api.route("/products", methods=["GET"])
def get_products():
    query = Product.query

    # ── Search by name ──
    search = request.args.get("search")
    if search:
        query = query.filter(Product.name.ilike(f"%{search}%"))

    # ── Filter by category ──
    category_id = request.args.get("category_id", type=int)
    if category_id:
        query = query.filter_by(category_id=category_id)

    # ── Filter by price range ──
    min_price = request.args.get("min_price", type=float)
    max_price = request.args.get("max_price", type=float)
    if min_price is not None:
        query = query.filter(Product.price >= min_price)
    if max_price is not None:
        query = query.filter(Product.price <= max_price)

    # ── Sorting ──
    sort = request.args.get("sort", "id")
    order = request.args.get("order", "asc")
    sort_col = getattr(Product, sort, Product.id)
    query = query.order_by(sort_col.desc() if order == "desc" else sort_col.asc())

    # ── Pagination ──
    page = request.args.get("page", 1, type=int)
    per_page = request.args.get("per_page", 5, type=int)
    paginated = query.paginate(page=page, per_page=per_page, error_out=False)

    return jsonify({
        "products": products_schema.dump(paginated.items),
        "total": paginated.total,
        "page": paginated.page,
        "pages": paginated.pages,
        "has_next": paginated.has_next,
        "has_prev": paginated.has_prev
    })


@api.route("/products/<int:pid>", methods=["GET"])
def get_product(pid):
    return product_schema.dump(Product.query.get_or_404(pid))


@api.route("/products", methods=["POST"])
def create_product():
    data = request.json
    product = Product(
        name=data["name"],
        description=data.get("description", ""),
        price=data["price"],
        stock=data.get("stock", 0),
        category_id=data.get("category_id")
    )
    db.session.add(product)
    db.session.commit()
    return product_schema.dump(product), 201


@api.route("/products/<int:pid>", methods=["PUT"])
def update_product(pid):
    product = Product.query.get_or_404(pid)
    for key in ("name", "description", "price", "stock", "category_id"):
        if key in request.json:
            setattr(product, key, request.json[key])
    db.session.commit()
    return product_schema.dump(product)


@api.route("/products/<int:pid>", methods=["DELETE"])
def delete_product(pid):
    db.session.delete(Product.query.get_or_404(pid))
    db.session.commit()
    return "", 204


# ── Aggregations ──
@api.route("/products/stats", methods=["GET"])
def product_stats():
    from sqlalchemy import func
    stats = db.session.query(
        func.count(Product.id).label("total"),
        func.avg(Product.price).label("avg_price"),
        func.min(Product.price).label("min_price"),
        func.max(Product.price).label("max_price"),
        func.sum(Product.stock).label("total_stock")
    ).first()
    return jsonify({
        "total_products": stats.total,
        "avg_price": round(stats.avg_price or 0, 2),
        "min_price": stats.min_price,
        "max_price": stats.max_price,
        "total_stock": stats.total_stock
    })


# ─────────────── USER ROUTES ───────────────

@api.route("/users", methods=["POST"])
def create_user():
    data = request.json
    user = User(username=data["username"], email=data["email"])
    db.session.add(user)
    db.session.commit()
    # auto-create cart & wishlist
    db.session.add(Cart(user_id=user.id))
    db.session.add(Wishlist(user_id=user.id))
    db.session.commit()
    return user_schema.dump(user), 201


@api.route("/users", methods=["GET"])
def get_users():
    return jsonify(users_schema.dump(User.query.all()))


# ─────────────── CART ROUTES ───────────────

@api.route("/cart/<int:user_id>", methods=["GET"])
def get_cart(user_id):
    cart = Cart.query.filter_by(user_id=user_id).first_or_404()
    return jsonify({"user_id": user_id, "products": products_schema.dump(cart.products)})


@api.route("/cart/<int:user_id>/add/<int:product_id>", methods=["POST"])
def add_to_cart(user_id, product_id):
    cart = Cart.query.filter_by(user_id=user_id).first_or_404()
    product = Product.query.get_or_404(product_id)
    if product not in cart.products:
        cart.products.append(product)
        db.session.commit()
    return jsonify({"msg": "Added to cart", "products": products_schema.dump(cart.products)})


@api.route("/cart/<int:user_id>/remove/<int:product_id>", methods=["DELETE"])
def remove_from_cart(user_id, product_id):
    cart = Cart.query.filter_by(user_id=user_id).first_or_404()
    product = Product.query.get_or_404(product_id)
    if product in cart.products:
        cart.products.remove(product)
        db.session.commit()
    return jsonify({"msg": "Removed from cart"})


# ─────────────── WISHLIST ROUTES (Extra Feature) ───────────────

@api.route("/wishlist/<int:user_id>", methods=["GET"])
def get_wishlist(user_id):
    wl = Wishlist.query.filter_by(user_id=user_id).first_or_404()
    return jsonify({"user_id": user_id, "products": products_schema.dump(wl.products)})


@api.route("/wishlist/<int:user_id>/add/<int:product_id>", methods=["POST"])
def add_to_wishlist(user_id, product_id):
    wl = Wishlist.query.filter_by(user_id=user_id).first_or_404()
    product = Product.query.get_or_404(product_id)
    if product not in wl.products:
        wl.products.append(product)
        db.session.commit()
    return jsonify({"msg": "Added to wishlist", "products": products_schema.dump(wl.products)})


@api.route("/wishlist/<int:user_id>/remove/<int:product_id>", methods=["DELETE"])
def remove_from_wishlist(user_id, product_id):
    wl = Wishlist.query.filter_by(user_id=user_id).first_or_404()
    product = Product.query.get_or_404(product_id)
    if product in wl.products:
        wl.products.remove(product)
        db.session.commit()
    return jsonify({"msg": "Removed from wishlist"})
