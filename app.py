from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_jwt_extended import (
    JWTManager, create_access_token, jwt_required, get_jwt_identity, get_jwt
)
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime, timedelta, timezone
import os

# ── App Setup ──────────────────────────────────────────────
app = Flask(__name__)
app.config["SECRET_KEY"] = os.getenv("SECRET_KEY", "dev-secret")
app.config["JWT_SECRET_KEY"] = os.getenv("JWT_SECRET_KEY", "jwt-dev-secret")
app.config["JWT_ACCESS_TOKEN_EXPIRES"] = timedelta(hours=1)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///notes.db"

db = SQLAlchemy(app)
jwt = JWTManager(app)

# simple in-memory blocklist for logout
BLOCKLIST = set()

@jwt.token_in_blocklist_loader
def check_blocklist(jwt_header, jwt_payload):
    return jwt_payload["jti"] in BLOCKLIST

# ── Models ─────────────────────────────────────────────────

# Many-to-many association table: notes <-> tags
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
    notes = db.relationship("Note", backref="category", lazy=True)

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
    body = db.Column(db.Text, default="")
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    category_id = db.Column(db.Integer, db.ForeignKey("category.id"), nullable=True)
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))
    updated_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc),
                           onupdate=lambda: datetime.now(timezone.utc))
    tags = db.relationship("Tag", secondary=note_tags, lazy="subquery",
                           backref=db.backref("notes", lazy=True))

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

# ── Auth Routes ────────────────────────────────────────────
@app.route("/register", methods=["POST"])
def register():
    data = request.get_json()
    if User.query.filter_by(username=data["username"]).first():
        return jsonify(error="Username taken"), 409
    user = User(username=data["username"],
                password=generate_password_hash(data["password"]))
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

# ── Category CRUD ──────────────────────────────────────────
@app.route("/categories", methods=["GET"])
@jwt_required()
def list_categories():
    cats = Category.query.all()
    return jsonify(categories=[c.to_json() for c in cats]), 200

@app.route("/categories", methods=["POST"])
@jwt_required()
def create_category():
    data = request.get_json()
    name = data.get("name", "").strip()
    if not name:
        return jsonify(error="Name is required"), 400
    if Category.query.filter_by(name=name).first():
        return jsonify(error="Category already exists"), 409
    cat = Category(name=name)
    db.session.add(cat)
    db.session.commit()
    return jsonify(category=cat.to_json()), 201

@app.route("/categories/<int:cid>", methods=["PUT"])
@jwt_required()
def update_category(cid):
    cat = Category.query.get(cid)
    if not cat:
        return jsonify(error="Not found"), 404
    data = request.get_json()
    name = data.get("name", "").strip()
    if name:
        cat.name = name
    db.session.commit()
    return jsonify(category=cat.to_json()), 200

@app.route("/categories/<int:cid>", methods=["DELETE"])
@jwt_required()
def delete_category(cid):
    cat = Category.query.get(cid)
    if not cat:
        return jsonify(error="Not found"), 404
    db.session.delete(cat)
    db.session.commit()
    return jsonify(message="Category deleted"), 200

# ── Tag CRUD ───────────────────────────────────────────────
@app.route("/tags", methods=["GET"])
@jwt_required()
def list_tags():
    tags = Tag.query.all()
    return jsonify(tags=[t.to_json() for t in tags]), 200

@app.route("/tags", methods=["POST"])
@jwt_required()
def create_tag():
    data = request.get_json()
    name = data.get("name", "").strip()
    if not name:
        return jsonify(error="Name is required"), 400
    if Tag.query.filter_by(name=name).first():
        return jsonify(error="Tag already exists"), 409
    tag = Tag(name=name)
    db.session.add(tag)
    db.session.commit()
    return jsonify(tag=tag.to_json()), 201

@app.route("/tags/<int:tid>", methods=["PUT"])
@jwt_required()
def update_tag(tid):
    tag = Tag.query.get(tid)
    if not tag:
        return jsonify(error="Not found"), 404
    data = request.get_json()
    name = data.get("name", "").strip()
    if name:
        tag.name = name
    db.session.commit()
    return jsonify(tag=tag.to_json()), 200

@app.route("/tags/<int:tid>", methods=["DELETE"])
@jwt_required()
def delete_tag(tid):
    tag = Tag.query.get(tid)
    if not tag:
        return jsonify(error="Not found"), 404
    db.session.delete(tag)
    db.session.commit()
    return jsonify(message="Tag deleted"), 200

# ── Notes CRUD (with category, tags, filters, search) ─────
@app.route("/notes", methods=["GET"])
@jwt_required()
def list_notes():
    uid = int(get_jwt_identity())
    query = Note.query.filter_by(user_id=uid)

    # Filter by category name
    cat_name = request.args.get("category")
    if cat_name:
        query = query.join(Category).filter(Category.name.ilike(cat_name))

    # Filter by tag name
    tag_name = request.args.get("tag")
    if tag_name:
        query = query.filter(Note.tags.any(Tag.name.ilike(tag_name)))

    # Keyword search in title and body
    keyword = request.args.get("q")
    if keyword:
        like = f"%{keyword}%"
        query = query.filter(
            db.or_(Note.title.ilike(like), Note.body.ilike(like))
        )

    notes = query.all()
    return jsonify(notes=[note_json(n) for n in notes]), 200

@app.route("/notes", methods=["POST"])
@jwt_required()
def create_note():
    data = request.get_json()
    note = Note(
        title=data["title"],
        body=data.get("body", ""),
        user_id=int(get_jwt_identity()),
        category_id=data.get("category_id"),
    )
    # attach tags by ID list
    tag_ids = data.get("tag_ids", [])
    if tag_ids:
        note.tags = Tag.query.filter(Tag.id.in_(tag_ids)).all()
    db.session.add(note)
    db.session.commit()
    return jsonify(note=note_json(note)), 201

@app.route("/notes/<int:nid>", methods=["GET"])
@jwt_required()
def get_note(nid):
    note = Note.query.filter_by(id=nid, user_id=int(get_jwt_identity())).first()
    if not note:
        return jsonify(error="Not found"), 404
    return jsonify(note=note_json(note)), 200

@app.route("/notes/<int:nid>", methods=["PUT"])
@jwt_required()
def update_note(nid):
    note = Note.query.filter_by(id=nid, user_id=int(get_jwt_identity())).first()
    if not note:
        return jsonify(error="Not found"), 404
    data = request.get_json()
    note.title = data.get("title", note.title)
    note.body = data.get("body", note.body)
    if "category_id" in data:
        note.category_id = data["category_id"]
    if "tag_ids" in data:
        note.tags = Tag.query.filter(Tag.id.in_(data["tag_ids"])).all()
    db.session.commit()
    return jsonify(note=note_json(note)), 200

@app.route("/notes/<int:nid>", methods=["DELETE"])
@jwt_required()
def delete_note(nid):
    note = Note.query.filter_by(id=nid, user_id=int(get_jwt_identity())).first()
    if not note:
        return jsonify(error="Not found"), 404
    db.session.delete(note)
    db.session.commit()
    return jsonify(message="Deleted"), 200

# ── Run ────────────────────────────────────────────────────
if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True, port=5000)
