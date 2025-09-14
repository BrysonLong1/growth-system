// frontend/src/pages/Pages.tsx
import React, { useEffect, useState } from "react";
import { listPages, createPage } from "../api/pageApi";

export default function Pages({ businessId }: { businessId: number }) {
  const [pages, setPages] = useState<any[]>([]);
  const [handle, setHandle] = useState("");
  const [fit, setFit] = useState(0.7);
  async function load() { setPages(await listPages(businessId)); }
  useEffect(() => { load(); }, [businessId]);

  async function add() {
    if (!handle) return;
    await createPage({ business_id: businessId, handle, audience_fit: fit });
    setHandle(""); load();
  }

  return (
    <div style={{ padding: 16 }}>
      <h2>Source Pages</h2>
      <div>
        <input placeholder="@handle" value={handle} onChange={e => setHandle(e.target.value)} />
        <input type="number" step="0.01" value={fit} onChange={e => setFit(Number(e.target.value))} />
        <button onClick={add}>Add Page</button>
      </div>
      <ul>
        {pages.map(p => (
          <li key={p.id}>#{p.id} {p.handle} fit={p.audience_fit?.toFixed(2)} mean={(p.a/(p.a+p.b)).toFixed(3)}</li>
        ))}
      </ul>
    </div>
  );
}
