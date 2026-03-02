# Week 5 — User Notes API

A minimal Flask REST API with JWT authentication and CRUD operations for user-specific notes.

## Features

- **JWT Auth**: Register, Login, Logout (token blocklisting)
- **Notes CRUD**: Create, Read, Update, Delete — scoped per user
- **SQLite** storage, single-file app (~100 lines)
- **Postman collection** included for easy testing

## Setup

```bash
pip install -r requirements.txt
python app.py
```

Server runs at `http://127.0.0.1:5000`

## API Endpoints

| Method | Endpoint      | Auth | Description             |
| ------ | ------------- | ---- | ----------------------- |
| POST   | `/register`   | ✗    | Create a new user       |
| POST   | `/login`      | ✗    | Get JWT access token    |
| POST   | `/logout`     | ✓    | Blocklist current token |
| GET    | `/notes`      | ✓    | List all user's notes   |
| POST   | `/notes`      | ✓    | Create a new note       |
| GET    | `/notes/<id>` | ✓    | Get a single note       |
| PUT    | `/notes/<id>` | ✓    | Update a note           |
| DELETE | `/notes/<id>` | ✓    | Delete a note           |

## Testing with Postman

1. Import `postman_collection.json` into Postman
2. Run **Register** → **Login** (token is auto-saved)
3. Test any Notes endpoint

## Tech Stack

- Python 3, Flask, Flask-JWT-Extended, Flask-SQLAlchemy, SQLite
