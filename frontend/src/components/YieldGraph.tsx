// frontend/src/components/YieldGraph.tsx
import React from "react";

type Row = { id: number; handle: string; mean: number; lower: number; upper: number; };

export default function YieldGraph({ rows }: { rows: Row[] }) {
  return (
    <div>
      <h3>Page Yield (mean and CI)</h3>
      <table>
        <thead><tr><th>Page</th><th>Mean</th><th>CI</th></tr></thead>
        <tbody>
          {rows.map(r => (
            <tr key={r.id}>
              <td>{r.handle}</td>
              <td>{(r.mean*100).toFixed(1)}%</td>
              <td>[{(r.lower*100).toFixed(1)}%, {(r.upper*100).toFixed(1)}%]</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
