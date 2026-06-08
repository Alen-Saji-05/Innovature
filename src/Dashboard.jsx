import { useAuth } from "./auth";
import { useNavigate } from "react-router-dom";

export default function Dashboard() {
  const { user, logout, token } = useAuth();
  const navigate = useNavigate();

  const handleLogout = () => {
    logout();
    navigate("/login", { replace: true });
  };

  // Decode token for display
  let tokenInfo = null;
  try {
    const payload = JSON.parse(atob(token));
    tokenInfo = {
      type: payload.type,
      expires: new Date(payload.exp).toLocaleTimeString(),
      user: payload.user,
    };
  } catch {}

  return (
    <div className="page">
      <div className="card dashboard">
        <div className="dash-header">
          <div>
            <h1>Dashboard</h1>
            <p className="subtitle">Welcome back, <strong>{user}</strong></p>
          </div>
          <button id="logout-btn" className="outline" onClick={handleLogout}>Logout</button>
        </div>

        <div className="info-grid">
          <div className="info-box">
            <span className="info-label">Status</span>
            <span className="info-value ok">● Authenticated</span>
          </div>
          <div className="info-box">
            <span className="info-label">Token Type</span>
            <span className="info-value">{tokenInfo?.type ?? "—"}</span>
          </div>
          <div className="info-box">
            <span className="info-label">Expires At</span>
            <span className="info-value">{tokenInfo?.expires ?? "—"}</span>
          </div>
          <div className="info-box">
            <span className="info-label">Auto Refresh</span>
            <span className="info-value ok">● Active</span>
          </div>
        </div>

        <details className="token-preview">
          <summary>View Raw Token</summary>
          <code>{token}</code>
        </details>
      </div>
    </div>
  );
}
