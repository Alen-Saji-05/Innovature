from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_jwt_extended import (
    JWTManager, create_access_token, jwt_required, get_jwt_identity, get_jwt
)
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime, timedelta, timezone
import os
import uuid

app = Flask(__name__)

app.config["SECRET_KEY"] = os.getenv("SECRET_KEY", "dev-secret")
app.config["JWT_SECRET_KEY"] = os.getenv("JWT_SECRET_KEY", "jwt-dev-secret")
app.config["JWT_ACCESS_TOKEN_EXPIRES"] = timedelta(hours=1)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///notes.db"

db = SQLAlchemy(app)
jwt = JWTManager(app)

BLOCKLIST = set()


@jwt.token_in_blocklist_loader
def check_blocklist(jwt_header, jwt_payload):
    return jwt_payload["jti"] in BLOCKLIST


# -------------------
# Database Models
# -------------------

note_tags = db.Table(
    "note_tags",
    db.Column("note_id", db.Integer, db.ForeignKey("note.id"), primary_key=True),
    db.Column("tag_id", db.Integer, db.ForeignKey("tag.id"), primary_key=True),
)


class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)


class Category(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), unique=True, nullable=False)

    def to_json(self):
        return {"id": self.id, "name": self.name}


class Tag(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), unique=True, nullable=False)

    def to_json(self):
        return {"id": self.id, "name": self.name}


class Note(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    body = db.Column(db.Text)

    user_id = db.Column(db.Integer, db.ForeignKey("user.id"))
    category_id = db.Column(db.Integer, db.ForeignKey("category.id"))

    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))
    updated_at = db.Column(
        db.DateTime,
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
    )

    tags = db.relationship("Tag", secondary=note_tags)

    category = db.relationship("Category")


class ShareLink(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    token = db.Column(db.String(64), unique=True, nullable=False)

    note_id = db.Column(db.Integer, db.ForeignKey("note.id"))
    note = db.relationship("Note")

    expires_at = db.Column(db.DateTime)

    access_count = db.Column(db.Integer, default=0)

    created_at = db.Column(
        db.DateTime, default=lambda: datetime.now(timezone.utc)
    )


def note_json(n):
    return {
        "id": n.id,
        "title": n.title,
        "body": n.body,
        "category": n.category.to_json() if n.category else None,
        "tags": [t.to_json() for t in n.tags],
        "created_at": n.created_at.isoformat(),
        "updated_at": n.updated_at.isoformat(),
    }


# -------------------
# Auth Routes
# -------------------

@app.route("/register", methods=["POST"])
def register():
    data = request.get_json()

    if User.query.filter_by(username=data["username"]).first():
        return jsonify(error="Username taken"), 409

    user = User(
        username=data["username"],
        password=generate_password_hash(data["password"])
    )

    db.session.add(user)
    db.session.commit()

    return jsonify(message="User created"), 201


@app.route("/login", methods=["POST"])
def login():
    data = request.get_json()

    user = User.query.filter_by(username=data["username"]).first()

    if not user or not check_password_hash(user.password, data["password"]):
        return jsonify(error="Bad credentials"), 401

    token = create_access_token(identity=str(user.id))

    return jsonify(access_token=token), 200


@app.route("/logout", methods=["POST"])
@jwt_required()
def logout():
    BLOCKLIST.add(get_jwt()["jti"])
    return jsonify(message="Logged out"), 200


# -------------------
# Category Routes
# -------------------

@app.route("/categories", methods=["GET"])
@jwt_required()
def list_categories():
    cats = Category.query.all()
    return jsonify(categories=[c.to_json() for c in cats])


@app.route("/categories", methods=["POST"])
@jwt_required()
def create_category():
    data = request.get_json()

    name = data.get("name")

    if Category.query.filter_by(name=name).first():
        return jsonify(error="Category exists"), 409

    cat = Category(name=name)

    db.session.add(cat)
    db.session.commit()

    return jsonify(category=cat.to_json()), 201


# -------------------
# Tag Routes
# -------------------

@app.route("/tags", methods=["GET"])
@jwt_required()
def list_tags():
    tags = Tag.query.all()
    return jsonify(tags=[t.to_json() for t in tags])


@app.route("/tags", methods=["POST"])
@jwt_required()
def create_tag():
    data = request.get_json()

    tag = Tag(name=data["name"])

    db.session.add(tag)
    db.session.commit()

    return jsonify(tag=tag.to_json()), 201


# -------------------
# Notes CRUD
# -------------------

@app.route("/notes", methods=["POST"])
@jwt_required()
def create_note():
    data = request.get_json()

    note = Note(
        title=data["title"],
        body=data.get("body", ""),
        user_id=int(get_jwt_identity()),
        category_id=data.get("category_id")
    )

    tag_ids = data.get("tag_ids", [])

    if tag_ids:
        note.tags = Tag.query.filter(Tag.id.in_(tag_ids)).all()

    db.session.add(note)
    db.session.commit()

    return jsonify(note=note_json(note)), 201


@app.route("/notes", methods=["GET"])
@jwt_required()
def list_notes():
    uid = int(get_jwt_identity())

    notes = Note.query.filter_by(user_id=uid).all()

    return jsonify(notes=[note_json(n) for n in notes])


# -------------------
# Share Link Endpoints
# -------------------

@app.route("/notes/<int:nid>/share", methods=["POST"])
@jwt_required()
def create_share_link(nid):

    note = Note.query.filter_by(
        id=nid,
        user_id=int(get_jwt_identity())
    ).first()

    if not note:
        return jsonify(error="Note not found"), 404

    data = request.get_json() or {}

    expires_at = None

    if "expires_in_days" in data:
        expires_at = datetime.now(timezone.utc) + timedelta(
            days=data["expires_in_days"]
        )

    token = uuid.uuid4().hex

    link = ShareLink(
        token=token,
        note_id=note.id,
        expires_at=expires_at
    )

    db.session.add(link)
    db.session.commit()

    return jsonify(
        share_url=f"http://127.0.0.1:5000/share/{token}",
        expires_at=expires_at.isoformat() if expires_at else None
    ), 201


@app.route("/share/<token>", methods=["GET"])
def access_shared_note(token):

    link = ShareLink.query.filter_by(token=token).first()

    if not link:
        return jsonify(error="Invalid link"), 404

    if link.expires_at and datetime.now(timezone.utc) > link.expires_at.replace(tzinfo=timezone.utc):
        return jsonify(error="Link expired"), 410

    link.access_count += 1
    db.session.commit()

    return jsonify(
        note=note_json(link.note),
        access_count=link.access_count
    )


@app.route("/share/<token>/stats", methods=["GET"])
@jwt_required()
def share_stats(token):

    link = ShareLink.query.filter_by(token=token).first()

    if not link:
        return jsonify(error="Not found"), 404

    return jsonify(
        token=link.token,
        note_id=link.note_id,
        access_count=link.access_count,
        expires_at=link.expires_at.isoformat() if link.expires_at else None
    )


# -------------------
# Run App
# -------------------

if __name__ == "__main__":

    with app.app_context():
        db.create_all()

    app.run(debug=True)