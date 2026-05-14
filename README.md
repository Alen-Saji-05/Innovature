# Week 14: Multi-Step Registration Form

A React application featuring a multi-step registration form with validation, a progress bar, and local storage persistence.

## Topics Covered

- Controlled and uncontrolled components
- Form validation
- `useState` hook

## Features

- **Multi-step form** — 3 steps: Account → Personal → Preferences
- **Controlled inputs** — All fields managed with `useState` and `onChange`
- **Validation** — Email format, password length (min 8 chars), confirm password match, required fields
- **Password strength indicator** — Visual bar showing weak / medium / strong
- **Progress bar** — Tracks current step with color-coded segments
- **Local storage** — Form data auto-saves and persists across page refreshes
- **Success screen** — Displays a summary of submitted data

## Tech Stack

- React 19 (Vite)
- Vanilla CSS
- localStorage API

## Getting Started

```bash
npm install
npm run dev
```

Open [http://localhost:5173](http://localhost:5173) in your browser.

## Project Structure

```
src/
├── App.jsx       # Main component (multi-step form logic + UI)
├── App.css       # All component styles
├── index.css     # Global reset & base styles
└── main.jsx      # Entry point
```

## How It Works

1. **Step 1 (Account)** — Enter email, password, and confirm password. Validates email format and password requirements.
2. **Step 2 (Personal)** — Enter first name, last name, and optional phone number.
3. **Step 3 (Preferences)** — Select a role and opt-in to newsletter.
4. **Submit** — Displays a success screen with all entered data. Click "Start Over" to reset.

Form data is saved to `localStorage` on every keystroke, so progress is preserved even if you close the browser.
