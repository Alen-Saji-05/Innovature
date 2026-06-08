# Week 18 – JWT Authentication Flow

A minimal React app demonstrating a **secure login/logout flow** with protected routes and refresh token support.

## Features

| Feature | Implementation |
|---|---|
| **Token Storage** | `localStorage` (access + refresh tokens) |
| **Protected Routes** | `<ProtectedRoute>` wrapper redirects to `/login` if unauthenticated |
| **Refresh Tokens** | Auto-refresh scheduled 1 min before access token expiry |
| **Login / Logout** | Form-based login, clears tokens on logout |

## Project Structure

```
src/
├── auth.jsx            # AuthContext – login, logout, refresh, token helpers
├── ProtectedRoute.jsx  # Route guard component
├── Login.jsx           # Login page
├── Dashboard.jsx       # Protected dashboard page
├── App.jsx             # Router setup
├── index.css           # Styles
└── main.jsx            # Entry point
```

## How It Works

1. **Login** – User submits credentials → mock API returns an access token (15 min) and a refresh token (7 days) → stored in `localStorage`.
2. **Session Restore** – On mount, `AuthProvider` checks for a valid stored token and restores the session.
3. **Auto Refresh** – A timer fires 1 minute before the access token expires, calling the mock refresh endpoint to get new tokens silently.
4. **Protected Routes** – `<ProtectedRoute>` reads auth state; unauthenticated users are redirected to `/login`.
5. **Logout** – Clears tokens from storage and cancels the refresh timer.

## Quick Start

```bash
npm install
npm run dev
```

**Demo credentials:** `admin@demo.com` / `password123`

## Security Notes

- This demo uses `localStorage` for simplicity. In production, store tokens in **httpOnly cookies** to prevent XSS attacks.
- The mock API (`auth.jsx`) simulates JWT issuance. Replace `mockLogin` / `mockRefresh` with real API calls.
- Access tokens should be short-lived (15 min here); refresh tokens should be long-lived and rotated on each use.
