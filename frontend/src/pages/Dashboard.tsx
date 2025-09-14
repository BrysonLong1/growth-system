// frontend/src/pages/Dashboard.tsx
import React, { useState } from "react";
import BatchDashboard from "../components/BatchDashboard";
import Pages from "./Pages";
import Analytics from "./Analytics";

export default function Dashboard() {
  const [businessId, setBusinessId] = useState<number>(1);
  const [tab, setTab] = useState<"portfolio"|"pages"|"analytics">("portfolio");
  return (
    <div>
      <div style={{ display: "flex", gap: 12, padding: 12 }}>
        <label>Business ID:</label>
        <input type="number" value={businessId} onChange={e => setBusinessId(Number(e.target.value))}/>
        <button onClick={() => setTab("portfolio")}>Portfolio</button>
        <button onClick={() => setTab("pages")}>Pages</button>
        <button onClick={() => setTab("analytics")}>Analytics</button>
      </div>
      {tab === "portfolio" && <BatchDashboard />}
      {tab === "pages" && <Pages businessId={businessId} />}
      {tab === "analytics" && <Analytics businessId={businessId} />}
    </div>
  );
}
