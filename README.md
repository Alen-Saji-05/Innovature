# Week 13: React Basics — Dashboard UI

## Topics Covered
- **JSX Syntax** — Using JavaScript expressions inside markup
- **Components & Props** — Reusable function components receiving data via props
- **CSS Modules** — Scoped styling per component (`.module.css`)
- **Inline Styles** — Dynamic styles passed via `style={{ }}` attribute

## Assignment
Build a Dashboard UI with reusable components for stats, recent items, and announcements.

## Project Structure
```
src/
├── App.jsx                            # Main dashboard layout
├── App.css                            # Layout & responsive grid styles
├── index.css                          # Global styles (dark theme, fonts)
└── components/
    ├── StatsCard/
    │   ├── StatsCard.jsx              # Stat card component
    │   └── StatsCard.module.css       # Scoped styles
    ├── RecentItems/
    │   ├── RecentItems.jsx            # Recent items list component
    │   └── RecentItems.module.css     # Scoped styles
    └── Announcements/
        ├── Announcements.jsx          # Announcements list component
        └── Announcements.module.css   # Scoped styles
```

## Components

| Component | Props | Description |
|-----------|-------|-------------|
| `StatsCard` | `title`, `value`, `icon`, `trend` | Displays a single stat with trend indicator |
| `RecentItems` | `items` (array of objects) | Lists recent activity with status badges |
| `Announcements` | `items` (array of objects) | Displays announcements with badges and dates |

## Responsive Design
- Stats cards use `auto-fit` grid that adapts from 4 columns to 1 on small screens
- Bottom section switches from 2-column to single-column layout below 700px

## How to Run
```bash
npm install
npm run dev
```
Then open `http://localhost:5173/` in your browser.

## Tech Stack
- React 19 (Vite)
- CSS Modules for scoped styling
- Vanilla CSS for global styles
