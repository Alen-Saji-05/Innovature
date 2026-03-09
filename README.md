# Week 6 — Notes API with Categories, Tags & Search

A Flask REST API with JWT authentication, CRUD for notes, **categories** (one-to-many), **tags** (many-to-many), filtering, and keyword search.

## Features

- **JWT Auth**: Register, Login, Logout (token blocklisting)
- **Notes CRUD**: Create, Read, Update, Delete — scoped per user
- **Categories** (one-to-many): Assign each note to a category
- **Tags** (many-to-many): Attach multiple tags to each note
- **Filtering**: Filter notes by category or tag name
- **Keyword Search**: Search notes by keyword in title/body
- **SQLite** storage, single-file app
- **Postman collection** included for easy testing

## Setup

```bash
pip install -r requirements.txt
python app.py
```

Server runs at `http://127.0.0.1:5000`

## API Endpoints

### Auth

| Method | Endpoint    | Auth | Description             |
| ------ | ----------- | ---- | ----------------------- |
| POST   | `/register` | ✗    | Create a new user       |
| POST   | `/login`    | ✗    | Get JWT access token    |
| POST   | `/logout`   | ✓    | Blocklist current token |

### Categories

| Method | Endpoint           | Auth | Description         |
| ------ | ------------------ | ---- | ------------------- |
| GET    | `/categories`      | ✓    | List all categories |
| POST   | `/categories`      | ✓    | Create a category   |
| PUT    | `/categories/<id>` | ✓    | Update a category   |
| DELETE | `/categories/<id>` | ✓    | Delete a category   |

### Tags

| Method | Endpoint     | Auth | Description   |
| ------ | ------------ | ---- | ------------- |
| GET    | `/tags`      | ✓    | List all tags |
| POST   | `/tags`      | ✓    | Create a tag  |
| PUT    | `/tags/<id>` | ✓    | Update a tag  |
| DELETE | `/tags/<id>` | ✓    | Delete a tag  |

### Notes

| Method | Endpoint      | Auth | Description                  |
| ------ | ------------- | ---- | ---------------------------- |
| GET    | `/notes`      | ✓    | List / filter / search notes |
| POST   | `/notes`      | ✓    | Create a note                |
| GET    | `/notes/<id>` | ✓    | Get a single note            |
| PUT    | `/notes/<id>` | ✓    | Update a note                |
| DELETE | `/notes/<id>` | ✓    | Delete a note                |

### Filtering & Search (query params on `GET /notes`)

| Param      | Example                | Description                    |
| ---------- | ---------------------- | ------------------------------ |
| `category` | `/notes?category=Work` | Filter by category name        |
| `tag`      | `/notes?tag=urgent`    | Filter by tag name             |
| `q`        | `/notes?q=meeting`     | Search title & body by keyword |

Multiple filters can be combined: `/notes?category=Work&tag=urgent&q=meeting`

## Request Examples

### Create a Note with Category & Tags

```json
POST /notes
{
  "title": "Sprint Planning",
  "body": "Discuss Q2 goals",
  "category_id": 1,
  "tag_ids": [1, 3]
}
```

### Update a Note's Category & Tags

```json
PUT /notes/1
{
  "category_id": 2,
  "tag_ids": [2]
}
```

## Testing with Postman

1. Import `postman_collection.json` into Postman
2. Run **Register** → **Login** (token is auto-saved)
3. Create categories and tags first
4. Create notes with `category_id` and `tag_ids`
5. Test filtering: `GET /notes?category=Work`, `GET /notes?tag=urgent`, `GET /notes?q=meeting`

## Tech Stack

- Python 3, Flask, Flask-JWT-Extended, Flask-SQLAlchemy, SQLite
