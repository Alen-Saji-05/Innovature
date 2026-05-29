# Week 17 – API Integration: E-Commerce Product Listing

A simple e-commerce application with a React frontend connected to a Flask backend API, demonstrating Axios instance setup, CORS configuration, and full API integration.

## Tech Stack

- **Frontend:** React (Vite), Axios
- **Backend:** Python, Flask, Flask-CORS

## Features

- Product listing with image, price, rating, and category
- Search products by name
- Filter by category
- Sort by price (low/high) and rating
- Pagination (8 products per page)
- CORS configured for cross-origin requests
- Axios instance with base URL and timeout

## Project Structure

```
week-17/
├── backend/
│   ├── app.py              # Flask API server
│   └── requirements.txt    # Python dependencies
└── frontend/
    ├── src/
    │   ├── api/
    │   │   └── axios.js    # Axios instance setup
    │   ├── App.jsx         # Main component (search, filters, grid, pagination)
    │   ├── App.css         # Application styles
    │   └── index.css       # Global styles & CSS variables
    ├── package.json
    └── vite.config.js
```

## API Endpoints

| Method | Endpoint          | Description                  | Query Params                                        |
|--------|-------------------|------------------------------|-----------------------------------------------------|
| GET    | `/api/products`   | Fetch products (filtered)    | `search`, `category`, `sort`, `min_price`, `max_price`, `page`, `limit` |
| GET    | `/api/categories` | Fetch all product categories | —                                                   |

## Setup & Run

### 1. Backend

```bash
cd backend
pip install -r requirements.txt
python app.py
```

Server starts at `http://localhost:5000`

### 2. Frontend

```bash
cd frontend
npm install
npm run dev
```

App opens at `http://localhost:5173`

## CORS Configuration

The Flask backend uses `flask-cors` to allow requests from the React dev server:

```python
CORS(app, origins=["http://localhost:5173", "http://localhost:5174"])
```

## Axios Instance

A reusable Axios instance is configured in `frontend/src/api/axios.js`:

```javascript
import axios from "axios";

const API = axios.create({
  baseURL: "http://localhost:5000/api",
  timeout: 5000,
  headers: { "Content-Type": "application/json" },
});
```
