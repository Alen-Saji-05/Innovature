# Week 7 — Notes API with Public Sharing

A Flask REST API with JWT authentication, CRUD for notes, **categories** (one-to-many), **tags** (many-to-many), and **public share links** with optional expiry and access tracking.

## Features

- **JWT Auth**: Register, Login, Logout (token blocklisting)
- **Notes CRUD**: Create, Read — scoped per user
- **Categories** (one-to-many): Assign each note to a category
- **Tags** (many-to-many): Attach multiple tags to each note
- **Public Sharing**: Generate tokenised share links for notes, with optional expiry and access count tracking
- **SQLite** storage, single-file app
- **Postman collection** included for easy testing

## Setup

```bash
pip install -r requirements.txt
python app.py
```

Server runs at `http://127.0.0.1:5000`

---

## API Endpoints

### Auth

| Method | Endpoint    | Auth | Description             |
| ------ | ----------- | ---- | ----------------------- |
| POST   | `/register` | ✗    | Create a new user       |
| POST   | `/login`    | ✗    | Get JWT access token    |
| POST   | `/logout`   | ✓    | Blocklist current token |

### Categories

| Method | Endpoint      | Auth | Description         |
| ------ | ------------- | ---- | ------------------- |
| GET    | `/categories` | ✓    | List all categories |
| POST   | `/categories` | ✓    | Create a category   |

### Tags

| Method | Endpoint | Auth | Description   |
| ------ | -------- | ---- | ------------- |
| GET    | `/tags`  | ✓    | List all tags |
| POST   | `/tags`  | ✓    | Create a tag  |

### Notes

| Method | Endpoint | Auth | Description             |
| ------ | -------- | ---- | ----------------------- |
| GET    | `/notes` | ✓    | List notes for the user |
| POST   | `/notes` | ✓    | Create a note           |

### Public Sharing

| Method | Endpoint               | Auth | Description                             |
| ------ | ---------------------- | ---- | --------------------------------------- |
| POST   | `/notes/<id>/share`    | ✓    | Create a share link for a note          |
| GET    | `/share/<token>`       | ✗    | Access a shared note publicly (no auth) |
| GET    | `/share/<token>/stats` | ✓    | View access stats for a share link      |

---

## Request & Response Examples

### Register

```json
POST /register
{ "username": "alice", "password": "secret123" }

→ 201 { "message": "User created" }
```

### Login

```json
POST /login
{ "username": "alice", "password": "secret123" }

→ 200 { "access_token": "<jwt>" }
```

### Create a Category

```json
POST /categories
Authorization: Bearer <token>
{ "name": "Work" }

→ 201 { "category": { "id": 1, "name": "Work" } }
```

### Create a Tag

```json
POST /tags
Authorization: Bearer <token>
{ "name": "urgent" }

→ 201 { "tag": { "id": 1, "name": "urgent" } }
```

### Create a Note with Category & Tags

```json
POST /notes
Authorization: Bearer <token>
{
  "title": "Sprint Planning",
  "body": "Discuss Q2 goals",
  "category_id": 1,
  "tag_ids": [1]
}

→ 201 {
  "note": {
    "id": 1,
    "title": "Sprint Planning",
    "body": "Discuss Q2 goals",
    "category": { "id": 1, "name": "Work" },
    "tags": [{ "id": 1, "name": "urgent" }],
    "created_at": "...",
    "updated_at": "..."
  }
}
```

### Create a Share Link

```json
POST /notes/1/share
Authorization: Bearer <token>
{ "expires_in_days": 3 }

→ 201 {
  "share_url": "http://127.0.0.1:5000/share/abc123...",
  "expires_at": "2026-03-19T10:00:00+00:00"
}
```

Omit `expires_in_days` (or send `{}`) to create a link with no expiry.

### Access a Shared Note (No Auth Required)

```
GET /share/abc123...

→ 200 {
  "note": { ... },
  "access_count": 4
}
```

Returns `410 Link expired` if the link has passed its expiry date.

### View Share Link Stats

```
GET /share/abc123.../stats
Authorization: Bearer <token>

→ 200 {
  "token": "abc123...",
  "note_id": 1,
  "access_count": 4,
  "expires_at": "2026-03-19T10:00:00+00:00"
}
```

---

## Testing with Postman

1. Import `postman_collection.json` into Postman
2. Run **Register** → **Login** (JWT token is auto-saved to `{{token}}`)
3. Create a **Category** and a **Tag**
4. Create a **Note** referencing the category and tag IDs
5. Run **Create Share Link** — the share token is auto-saved to `{{share_token}}`
6. Run **Access Shared Note (Public)** — no auth header needed
7. Run **Share Link Stats** to verify the access count incremented

---

## Tech Stack

- Python 3, Flask, Flask-JWT-Extended, Flask-SQLAlchemy, SQLite
