import { Outlet } from "react-router-dom";
import "./BlogLayout.css";

// This is the parent route component for nested blog routes.
// It renders the Outlet component which displays the matched child route.
function BlogLayout() {
  return (
    <div className="blog-layout">
      <Outlet />
    </div>
  );
}

export default BlogLayout;
