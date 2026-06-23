# ShopSimple — Shopping Cart & Checkout

A simple, responsive shopping cart and checkout app built with React and Redux Toolkit.

## Topics Covered

- **Redux** for global state management (cart add/remove/checkout)
- **LocalStorage** for cart persistence across sessions

## Features

- Browse a product catalog
- Add / remove items from the cart
- Update item quantities
- Order summary with subtotal
- Checkout form with order confirmation
- Cart persisted in localStorage
- Fully responsive (mobile, tablet, desktop)

## Tech Stack

| Layer         | Technology              |
|---------------|-------------------------|
| Framework     | React 19 (Vite)         |
| State Mgmt    | Redux Toolkit           |
| Routing       | React Router DOM v7     |
| Icons         | Lucide React            |
| Styling       | Vanilla CSS (dark theme)|

## Getting Started

```bash
# Install dependencies
npm install

# Start dev server
npm run dev
```

The app runs at `http://localhost:5173`.

## Project Structure

```
src/
├── components/
│   ├── CartItem.jsx       # Single cart item with quantity controls
│   ├── Navbar.jsx         # Top nav with cart badge
│   └── ProductCard.jsx    # Product display card
├── data/
│   └── products.js        # Static product catalog
├── pages/
│   ├── CartPage.jsx       # Cart view with order summary
│   ├── CheckoutPage.jsx   # Checkout form & confirmation
│   └── ProductsPage.jsx   # Product listing grid
├── store/
│   ├── cartSlice.js       # Redux slice (actions, reducers, selectors)
│   └── store.js           # Redux store configuration
├── App.jsx                # Routes & layout
├── main.jsx               # Entry point (Provider + Router)
└── index.css              # Global styles
```

## Redux Flow

1. **addToCart** — Adds a product or increments its quantity
2. **removeFromCart** — Removes an item by ID
3. **updateQuantity** — Sets quantity for an item
4. **clearCart** — Empties the entire cart
5. **checkout** — Clears cart and shows success screen

All actions automatically sync state to `localStorage`.
