import { useState, useCallback } from 'react';
import ProductTable from './components/ProductTable';
import ProductForm from './components/ProductForm';
import DeleteConfirm from './components/DeleteConfirm';
import Toast from './components/Toast';

// ── Sample seed data ─────────────────────────────────────────────
const INITIAL_PRODUCTS = [
  {
    id: 1,
    name: 'Wireless Headphones',
    price: 79.99,
    description: 'Noise-cancelling over-ear headphones with 30hr battery.',
    image: 'https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=200&q=80',
  },
  {
    id: 2,
    name: 'Mechanical Keyboard',
    price: 129.99,
    description: 'RGB backlit mechanical keyboard with Cherry MX switches.',
    image: 'https://images.unsplash.com/photo-1587829741301-dc798b83add3?w=200&q=80',
  },
  {
    id: 3,
    name: 'Smart Watch',
    price: 249.99,
    description: 'Fitness tracker with GPS, heart rate, and AMOLED display.',
    image: 'https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=200&q=80',
  },
];

let nextId = 4;

export default function App() {
  const [products, setProducts] = useState(INITIAL_PRODUCTS);
  const [formOpen, setFormOpen] = useState(false);
  const [editProduct, setEditProduct] = useState(null);
  const [deleteTarget, setDeleteTarget] = useState(null);
  const [toast, setToast] = useState(null);

  // ── Toast helper ────────────────────────────────────────────
  const showToast = useCallback((message, type = 'success') => {
    setToast({ message, type, key: Date.now() });
    setTimeout(() => setToast(null), 3000);
  }, []);

  // ── CRUD handlers ───────────────────────────────────────────
  const handleAdd = () => {
    setEditProduct(null);
    setFormOpen(true);
  };

  const handleEdit = (product) => {
    setEditProduct(product);
    setFormOpen(true);
  };

  const handleSave = (data) => {
    if (editProduct) {
      // Update existing
      setProducts((prev) =>
        prev.map((p) => (p.id === editProduct.id ? { ...p, ...data } : p))
      );
      showToast(`"${data.name}" updated successfully`);
    } else {
      // Create new
      setProducts((prev) => [...prev, { ...data, id: nextId++ }]);
      showToast(`"${data.name}" added successfully`);
    }
    setFormOpen(false);
    setEditProduct(null);
  };

  const handleDeleteConfirm = () => {
    setProducts((prev) => prev.filter((p) => p.id !== deleteTarget.id));
    showToast(`"${deleteTarget.name}" deleted`, 'success');
    setDeleteTarget(null);
  };

  // ── Computed stats ──────────────────────────────────────────
  const totalValue = products.reduce((s, p) => s + p.price, 0);

  return (
    <div className="app-container">
      {/* Header */}
      <header className="app-header">
        <h1>⚡ Product Admin</h1>
        <span className="header-badge">Dashboard</span>
      </header>

      <main className="main-content">
        {/* Stats */}
        <div className="stats-row">
          <div className="stat-card">
            <div className="stat-icon purple">📦</div>
            <div className="stat-info">
              <h3>{products.length}</h3>
              <p>Total Products</p>
            </div>
          </div>
          <div className="stat-card">
            <div className="stat-icon green">💰</div>
            <div className="stat-info">
              <h3>${totalValue.toFixed(2)}</h3>
              <p>Inventory Value</p>
            </div>
          </div>
          <div className="stat-card">
            <div className="stat-icon yellow">🖼️</div>
            <div className="stat-info">
              <h3>{products.filter((p) => p.image).length}</h3>
              <p>With Images</p>
            </div>
          </div>
        </div>

        {/* Product Table */}
        <ProductTable
          products={products}
          onAdd={handleAdd}
          onEdit={handleEdit}
          onDelete={setDeleteTarget}
        />
      </main>

      {/* Product Form Modal */}
      {formOpen && (
        <ProductForm
          product={editProduct}
          onSave={handleSave}
          onClose={() => {
            setFormOpen(false);
            setEditProduct(null);
          }}
        />
      )}

      {/* Delete Confirmation Modal */}
      {deleteTarget && (
        <DeleteConfirm
          product={deleteTarget}
          onConfirm={handleDeleteConfirm}
          onCancel={() => setDeleteTarget(null)}
        />
      )}

      {/* Toast */}
      {toast && <Toast message={toast.message} type={toast.type} key={toast.key} />}
    </div>
  );
}
