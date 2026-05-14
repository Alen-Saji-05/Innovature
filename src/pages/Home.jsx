import { Link } from "react-router-dom";
import "./Home.css";

function Home() {
  return (
    <div className="home">
      <div className="hero">
        <h1>Welcome to BlogApp</h1>
        <p>
          Explore articles on React, JavaScript, and CSS. Filter by category,
          browse paginated posts, and dive into detailed views.
        </p>
        <Link to="/blog" className="hero-btn">
          Browse Posts →
        </Link>
      </div>

      <div className="features">
        <div className="feature-card">
          <span className="feature-icon">📂</span>
          <h3>Category Filters</h3>
          <p>Filter posts by React, JavaScript, or CSS categories.</p>
        </div>
        <div className="feature-card">
          <span className="feature-icon">📄</span>
          <h3>Pagination</h3>
          <p>Browse through posts with easy page navigation.</p>
        </div>
        <div className="feature-card">
          <span className="feature-icon">🔗</span>
          <h3>Dynamic Routes</h3>
          <p>Each post has its own route using React Router v6.</p>
        </div>
      </div>
    </div>
  );
}

export default Home;
