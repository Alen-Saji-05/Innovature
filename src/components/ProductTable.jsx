export default function ProductTable({ products, onAdd, onEdit, onDelete }) {
  return (
    <>
      <div className="toolbar">
        <h2>Products</h2>
        <button id="btn-add-product" className="btn btn-primary" onClick={onAdd}>
          + Add Product
        </button>
      </div>

      <div className="product-table-wrapper">
        <table className="product-table">
          <thead>
            <tr>
              <th>Image</th>
              <th>Name</th>
              <th>Description</th>
              <th>Price</th>
              <th>Actions</th>
            </tr>
          </thead>
          <tbody>
            {products.length === 0 ? (
              <tr>
                <td colSpan="5">
                  <div className="empty-state">
                    <div style={{ fontSize: '2.5rem', opacity: 0.3 }}>📦</div>
                    <p>No products yet. Click "Add Product" to get started.</p>
                  </div>
                </td>
              </tr>
            ) : (
              products.map((product) => (
                <tr key={product.id}>
                  <td>
                    {product.image ? (
                      <img
                        className="product-thumb"
                        src={product.image}
                        alt={product.name}
                      />
                    ) : (
                      <div
                        className="product-thumb"
                        style={{
                          display: 'flex',
                          alignItems: 'center',
                          justifyContent: 'center',
                          fontSize: '1.1rem',
                        }}
                      >
                        📷
                      </div>
                    )}
                  </td>
                  <td className="product-name">{product.name}</td>
                  <td style={{ color: 'var(--text-secondary)', maxWidth: 220, overflow: 'hidden', textOverflow: 'ellipsis', whiteSpace: 'nowrap' }}>
                    {product.description || '—'}
                  </td>
                  <td className="product-price">${product.price.toFixed(2)}</td>
                  <td>
                    <div className="actions-cell">
                      <button
                        id={`btn-edit-${product.id}`}
                        className="btn btn-secondary btn-sm"
                        onClick={() => onEdit(product)}
                      >
                        ✏️ Edit
                      </button>
                      <button
                        id={`btn-delete-${product.id}`}
                        className="btn btn-danger btn-sm"
                        onClick={() => onDelete(product)}
                      >
                        🗑️ Delete
                      </button>
                    </div>
                  </td>
                </tr>
              ))
            )}
          </tbody>
        </table>
      </div>
    </>
  );
}
