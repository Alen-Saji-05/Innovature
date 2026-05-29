import { useState, useEffect, useRef, useCallback } from "react";
import { Link } from "react-router-dom";
import axios from "axios";
import "./BlogList.css";

const API_URL = "https://jsonplaceholder.typicode.com/posts";
const POSTS_PER_PAGE = 10;

function BlogList() {
  const [posts, setPosts] = useState([]);
  const [page, setPage] = useState(1);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [hasMore, setHasMore] = useState(true);

  // Ref for the sentinel element at the bottom of the list
  const observerRef = useRef(null);

  // Fetch posts from JSONPlaceholder API
  const fetchPosts = useCallback(async () => {
    if (loading || !hasMore) return;

    setLoading(true);
    setError(null);

    try {
      const response = await axios.get(API_URL, {
        params: {
          _page: page,
          _limit: POSTS_PER_PAGE,
        },
      });

      const newPosts = response.data;

      // If fewer posts returned than limit, no more pages
      if (newPosts.length < POSTS_PER_PAGE) {
        setHasMore(false);
      }

      setPosts((prev) => [...prev, ...newPosts]);
    } catch (err) {
      setError(err.message || "Failed to fetch posts. Please try again.");
    } finally {
      setLoading(false);
    }
  }, [page, loading, hasMore]);

  // Fetch when page changes
  useEffect(() => {
    fetchPosts();
  }, [page]);

  // IntersectionObserver for infinite scroll
  const lastPostRef = useCallback(
    (node) => {
      if (loading) return;

      // Disconnect previous observer
      if (observerRef.current) observerRef.current.disconnect();

      observerRef.current = new IntersectionObserver((entries) => {
        if (entries[0].isIntersecting && hasMore && !loading) {
          setPage((prev) => prev + 1);
        }
      });

      if (node) observerRef.current.observe(node);
    },
    [loading, hasMore]
  );

  // Retry handler
  const handleRetry = () => {
    setError(null);
    fetchPosts();
  };

  return (
    <div className="blog-list">
      <h1 className="blog-list-title">Blog Posts</h1>
      <p className="blog-list-subtitle">
        Live posts from JSONPlaceholder API — scroll down to load more
      </p>

      {/* Error State */}
      {error && (
        <div className="error-box">
          <span className="error-icon">⚠️</span>
          <p>{error}</p>
          <button className="retry-btn" onClick={handleRetry}>
            Retry
          </button>
        </div>
      )}

      {/* Posts List */}
      <div className="posts-grid">
        {posts.map((post, index) => {
          const isLast = index === posts.length - 1;
          return (
            <article
              key={post.id}
              className="post-card"
              ref={isLast ? lastPostRef : null}
            >
              <span className="post-id">#{post.id}</span>
              <h2 className="post-title">
                <Link to={`/blog/${post.id}`}>{post.title}</Link>
              </h2>
              <p className="post-excerpt">{post.body}</p>
              <div className="post-meta">
                <span>User {post.userId}</span>
                <Link to={`/blog/${post.id}`} className="read-more">
                  Read More →
                </Link>
              </div>
            </article>
          );
        })}
      </div>

      {/* Loading State */}
      {loading && (
        <div className="loading-box">
          <div className="spinner"></div>
          <p>Loading posts...</p>
        </div>
      )}

      {/* End of Posts */}
      {!hasMore && posts.length > 0 && (
        <p className="end-message">You've reached the end — no more posts!</p>
      )}

      {/* Empty State (no posts and not loading) */}
      {!loading && !error && posts.length === 0 && (
        <p className="no-posts">No posts found.</p>
      )}
    </div>
  );
}

export default BlogList;
