import { useState, useEffect } from "react";
import { useParams, Link } from "react-router-dom";
import axios from "axios";
import "./BlogPost.css";

const API_URL = "https://jsonplaceholder.typicode.com/posts";

// Single blog post view — fetches from live API using route parameter :id
function BlogPost() {
  const { id } = useParams();
  const [post, setPost] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    const fetchPost = async () => {
      setLoading(true);
      setError(null);

      try {
        const response = await axios.get(`${API_URL}/${id}`);
        setPost(response.data);
      } catch (err) {
        setError(err.message || "Failed to load this post.");
      } finally {
        setLoading(false);
      }
    };

    fetchPost();
  }, [id]);

  // Loading state
  if (loading) {
    return (
      <div className="post-loading">
        <div className="spinner"></div>
        <p>Loading post...</p>
      </div>
    );
  }

  // Error state
  if (error) {
    return (
      <div className="post-not-found">
        <h2>Error</h2>
        <p>{error}</p>
        <Link to="/blog" className="back-link">
          ← Back to Blog
        </Link>
      </div>
    );
  }

  // Post not found
  if (!post) {
    return (
      <div className="post-not-found">
        <h2>Post Not Found</h2>
        <p>The blog post you are looking for does not exist.</p>
        <Link to="/blog" className="back-link">
          ← Back to Blog
        </Link>
      </div>
    );
  }

  return (
    <article className="blog-post">
      <Link to="/blog" className="back-link">
        ← Back to Blog
      </Link>

      <header className="blog-post-header">
        <span className="blog-post-category">Post #{post.id}</span>
        <h1 className="blog-post-title">{post.title}</h1>
        <div className="blog-post-meta">
          <span>By User {post.userId}</span>
        </div>
      </header>

      <div className="blog-post-content">
        <p>{post.body}</p>
      </div>
    </article>
  );
}

export default BlogPost;
