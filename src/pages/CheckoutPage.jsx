import { useState } from 'react';
import { useSelector, useDispatch } from 'react-redux';
import { Link, Navigate } from 'react-router-dom';
import { CheckCircle, ArrowLeft } from 'lucide-react';
import {
  selectCartItems,
  selectCartTotal,
  checkout,
  selectCheckoutComplete,
  resetCheckout,
} from '../store/cartSlice';

export default function CheckoutPage() {
  const items = useSelector(selectCartItems);
  const total = useSelector(selectCartTotal);
  const checkoutComplete = useSelector(selectCheckoutComplete);
  const dispatch = useDispatch();

  const [form, setForm] = useState({
    name: '',
    email: '',
    address: '',
  });

  const handleChange = (e) => {
    setForm({ ...form, [e.target.name]: e.target.value });
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    dispatch(checkout());
  };

  // Redirect if cart is empty and not just checked out
  if (items.length === 0 && !checkoutComplete) {
    return <Navigate to="/cart" />;
  }

  // Success screen
  if (checkoutComplete) {
    return (
      <div className="page empty-state success">
        <CheckCircle size={72} strokeWidth={1.5} />
        <h2>Order Placed!</h2>
        <p>Thank you for your purchase. Your order has been confirmed.</p>
        <Link
          to="/"
          className="btn btn-primary"
          onClick={() => dispatch(resetCheckout())}
        >
          Continue Shopping
        </Link>
      </div>
    );
  }

  return (
    <div className="page">
      <div className="page-header">
        <h1>Checkout</h1>
        <p>Complete your order</p>
      </div>
      <div className="checkout-layout">
        <form className="checkout-form" onSubmit={handleSubmit}>
          <h2>Shipping Details</h2>
          <div className="form-group">
            <label htmlFor="name">Full Name</label>
            <input
              id="name"
              name="name"
              type="text"
              value={form.name}
              onChange={handleChange}
              placeholder="John Doe"
              required
            />
          </div>
          <div className="form-group">
            <label htmlFor="email">Email</label>
            <input
              id="email"
              name="email"
              type="email"
              value={form.email}
              onChange={handleChange}
              placeholder="john@example.com"
              required
            />
          </div>
          <div className="form-group">
            <label htmlFor="address">Shipping Address</label>
            <textarea
              id="address"
              name="address"
              value={form.address}
              onChange={handleChange}
              placeholder="123 Main St, City, Country"
              rows={3}
              required
            />
          </div>
          <button type="submit" className="btn btn-primary btn-full">
            Place Order — ${total.toFixed(2)}
          </button>
          <Link to="/cart" className="btn btn-ghost btn-full">
            <ArrowLeft size={16} /> Back to Cart
          </Link>
        </form>
        <div className="checkout-summary">
          <h2>Order Review</h2>
          {items.map((item) => (
            <div key={item.id} className="checkout-item">
              <img src={item.image} alt={item.name} />
              <div>
                <p className="checkout-item-name">{item.name}</p>
                <p className="checkout-item-qty">Qty: {item.quantity}</p>
              </div>
              <p className="checkout-item-price">
                ${(item.price * item.quantity).toFixed(2)}
              </p>
            </div>
          ))}
          <hr />
          <div className="summary-row total">
            <span>Total</span>
            <span>${total.toFixed(2)}</span>
          </div>
        </div>
      </div>
    </div>
  );
}
