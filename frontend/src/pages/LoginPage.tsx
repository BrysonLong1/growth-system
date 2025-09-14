// frontend/src/pages/LoginPage.tsx
import React, { useState } from "react";

export default function LoginPage({ onLogin }: { onLogin: (t: string) => void }) {
  const [email, setEmail] = useState("");
  async function submit() {
    onLogin("dev-token");
  }
  return (
    <div style={{ padding: 24 }}>
      <h2>Login</h2>
      <input placeholder="email" value={email} onChange={e => setEmail(e.target.value)} />
      <button onClick={submit}>Login</button>
    </div>
  );
}
