from datetime import datetime
from extensions import db

# ── Association table for Cart ↔ Product (many-to-many) ──
cart_items = db.Table("cart_items",
    db.Column("cart_id", db.Integer, db.ForeignKey("cart.id")),
    db.Column("product_id", db.Integer, db.ForeignKey("product.id")),
    db.Column("quantity", db.Integer, default=1)
)

# ── Association table for Wishlist ↔ Product (many-to-many) ──
wishlist_items = db.Table("wishlist_items",
    db.Column("wishlist_id", db.Integer, db.ForeignKey("wishlist.id")),
    db.Column("product_id", db.Integer, db.ForeignKey("product.id"))
)


class Category(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), unique=True, nullable=False)
    products = db.relationship("Product", backref="category", lazy=True)


class Product(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    price = db.Column(db.Float, nullable=False)
    stock = db.Column(db.Integer, default=0)
    category_id = db.Column(db.Integer, db.ForeignKey("category.id"))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    cart = db.relationship("Cart", backref="user", uselist=False, lazy=True)
    wishlist = db.relationship("Wishlist", backref="user", uselist=False, lazy=True)


class Cart(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), unique=True)
    products = db.relationship("Product", secondary=cart_items, backref="carts")


# ── Extra Feature: Wishlist ──
class Wishlist(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), unique=True)
    products = db.relationship("Product", secondary=wishlist_items, backref="wishlists")
