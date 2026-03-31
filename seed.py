from extensions import db
from models import Category, Product, User, Cart, Wishlist


def seed_data():
    """Run once to populate sample data."""
    if Category.query.first():
        print("DB already seeded.")
        return

    # Categories
    cats = [Category(name=n) for n in ["Electronics", "Clothing", "Books", "Home"]]
    db.session.add_all(cats)
    db.session.commit()

    # Products
    products = [
        Product(name="Wireless Earbuds", price=49.99, stock=100, category_id=1,
                description="Bluetooth 5.0 earbuds with noise cancellation"),
        Product(name="Smartphone", price=699.99, stock=50, category_id=1,
                description="6.5 inch AMOLED display"),
        Product(name="Laptop", price=1299.99, stock=30, category_id=1,
                description="16GB RAM, 512GB SSD"),
        Product(name="T-Shirt", price=19.99, stock=200, category_id=2,
                description="100% cotton crew neck"),
        Product(name="Jeans", price=59.99, stock=150, category_id=2,
                description="Slim fit denim"),
        Product(name="Python Crash Course", price=39.99, stock=80, category_id=3,
                description="Hands-on project-based introduction"),
        Product(name="Clean Code", price=34.99, stock=60, category_id=3,
                description="A handbook of agile software craftsmanship"),
        Product(name="Desk Lamp", price=29.99, stock=120, category_id=4,
                description="LED desk lamp with adjustable brightness"),
        Product(name="Coffee Maker", price=89.99, stock=45, category_id=4,
                description="12-cup programmable coffee maker"),
        Product(name="Keyboard", price=79.99, stock=90, category_id=1,
                description="Mechanical keyboard with RGB lighting"),
    ]
    db.session.add_all(products)
    db.session.commit()

    # User
    user = User(username="demo_user", email="demo@example.com")
    db.session.add(user)
    db.session.commit()
    db.session.add(Cart(user_id=user.id))
    db.session.add(Wishlist(user_id=user.id))
    db.session.commit()

    print("Database seeded!")
