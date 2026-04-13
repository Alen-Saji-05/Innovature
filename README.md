# Week 11 – E-commerce Backend API (Testing & Coverage)

Advanced ORM & Pagination assignment: a Flask REST API for an e-commerce platform with full unit and integration tests.

## Features

| Feature | Details |
|---|---|
| **Models** | Product, Category, User, Cart, Wishlist |
| **Search** | Search products by name (`?search=`) |
| **Filters** | Filter by category (`?category_id=`), price range (`?min_price=&max_price=`) |
| **Sorting** | Sort by any field (`?sort=price&order=desc`) |
| **Pagination** | Page-based (`?page=1&per_page=5`) with metadata |
| **Aggregations** | `/products/stats` → count, avg/min/max price, total stock |
| **Extra Feature** | Wishlist – save products for later |

## DB Schema

```
Category  1──────M  Product
User      1──────1  Cart      M──────M  Product
User      1──────1  Wishlist  M──────M  Product
```

## Setup

### 1. Create MySQL Database

```sql
CREATE DATABASE ecommerce_db;
```

### 2. Install & Run

```bash
pip install -r requirements.txt
python app.py
```

On first run the database tables are auto-created. Seed sample data:

```bash
python -c "from app import create_app; from seed import seed_data; app=create_app(); app.app_context().push(); seed_data()"
```

Server runs at `http://127.0.0.1:5000`.

## API Endpoints

### Categories
| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/categories` | List all categories |
| POST | `/api/categories` | Create category |

### Products
| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/products` | List products (search/filter/paginate) |
| GET | `/api/products/<id>` | Get single product |
| POST | `/api/products` | Create product |
| PUT | `/api/products/<id>` | Update product |
| DELETE | `/api/products/<id>` | Delete product |
| GET | `/api/products/stats` | Aggregation stats |

**Query params:** `search`, `category_id`, `min_price`, `max_price`, `sort`, `order`, `page`, `per_page`

### Users
| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/users` | List all users |
| POST | `/api/users` | Create user (auto-creates cart & wishlist) |

### Cart
| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/cart/<user_id>` | View cart |
| POST | `/api/cart/<user_id>/add/<product_id>` | Add product to cart |
| DELETE | `/api/cart/<user_id>/remove/<product_id>` | Remove product from cart |

### Wishlist ⭐ (Extra Feature)
| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/wishlist/<user_id>` | View wishlist |
| POST | `/api/wishlist/<user_id>/add/<product_id>` | Add to wishlist |
| DELETE | `/api/wishlist/<user_id>/remove/<product_id>` | Remove from wishlist |

## Testing

**33 tests | 92% coverage** — see [COVERAGE_REPORT.md](COVERAGE_REPORT.md) for the full report.

```bash
pytest test_models.py test_routes.py test_mock_api.py --cov=app --cov=config --cov=extensions --cov=models --cov=routes --cov=schemas --cov-report=term-missing -v
```

| File | Tests | Description |
|---|---|---|
| `test_models.py` | 7 | Unit tests for all models and relationships |
| `test_routes.py` | 24 | Integration tests for all API endpoints |
| `test_mock_api.py` | 2 | Mock external API tests (payment + shipping) |

### Postman Integration Tests

Import `ecommerce_api.postman_collection.json` into Postman. 16 requests with `pm.test()` assertions.

## Tech Stack

- Python / Flask
- SQLAlchemy ORM + MySQL (PyMySQL driver)
- Marshmallow (serialization)
- pytest + pytest-cov (testing)
- Postman (integration testing)
