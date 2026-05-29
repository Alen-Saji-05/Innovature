import { useState, useEffect } from "react";
import API from "./api/axios";
import "./App.css";

function App() {
  const [products, setProducts] = useState([]);
  const [categories, setCategories] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  // Filters & pagination state
  const [search, setSearch] = useState("");
  const [category, setCategory] = useState("");
  const [sort, setSort] = useState("");
  const [page, setPage] = useState(1);
  const [totalPages, setTotalPages] = useState(1);
  const [totalProducts, setTotalProducts] = useState(0);

  // Fetch categories once on mount
  useEffect(() => {
    API.get("/categories")
      .then((res) => setCategories(res.data))
      .catch(() => {});
  }, []);

  // Fetch products whenever filters or page change
  useEffect(() => {
    setLoading(true);
    setError("");

    const params = { page, limit: 8 };
    if (search) params.search = search;
    if (category) params.category = category;
    if (sort) params.sort = sort;

    API.get("/products", { params })
      .then((res) => {
        setProducts(res.data.products);
        setTotalPages(res.data.pages);
        setTotalProducts(res.data.total);
      })
      .catch(() => setError("Failed to load products. Is the backend running?"))
      .finally(() => setLoading(false));
  }, [search, category, sort, page]);

  // Reset to page 1 when filters change
  const handleSearch = (e) => {
    setSearch(e.target.value);
    setPage(1);
  };

  const handleCategory = (e) => {
    setCategory(e.target.value);
    setPage(1);
  };

  const handleSort = (e) => {
    setSort(e.target.value);
    setPage(1);
  };

  return (
    <div className="app">
      {/* Header */}
      <header className="header">
        <h1>ShopVibe</h1>
        <p>Browse our curated product collection</p>
      </header>

      {/* Controls: Search + Filters */}
      <div className="controls">
        <input
          id="search-input"
          className="search-input"
          type="text"
          placeholder="Search products..."
          value={search}
          onChange={handleSearch}
        />

        <select
          id="category-filter"
          className="filter-select"
          value={category}
          onChange={handleCategory}
        >
          <option value="">All Categories</option>
          {categories.map((cat) => (
            <option key={cat} value={cat}>{cat}</option>
          ))}
        </select>

        <select
          id="sort-filter"
          className="filter-select"
          value={sort}
          onChange={handleSort}
        >
          <option value="">Default Sort</option>
          <option value="price_asc">Price: Low → High</option>
          <option value="price_desc">Price: High → Low</option>
          <option value="rating">Top Rated</option>
        </select>
      </div>

      {/* Results count */}
      {!loading && !error && (
        <p className="results-count">
          Showing {products.length} of {totalProducts} products
        </p>
      )}

      {/* Loading */}
      {loading && (
        <div className="loading">
          <div className="spinner"></div>
          <p>Loading products...</p>
        </div>
      )}

      {/* Error */}
      {error && <div className="error">{error}</div>}

      {/* Product Grid */}
      {!loading && !error && products.length === 0 && (
        <div className="empty">No products found. Try a different search.</div>
      )}

      {!loading && !error && products.length > 0 && (
        <>
          <div className="product-grid">
            {products.map((product) => (
              <div className="product-card" key={product.id}>
                <img src={product.image} alt={product.name} loading="lazy" />
                <div className="product-info">
                  <h3>{product.name}</h3>
                  <div className="product-meta">
                    <span className="product-price">${product.price.toFixed(2)}</span>
                    <span className="product-rating">★ {product.rating}</span>
                  </div>
                  <span className="product-category">{product.category}</span>
                </div>
              </div>
            ))}
          </div>

          {/* Pagination */}
          {totalPages > 1 && (
            <div className="pagination">
              <button
                className="page-btn"
                disabled={page <= 1}
                onClick={() => setPage(page - 1)}
              >
                ← Prev
              </button>

              {Array.from({ length: totalPages }, (_, i) => i + 1).map((num) => (
                <button
                  key={num}
                  className={`page-btn ${num === page ? "active" : ""}`}
                  onClick={() => setPage(num)}
                >
                  {num}
                </button>
              ))}

              <button
                className="page-btn"
                disabled={page >= totalPages}
                onClick={() => setPage(page + 1)}
              >
                Next →
              </button>
            </div>
          )}
        </>
      )}
    </div>
  );
}

export default App;
