import ProductCard from '../components/ProductCard';
import products from '../data/products';

export default function ProductsPage() {
  return (
    <div className="page">
      <div className="page-header">
        <h1>Our Products</h1>
        <p>Browse our collection and add items to your cart.</p>
      </div>
      <div className="products-grid">
        {products.map((product) => (
          <ProductCard key={product.id} product={product} />
        ))}
      </div>
    </div>
  );
}
