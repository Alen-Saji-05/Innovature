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
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)

class Note(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    body = db.Column(db.Text, default="")
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))
    updated_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc),
                           onupdate=lambda: datetime.now(timezone.utc))

def note_json(n):
    return {"id": n.id, "title": n.title, "body": n.body,
            "created_at": n.created_at.isoformat(), "updated_at": n.updated_at.isoformat()}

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

# ── Notes CRUD ─────────────────────────────────────────────
@app.route("/notes", methods=["GET"])
@jwt_required()
def list_notes():
    notes = Note.query.filter_by(user_id=int(get_jwt_identity())).all()
    return jsonify(notes=[note_json(n) for n in notes]), 200

@app.route("/notes", methods=["POST"])
@jwt_required()
def create_note():
    data = request.get_json()
    note = Note(title=data["title"], body=data.get("body", ""),
                user_id=int(get_jwt_identity()))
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
