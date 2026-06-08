import { createContext, useContext, useState, useCallback, useEffect, useRef } from "react";

const AuthContext = createContext(null);

// --- Mock API (replace with real endpoints) ---
const MOCK_USER = { email: "admin@demo.com", password: "password123" };

function fakeJwt(type, expiresIn) {
  return btoa(JSON.stringify({ type, exp: Date.now() + expiresIn, user: MOCK_USER.email }));
}

async function mockLogin(email, password) {
  await new Promise((r) => setTimeout(r, 500));
  if (email === MOCK_USER.email && password === MOCK_USER.password)
    return { accessToken: fakeJwt("access", 15 * 60 * 1000), refreshToken: fakeJwt("refresh", 7 * 24 * 60 * 60 * 1000) };
  throw new Error("Invalid credentials");
}

async function mockRefresh(refreshToken) {
  await new Promise((r) => setTimeout(r, 300));
  try {
    const payload = JSON.parse(atob(refreshToken));
    if (payload.type === "refresh" && payload.exp > Date.now())
      return { accessToken: fakeJwt("access", 15 * 60 * 1000), refreshToken: fakeJwt("refresh", 7 * 24 * 60 * 60 * 1000) };
  } catch {}
  throw new Error("Refresh failed");
}

// --- Token helpers (httpOnly cookies are ideal; localStorage used here for demo) ---
const getStored = (k) => { try { return localStorage.getItem(k); } catch { return null; } };
const setStored = (k, v) => localStorage.setItem(k, v);
const removeStored = (k) => localStorage.removeItem(k);

export function AuthProvider({ children }) {
  const [user, setUser] = useState(null);
  const [loading, setLoading] = useState(true);
  const timerRef = useRef(null);

  const scheduleRefresh = useCallback((accessToken) => {
    clearTimeout(timerRef.current);
    try {
      const { exp } = JSON.parse(atob(accessToken));
      const ms = exp - Date.now() - 60_000; // refresh 1 min before expiry
      if (ms > 0) timerRef.current = setTimeout(() => refresh(), ms);
    } catch {}
  }, []);

  const login = async (email, password) => {
    const { accessToken, refreshToken } = await mockLogin(email, password);
    setStored("access_token", accessToken);
    setStored("refresh_token", refreshToken);
    setUser(email);
    scheduleRefresh(accessToken);
  };

  const logout = useCallback(() => {
    clearTimeout(timerRef.current);
    removeStored("access_token");
    removeStored("refresh_token");
    setUser(null);
  }, []);

  const refresh = useCallback(async () => {
    const rt = getStored("refresh_token");
    if (!rt) { logout(); return; }
    try {
      const { accessToken, refreshToken } = await mockRefresh(rt);
      setStored("access_token", accessToken);
      setStored("refresh_token", refreshToken);
      const { user: email } = JSON.parse(atob(accessToken));
      setUser(email);
      scheduleRefresh(accessToken);
    } catch { logout(); }
  }, [logout, scheduleRefresh]);

  // Restore session on mount
  useEffect(() => {
    const at = getStored("access_token");
    if (at) {
      try {
        const { exp, user: email } = JSON.parse(atob(at));
        if (exp > Date.now()) { setUser(email); scheduleRefresh(at); }
        else refresh();
      } catch { logout(); }
    }
    setLoading(false);
    return () => clearTimeout(timerRef.current);
  }, []);

  return (
    <AuthContext.Provider value={{ user, loading, login, logout, refresh, token: getStored("access_token") }}>
      {children}
    </AuthContext.Provider>
  );
}

export const useAuth = () => useContext(AuthContext);
