import { useState } from "react";
import { Link, useSearchParams } from "react-router-dom";
import posts from "../data/posts";
import "./BlogList.css";

const POSTS_PER_PAGE = 4;
const categories = ["All", "React", "JavaScript", "CSS"];

function BlogList() {
  // useSearchParams to keep category & page in URL
  const [searchParams, setSearchParams] = useSearchParams();
  const currentCategory = searchParams.get("category") || "All";
  const currentPage = parseInt(searchParams.get("page") || "1", 10);

  // Filter posts by category
  const filteredPosts =
    currentCategory === "All"
      ? posts
      : posts.filter((post) => post.category === currentCategory);

  // Pagination calculations
  const totalPages = Math.ceil(filteredPosts.length / POSTS_PER_PAGE);
  const startIndex = (currentPage - 1) * POSTS_PER_PAGE;
  const paginatedPosts = filteredPosts.slice(
    startIndex,
    startIndex + POSTS_PER_PAGE
  );

  // Handle category change
  const handleCategoryChange = (category) => {
    setSearchParams({ category, page: "1" });
  };

  // Handle page change
  const handlePageChange = (page) => {
    setSearchParams({ category: currentCategory, page: String(page) });
  };

  return (
    <div className="blog-list">
      <h1 className="blog-list-title">Blog Posts</h1>

      {/* Category Filters */}
      <div className="category-filters">
        {categories.map((cat) => (
          <button
            key={cat}
            className={`category-btn ${
              currentCategory === cat ? "active" : ""
            }`}
            onClick={() => handleCategoryChange(cat)}
          >
            {cat}
          </button>
        ))}
      </div>

      {/* Post List */}
      <div className="posts-grid">
        {paginatedPosts.map((post) => (
          <article key={post.id} className="post-card">
            <span className="post-category">{post.category}</span>
            <h2 className="post-title">
              <Link to={`/blog/${post.id}`}>{post.title}</Link>
            </h2>
            <p className="post-excerpt">{post.excerpt}</p>
            <div className="post-meta">
              <span>{post.author}</span>
              <span>{post.date}</span>
            </div>
          </article>
        ))}
      </div>

      {paginatedPosts.length === 0 && (
        <p className="no-posts">No posts found in this category.</p>
      )}

      {/* Pagination */}
      {totalPages > 1 && (
        <div className="pagination">
          <button
            className="page-btn"
            disabled={currentPage <= 1}
            onClick={() => handlePageChange(currentPage - 1)}
          >
            ← Prev
          </button>

          {Array.from({ length: totalPages }, (_, i) => i + 1).map((page) => (
            <button
              key={page}
              className={`page-btn ${currentPage === page ? "active" : ""}`}
              onClick={() => handlePageChange(page)}
            >
              {page}
            </button>
          ))}

          <button
            className="page-btn"
            disabled={currentPage >= totalPages}
            onClick={() => handlePageChange(currentPage + 1)}
          >
            Next →
          </button>
        </div>
      )}
    </div>
  );
}

export default BlogList;
