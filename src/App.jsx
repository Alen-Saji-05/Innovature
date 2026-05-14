import { Routes, Route } from "react-router-dom";
import Navbar from "./components/Navbar";
import Home from "./pages/Home";
import BlogLayout from "./pages/BlogLayout";
import BlogList from "./pages/BlogList";
import BlogPost from "./pages/BlogPost";

function App() {
  return (
    <div className="app">
      <Navbar />
      <Routes>
        <Route path="/" element={<Home />} />

        {/* Nested Routes: BlogLayout wraps child routes using <Outlet /> */}
        <Route path="/blog" element={<BlogLayout />}>
          {/* Index route: shows the blog list at /blog */}
          <Route index element={<BlogList />} />
          {/* Dynamic route parameter :id for single post view */}
          <Route path=":id" element={<BlogPost />} />
        </Route>
      </Routes>
    </div>
  );
}

export default App;
