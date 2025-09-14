// frontend/src/pages/Analytics.tsx
import React, { useEffect, useState } from "react";
import { listPages } from "../api/pageApi";
import YieldGraph from "../components/YieldGraph";

function ci(a: number, b: number) {
  const mean = a/(a+b);
  const varr = (a*b)/(((a+b)**2)*(a+b+1));
  const sd = Math.sqrt(Math.max(varr, 1e-9));
  const z = 1.96;
  return { mean, lower: Math.max(0, mean - z*sd), upper: Math.min(1, mean + z*sd) };
}

export default function Analytics({ businessId }: { businessId: number }) {
  const [rows, setRows] = useState<any[]>([]);
  useEffect(() => { listPages(businessId).then(setRows); }, [businessId]);
  const graphRows = rows.map(p => {
    const { mean, lower, upper } = ci(p.a||1, p.b||1);
    return { id: p.id, handle: p.handle, mean, lower, upper };
  });
  return (
    <div style={{ padding: 16 }}>
      <h2>Analytics</h2>
      <YieldGraph rows={graphRows} />
    </div>
  );
}
