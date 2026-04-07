# Week 10: File Uploads & Media Handling

A minimal Flask REST API for product image uploads with automatic thumbnail generation, file validation, and product search.

## Features

- **Multiple Image Upload** — Upload several images per product in a single request
- **File Type Validation** — Only allows `png`, `jpg`, `jpeg`, `gif`, `webp`
- **File Size Validation** — Maximum 5 MB per file
- **Auto Thumbnail Generation** — Creates 150×150px thumbnails using Pillow
- **Image Deletion** — Removes original file, thumbnail, and DB record
- **🌟 Extra: Product Search** — Search products by name with their images

## Tech Stack

- Python 3 + Flask
- SQLAlchemy (SQLite)
- Pillow (image processing)

## Project Structure

```
week 10/
├── app.py              # Flask application (175 lines)
├── test_api.py         # Automated API test script
├── README.md
├── screenshots/        # API screenshots
│   ├── 1_list_products.png
│   ├── 2_product_images.png
│   ├── 3_search_products.png
│   └── 4_thumbnail_served.png
├── instance/
│   └── products.db     # SQLite database (auto-created)
└── media/
    ├── *.jpg / *.png   # Uploaded original images
    └── thumbnails/
        └── thumb_*     # Auto-generated 150×150 thumbnails
```

## Setup & Run

```bash
# Install dependencies
pip install flask flask-sqlalchemy pillow

# Start the server
python app.py

# Run automated tests (separate terminal)
python test_api.py
```

Server runs at `http://127.0.0.1:5000`

## API Endpoints

### Products

| Method | Endpoint | Description | Body |
|--------|----------|-------------|------|
| `POST` | `/api/products` | Create a product | `{"name": "Laptop", "price": 999.99}` |
| `GET` | `/api/products` | List all products | — |
| `GET` | `/api/search?q=<query>` | Search by name | — |

### Images

| Method | Endpoint | Description | Body |
|--------|----------|-------------|------|
| `POST` | `/api/products/<id>/images` | Upload images | `form-data: images` |
| `GET` | `/api/products/<id>/images` | Get product images | — |
| `DELETE` | `/api/images/<id>` | Delete an image | — |

### Media (Static Files)

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/media/<filename>` | Serve original image |
| `GET` | `/media/thumbnails/<filename>` | Serve thumbnail |

## API Usage Examples

### 1. Create a Product

```bash
curl -X POST http://127.0.0.1:5000/api/products \
  -H "Content-Type: application/json" \
  -d '{"name": "Laptop", "price": 999.99}'
```

**Response** `201`:
```json
{"id": 1, "name": "Laptop", "price": 999.99}
```

### 2. Upload Images

```bash
curl -X POST http://127.0.0.1:5000/api/products/1/images \
  -F "images=@photo1.png" \
  -F "images=@photo2.jpg"
```

**Response** `201`:
```json
{
  "message": "2 image(s) uploaded",
  "images": [
    {"filename": "1_20260407_photo1.png", "thumbnail": "thumb_1_20260407_photo1.png", "size_kb": 45.2},
    {"filename": "1_20260407_photo2.jpg", "thumbnail": "thumb_1_20260407_photo2.jpg", "size_kb": 32.1}
  ]
}
```

### 3. List Products

```bash
curl http://127.0.0.1:5000/api/products
```

**Response** `200`:
```json
[{"id": 1, "name": "Laptop", "price": 999.99, "image_count": 2}]
```

### 4. Get Product Images

```bash
curl http://127.0.0.1:5000/api/products/1/images
```

**Response** `200`:
```json
[
  {
    "id": 1,
    "url": "/media/1_20260407_photo1.png",
    "thumbnail_url": "/media/thumbnails/thumb_1_20260407_photo1.png",
    "size_kb": 45.2,
    "uploaded_at": "2026-04-07T16:09:22"
  }
]
```

### 5. Search Products

```bash
curl http://127.0.0.1:5000/api/search?q=lap
```

**Response** `200`:
```json
[
  {
    "id": 1, "name": "Laptop", "price": 999.99,
    "images": [
      {"url": "/media/1_20260407_photo1.png", "thumb": "/media/thumbnails/thumb_1_20260407_photo1.png"}
    ]
  }
]
```

### 6. Delete an Image

```bash
curl -X DELETE http://127.0.0.1:5000/api/images/1
```

**Response** `200`:
```json
{"message": "Image deleted"}
```

## Validation Rules

| Rule | Detail |
|------|--------|
| Allowed types | `png`, `jpg`, `jpeg`, `gif`, `webp` |
| Max file size | 5 MB (Flask config + post-save check) |
| Missing files | Returns `400` error |
| Invalid product | Returns `404` error |
| Invalid type | Returns `400` with allowed types listed |

## Screenshots

### 1. List Products — `GET /api/products`
![List Products](screenshots/1_list_products.png)

### 2. Product Images — `GET /api/products/1/images`
![Product Images](screenshots/2_product_images.png)

### 3. Search Products — `GET /api/search?q=lap`
![Search](screenshots/3_search_products.png)

### 4. Auto-Generated Thumbnail (150×150px)
![Thumbnail](screenshots/4_thumbnail_served.png)
