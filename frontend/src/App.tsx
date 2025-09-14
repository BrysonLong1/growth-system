// frontend/src/App.tsx
// frontend/src/App.tsx
import React, { useEffect, useState } from "react";
import LoginPage from "./pages/LoginPage";
import Dashboard from "./pages/Dashboard";

export default function App() {
  const [token, setToken] = useState<string | null>(null);

  useEffect(() => {
    const t = localStorage.getItem("auth_token"); // note: localStorage (lowercase)
    if (t) setToken(t);
  }, []);

  function handleLogin(tok: string) {
    localStorage.setItem("auth_token", tok);
    setToken(tok);
  }

  function handleLogout() {
    localStorage.removeItem("auth_token");
    setToken(null);
  }

  if (!token) return <LoginPage onLogin={handleLogin} />;

  return (
    <div>
      <div
        style={{
          display: "flex",
          justifyContent: "space-between",
          padding: 12,
          borderBottom: "1px solid #eee",
        }}
      >
        <strong>Growth System</strong>
        <button onClick={handleLogout}>Logout</button>
      </div>
      <Dashboard />
    </div>
  );
}

