# Week 15 – Blog App (React Router v6)

A blog application built with React and React Router v6, demonstrating **route parameters**, **nested routes**, **category filters**, and **pagination**.

## Topics Covered

- React Router v6
- Route Parameters (`useParams`)
- Nested Routes (`Outlet`)
- Search Params (`useSearchParams`)

## Features

- **Paginated Blog List** – Posts are displayed 4 per page with Prev/Next and page number navigation.
- **Category Filters** – Filter posts by React, JavaScript, or CSS categories.
- **Single Blog Post View** – Dynamic route (`/blog/:id`) renders individual post content.
- **Nested Routes** – `/blog` uses a layout route with `<Outlet />` to render child routes.
- **Active Navigation** – `NavLink` highlights the current page in the navbar.

## Project Structure

```
src/
├── components/
│   ├── Navbar.jsx        # Navigation bar with NavLink
│   └── Navbar.css
├── data/
│   └── posts.js          # Mock blog post data (12 posts)
├── pages/
│   ├── Home.jsx          # Landing page
│   ├── Home.css
│   ├── BlogLayout.jsx    # Parent route with <Outlet />
│   ├── BlogLayout.css
│   ├── BlogList.jsx      # Paginated list + category filters
│   ├── BlogList.css
│   ├── BlogPost.jsx      # Single post view (useParams)
│   └── BlogPost.css
├── App.jsx               # Route definitions
├── App.css
├── main.jsx              # BrowserRouter setup
└── index.css             # Global styles
```

## Route Structure

| Path | Component | Description |
|------|-----------|-------------|
| `/` | `Home` | Landing page |
| `/blog` | `BlogLayout` → `BlogList` | Paginated blog list (nested index route) |
| `/blog/:id` | `BlogLayout` → `BlogPost` | Single post view (route parameter) |

## How to Run

```bash
npm install
npm run dev
```

## Tech Stack

- React 19
- React Router v6 (react-router-dom)
- Vite
- Vanilla CSS
