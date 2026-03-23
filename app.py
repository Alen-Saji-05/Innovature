"""
Week 8 — Two-Factor Authentication System
==========================================
Features:
  • OTP-based login verification via email
  • Expiring OTP (5 minutes)
  • Role-based permissions via middleware
  • Account lockout after 5 failed attempts
"""

import random, string
from datetime import datetime, timedelta
from functools import wraps

from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_jwt_extended import (
    JWTManager, create_access_token,
    jwt_required, get_jwt_identity, get_jwt
)
from flask_mail import Mail, Message
from dotenv import load_dotenv
import bcrypt, os

# ── Config ───────────────────────────────────────────────────────────────────

load_dotenv()

app = Flask(__name__)
app.config["SECRET_KEY"] = os.getenv("SECRET_KEY", "dev-secret")
app.config["JWT_SECRET_KEY"] = os.getenv("JWT_SECRET_KEY", "jwt-dev-secret")
app.config["JWT_ACCESS_TOKEN_EXPIRES"] = timedelta(hours=1)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///auth.db"

# Mail
app.config["MAIL_SERVER"] = os.getenv("MAIL_SERVER", "smtp.gmail.com")
app.config["MAIL_PORT"] = int(os.getenv("MAIL_PORT", 587))
app.config["MAIL_USE_TLS"] = os.getenv("MAIL_USE_TLS", "True") == "True"
app.config["MAIL_USERNAME"] = os.getenv("MAIL_USERNAME")
app.config["MAIL_PASSWORD"] = os.getenv("MAIL_PASSWORD")

db = SQLAlchemy(app)
jwt = JWTManager(app)
mail = Mail(app)

# ── Models ───────────────────────────────────────────────────────────────────

class User(db.Model):
    id              = db.Column(db.Integer, primary_key=True)
    email           = db.Column(db.String(120), unique=True, nullable=False)
    password_hash   = db.Column(db.String(200), nullable=False)
    role            = db.Column(db.String(20), default="user")        # user | admin
    failed_attempts = db.Column(db.Integer, default=0)
    locked_until    = db.Column(db.DateTime, nullable=True)


class OTP(db.Model):
    id         = db.Column(db.Integer, primary_key=True)
    user_id    = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    code       = db.Column(db.String(6), nullable=False)
    expires_at = db.Column(db.DateTime, nullable=False)

# ── Helpers ──────────────────────────────────────────────────────────────────

def generate_otp():
    """Return a random 6-digit OTP string."""
    return "".join(random.choices(string.digits, k=6))


def send_otp_email(email, otp_code):
    """Send the OTP code to the user's email."""
    msg = Message(
        subject="Your OTP Code",
        sender=app.config["MAIL_USERNAME"],
        recipients=[email],
        body=f"Your OTP code is: {otp_code}\n\nThis code expires in 5 minutes."
    )
    mail.send(msg)


def hash_password(password):
    return bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()


def check_password(password, hashed):
    return bcrypt.checkpw(password.encode(), hashed.encode())

# ── Middleware / Decorators ──────────────────────────────────────────────────

def role_required(required_role):
    """
    Middleware decorator — restricts access to users with the given role.
    Must be used AFTER @jwt_required().
    """
    def decorator(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            claims = get_jwt()
            if claims.get("role") != required_role:
                return jsonify(msg="Access denied: insufficient permissions"), 403
            return fn(*args, **kwargs)
        return wrapper
    return decorator

# ── Routes ───────────────────────────────────────────────────────────────────

# ---------- Register ----------

@app.route("/register", methods=["POST"])
def register():
    data  = request.get_json()
    email = data.get("email")
    password = data.get("password")
    role  = data.get("role", "user")          # default role is "user"

    if not email or not password:
        return jsonify(msg="Email and password are required"), 400

    if User.query.filter_by(email=email).first():
        return jsonify(msg="Email already registered"), 409

    user = User(
        email=email,
        password_hash=hash_password(password),
        role=role
    )
    db.session.add(user)
    db.session.commit()
    return jsonify(msg="User registered successfully"), 201


# ---------- Login (Step 1 — password check → send OTP) ----------

@app.route("/login", methods=["POST"])
def login():
    data     = request.get_json()
    email    = data.get("email")
    password = data.get("password")

    user = User.query.filter_by(email=email).first()
    if not user:
        return jsonify(msg="Invalid email or password"), 401

    # -- Check lockout --
    now = datetime.utcnow()
    if user.locked_until and user.locked_until > now:
        remaining = int((user.locked_until - now).total_seconds())
        return jsonify(msg=f"Account locked. Try again in {remaining} seconds."), 403

    # -- Verify password --
    if not check_password(password, user.password_hash):
        user.failed_attempts += 1
        if user.failed_attempts >= 5:
            user.locked_until = now + timedelta(minutes=15)
            user.failed_attempts = 0          # reset counter after lockout
            db.session.commit()
            return jsonify(msg="Account locked for 15 minutes due to too many failed attempts"), 403
        db.session.commit()
        return jsonify(msg=f"Invalid password. {5 - user.failed_attempts} attempts remaining."), 401

    # Password correct → reset failed attempts
    user.failed_attempts = 0
    db.session.commit()

    # -- Generate & send OTP --
    otp_code = generate_otp()
    otp = OTP(
        user_id=user.id,
        code=otp_code,
        expires_at=now + timedelta(minutes=5)
    )
    # Delete old OTPs for this user
    OTP.query.filter_by(user_id=user.id).delete()
    db.session.add(otp)
    db.session.commit()

    try:
        send_otp_email(user.email, otp_code)
    except Exception as e:
        return jsonify(msg=f"Failed to send OTP email: {str(e)}"), 500

    return jsonify(msg="OTP sent to your email. Please verify to complete login."), 200


# ---------- Verify OTP (Step 2 — OTP check → issue JWT) ----------

@app.route("/verify-otp", methods=["POST"])
def verify_otp():
    data  = request.get_json()
    email = data.get("email")
    code  = data.get("otp")

    user = User.query.filter_by(email=email).first()
    if not user:
        return jsonify(msg="Invalid email"), 401

    otp = OTP.query.filter_by(user_id=user.id, code=code).first()
    if not otp:
        return jsonify(msg="Invalid OTP"), 401

    if otp.expires_at < datetime.utcnow():
        db.session.delete(otp)
        db.session.commit()
        return jsonify(msg="OTP has expired. Please login again."), 401

    # OTP valid → delete it and issue JWT
    db.session.delete(otp)
    db.session.commit()

    access_token = create_access_token(
        identity=str(user.id),
        additional_claims={"role": user.role, "email": user.email}
    )
    return jsonify(access_token=access_token, msg="Login successful"), 200


# ---------- Protected Demo Routes ----------

@app.route("/dashboard", methods=["GET"])
@jwt_required()
def dashboard():
    identity = get_jwt_identity()
    claims   = get_jwt()
    return jsonify(
        msg="Welcome to the dashboard!",
        user_id=identity,
        email=claims.get("email"),
        role=claims.get("role")
    ), 200


@app.route("/admin", methods=["GET"])
@jwt_required()
@role_required("admin")
def admin_panel():
    return jsonify(msg="Welcome, Admin! You have full access."), 200


# ---------- Utility: view all users (admin only) ----------

@app.route("/users", methods=["GET"])
@jwt_required()
@role_required("admin")
def list_users():
    users = User.query.all()
    return jsonify(users=[
        {"id": u.id, "email": u.email, "role": u.role}
        for u in users
    ]), 200

# ── Run ──────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True, port=5000)
