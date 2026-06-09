import { Link } from "react-router-dom";
import "./Home.css";

function Home() {
  return (
    <div className="home">
      <div className="hero">
        <h1>Welcome to BlogApp</h1>
        <p>
          A React blog powered by live API data. Posts are fetched dynamically
          from JSONPlaceholder using Axios, with real-time loading states and
          infinite scroll.
        </p>
        <Link to="/blog" className="hero-btn">
          Browse Posts →
        </Link>
      </div>

      <div className="features">
        <div className="feature-card">
          <span className="feature-icon">🌐</span>
          <h3>Live API Data</h3>
          <p>Posts fetched from JSONPlaceholder API using Axios with async/await.</p>
        </div>
        <div className="feature-card">
          <span className="feature-icon">⏳</span>
          <h3>Loading & Error States</h3>
          <p>Graceful spinners while fetching, with retry on failure.</p>
        </div>
        <div className="feature-card">
          <span className="feature-icon">♾️</span>
          <h3>Infinite Scroll</h3>
          <p>Automatically loads more posts as you scroll using IntersectionObserver.</p>
        </div>
      </div>
    </div>
  );
}

export default Home;
