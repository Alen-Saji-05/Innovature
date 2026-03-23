# Week 8 — Two-Factor Authentication System

A simplified Flask-based 2FA authentication system with email OTP verification.

## Features

- **OTP Login** — 6-digit code sent via email, expires in 5 minutes
- **Password Hashing** — bcrypt
- **Role-Based Access** — `role_required()` middleware decorator
- **Account Lockout** — locked for 15 min after 5 failed attempts
- **JWT Tokens** — issued after successful OTP verification

## Setup

```bash
pip install -r requirements.txt
```

Edit `.env` with your email credentials (Gmail example):

```
MAIL_USERNAME=your-email@gmail.com
MAIL_PASSWORD=your-app-password
```

> **Tip:** For Gmail, generate an [App Password](https://support.google.com/accounts/answer/185833).

## Run

```bash
python app.py
```

Server starts at `http://localhost:5000`

## API Endpoints

| Method | Endpoint        | Description                        | Auth     |
|--------|-----------------|------------------------------------|----------|
| POST   | `/register`     | Register a new user                | None     |
| POST   | `/login`        | Password check → sends OTP email   | None     |
| POST   | `/verify-otp`   | Verify OTP → returns JWT token     | None     |
| GET    | `/dashboard`    | Protected route (any role)         | JWT      |
| GET    | `/admin`        | Admin-only route                   | JWT+Admin|
| GET    | `/users`        | List all users (admin-only)        | JWT+Admin|

## Usage Examples

### 1. Register
```json
POST /register
{ "email": "user@example.com", "password": "mypass123", "role": "user" }
```

### 2. Login (sends OTP to email)
```json
POST /login
{ "email": "user@example.com", "password": "mypass123" }
```

### 3. Verify OTP (get JWT)
```json
POST /verify-otp
{ "email": "user@example.com", "otp": "123456" }
```

### 4. Access Protected Route
```
GET /dashboard
Authorization: Bearer <your-jwt-token>
```
