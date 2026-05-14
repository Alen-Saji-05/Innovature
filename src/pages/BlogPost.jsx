import { useParams, Link } from "react-router-dom";
import posts from "../data/posts";
import "./BlogPost.css";

// Single blog post view using route parameters (:id)
function BlogPost() {
  const { id } = useParams(); // Extract the 'id' route parameter
  const post = posts.find((p) => p.id === parseInt(id, 10));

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
        <span className="blog-post-category">{post.category}</span>
        <h1 className="blog-post-title">{post.title}</h1>
        <div className="blog-post-meta">
          <span>By {post.author}</span>
          <span>•</span>
          <span>{post.date}</span>
        </div>
      </header>

      <div className="blog-post-content">
        <p>{post.content}</p>
      </div>
    </article>
  );
}

export default BlogPost;
