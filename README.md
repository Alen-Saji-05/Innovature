# Week 16 – Blog App with Live API (Fetch, Axios, useEffect)

A React blog application connected to a **live public API** (JSONPlaceholder), demonstrating **Axios**, **loading/error states**, **useEffect**, and **infinite scroll**.

## Topics Covered

- Fetch API vs Axios
- Loading and error state management
- `useEffect` hook for side effects
- IntersectionObserver API for infinite scroll

## Features

- **Live API Data** – Posts fetched dynamically from `https://jsonplaceholder.typicode.com/posts`.
- **Axios HTTP Client** – Clean request syntax with query params (`_page`, `_limit`).
- **Loading States** – Animated spinners displayed during API calls.
- **Error Handling** – Error messages with a retry button on fetch failure.
- **Infinite Scroll** – Posts auto-load as you scroll via IntersectionObserver.
- **Single Post View** – Individual post fetched by ID from the API.
- **Nested Routes** – React Router v6 layout routes with `<Outlet />`.

## Project Structure

```
src/
├── components/
│   ├── Navbar.jsx        # Navigation bar with NavLink
│   └── Navbar.css
├── data/
│   └── posts.js          # Original mock data (kept as reference)
├── pages/
│   ├── Home.jsx          # Landing page with feature cards
│   ├── Home.css
│   ├── BlogLayout.jsx    # Parent route with <Outlet />
│   ├── BlogLayout.css
│   ├── BlogList.jsx      # API-powered list + infinite scroll
│   ├── BlogList.css
│   ├── BlogPost.jsx      # Single post view (fetched by ID)
│   └── BlogPost.css
├── App.jsx               # Route definitions
├── App.css
├── main.jsx              # BrowserRouter setup
└── index.css             # Global styles
```

## API Endpoints Used

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/posts?_page=N&_limit=10` | GET | Paginated list of posts |
| `/posts/:id` | GET | Single post by ID |

## How to Run

```bash
npm install
npm run dev
```

## Tech Stack

- React 19
- Axios
- React Router v6
- Vite
- Vanilla CSS
