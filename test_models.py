"""Unit tests for models."""
from models import Category, Product, User, Cart, Wishlist


def test_create_category(init_db):
    cat = Category(name="Electronics")
    init_db.session.add(cat)
    init_db.session.commit()
    assert cat.id is not None
    assert cat.name == "Electronics"


def test_create_product(init_db):
    cat = Category(name="Books")
    init_db.session.add(cat)
    init_db.session.commit()
    p = Product(name="Flask Book", price=29.99, stock=10, category_id=cat.id)
    init_db.session.add(p)
    init_db.session.commit()
    assert p.id is not None
    assert p.category.name == "Books"


def test_create_user(init_db):
    user = User(username="alice", email="alice@test.com")
    init_db.session.add(user)
    init_db.session.commit()
    assert user.id is not None
    assert user.username == "alice"


def test_cart_relationship(init_db):
    user = User(username="bob", email="bob@test.com")
    init_db.session.add(user)
    init_db.session.commit()
    cart = Cart(user_id=user.id)
    init_db.session.add(cart)
    init_db.session.commit()
    assert user.cart is not None
    assert cart.user_id == user.id


def test_wishlist_relationship(init_db):
    user = User(username="carol", email="carol@test.com")
    init_db.session.add(user)
    init_db.session.commit()
    wl = Wishlist(user_id=user.id)
    init_db.session.add(wl)
    init_db.session.commit()
    assert user.wishlist is not None


def test_cart_products(init_db):
    p = Product(name="Item", price=10.0, stock=5)
    init_db.session.add(p)
    user = User(username="dan", email="dan@test.com")
    init_db.session.add(user)
    init_db.session.commit()
    cart = Cart(user_id=user.id)
    cart.products.append(p)
    init_db.session.add(cart)
    init_db.session.commit()
    assert p in cart.products


def test_wishlist_products(init_db):
    p = Product(name="Gift", price=20.0, stock=3)
    init_db.session.add(p)
    user = User(username="eve", email="eve@test.com")
    init_db.session.add(user)
    init_db.session.commit()
    wl = Wishlist(user_id=user.id)
    wl.products.append(p)
    init_db.session.add(wl)
    init_db.session.commit()
    assert p in wl.products
