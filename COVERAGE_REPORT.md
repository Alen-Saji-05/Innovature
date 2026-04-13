# Test Coverage Report

**Date:** 2026-04-13  
**Framework:** pytest + pytest-cov  
**Total Tests:** 33 passed, 0 failed  
**Overall Coverage:** 92%

---

## Coverage Summary

| File | Stmts | Miss | Cover | Missing Lines |
|---|---|---|---|---|
| `app.py` | 17 | 2 | 88% | 23-24 |
| `config.py` | 4 | 0 | 100% | — |
| `extensions.py` | 4 | 0 | 100% | — |
| `models.py` | 30 | 0 | 100% | — |
| `routes.py` | 118 | 0 | 100% | — |
| `schemas.py` | 21 | 0 | 100% | — |
| `seed.py` | 19 | 16 | 16% | 7-50 |
| **TOTAL** | **213** | **18** | **92%** | |

> `seed.py` is a one-time data seeder, not core logic. Excluding it, coverage is **98%**.
> `app.py` lines 23-24 are the `if __name__ == "__main__"` block (not executed during tests).

---

## Test Breakdown

### Unit Tests — Models (`test_models.py`) — 7 tests

| Test | What it verifies |
|---|---|
| `test_create_category` | Category creation and field values |
| `test_create_product` | Product creation with category foreign key |
| `test_create_user` | User creation and field values |
| `test_cart_relationship` | User ↔ Cart one-to-one relationship |
| `test_wishlist_relationship` | User ↔ Wishlist one-to-one relationship |
| `test_cart_products` | Cart ↔ Product many-to-many relationship |
| `test_wishlist_products` | Wishlist ↔ Product many-to-many relationship |

### Integration Tests — Routes (`test_routes.py`) — 24 tests

| Test | What it verifies |
|---|---|
| `test_create_category` | POST `/api/categories` → 201 |
| `test_get_categories` | GET `/api/categories` → list |
| `test_create_product` | POST `/api/products` → 201 |
| `test_get_products` | GET `/api/products` → paginated response |
| `test_get_product_by_id` | GET `/api/products/1` → single product |
| `test_get_product_not_found` | GET `/api/products/999` → 404 |
| `test_update_product` | PUT `/api/products/1` → updated fields |
| `test_delete_product` | DELETE `/api/products/1` → 204 |
| `test_product_search` | `?search=lap` → filtered results |
| `test_product_filter_by_category` | `?category_id=1` → filtered results |
| `test_product_filter_by_price` | `?min_price=10&max_price=100` → filtered |
| `test_product_sorting` | `?sort=price&order=desc` → sorted |
| `test_product_pagination` | `?page=1&per_page=3` → paginated |
| `test_product_stats` | GET `/api/products/stats` → aggregations |
| `test_create_user` | POST `/api/users` → 201 + auto cart/wishlist |
| `test_get_users` | GET `/api/users` → list |
| `test_get_cart` | GET `/api/cart/1` → empty cart |
| `test_add_to_cart` | POST `/api/cart/1/add/1` → added |
| `test_add_to_cart_duplicate` | Duplicate add → still 1 item (idempotent) |
| `test_remove_from_cart` | DELETE `/api/cart/1/remove/1` → removed |
| `test_get_wishlist` | GET `/api/wishlist/1` → 200 |
| `test_add_to_wishlist` | POST `/api/wishlist/1/add/1` → added |
| `test_add_to_wishlist_duplicate` | Duplicate add → still 1 item |
| `test_remove_from_wishlist` | DELETE `/api/wishlist/1/remove/1` → removed |

### Mock External API Tests (`test_mock_api.py`) — 2 tests

| Test | What it verifies |
|---|---|
| `test_mock_external_payment` | Mocks `requests.post` to payment gateway — asserts success status and transaction ID |
| `test_mock_external_shipping` | Mocks `requests.get` to shipping API — asserts carrier name and rate |

---

## How to Reproduce

```bash
pytest test_models.py test_routes.py test_mock_api.py --cov=app --cov=config --cov=extensions --cov=models --cov=routes --cov=schemas --cov-report=term-missing -v
```
