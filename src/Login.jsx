import { useState } from "react";
import { useNavigate } from "react-router-dom";
import { useAuth } from "./auth";

export default function Login() {
  const { login } = useAuth();
  const navigate = useNavigate();
  const [email, setEmail] = useState("admin@demo.com");
  const [password, setPassword] = useState("password123");
  const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError("");
    setBusy(true);
    try {
      await login(email, password);
      navigate("/dashboard", { replace: true });
    } catch (err) {
      setError(err.message);
    } finally {
      setBusy(false);
    }
  };

  return (
    <div className="page">
      <form className="card" onSubmit={handleSubmit}>
        <div className="logo">🔐</div>
        <h1>Sign In</h1>
        <p className="subtitle">JWT Authentication Demo</p>
        {error && <div className="error">{error}</div>}
        <label>
          Email
          <input id="email" type="email" value={email} onChange={(e) => setEmail(e.target.value)} required />
        </label>
        <label>
          Password
          <input id="password" type="password" value={password} onChange={(e) => setPassword(e.target.value)} required />
        </label>
        <button id="login-btn" type="submit" disabled={busy}>
          {busy ? "Signing in…" : "Sign In"}
        </button>
        <p className="hint">Use <strong>admin@demo.com</strong> / <strong>password123</strong></p>
      </form>
    </div>
  );
}
