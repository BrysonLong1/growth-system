// frontend/src/pages/Candidates.tsx
import React, { useEffect, useState } from "react";
import { listCandidates } from "../api/candidateApi";

export default function Candidates({ batchId }: { batchId: number }) {
  const [rows, setRows] = useState<any[]>([]);
  useEffect(() => { if (batchId) listCandidates(batchId).then(setRows); }, [batchId]);
  return (
    <div style={{ padding: 16 }}>
      <h2>Candidates for batch #{batchId}</h2>
      <table>
        <thead><tr><th>Handle</th><th>Prob</th><th>CI</th><th>Conf</th></tr></thead>
        <tbody>
          {rows.map(r => (
            <tr key={r.id}>
              <td>@{r.handle}</td>
              <td>{(r.prob * 100).toFixed(1)}%</td>
              <td>[{(r.ci[0]*100).toFixed(1)}%, {(r.ci[1]*100).toFixed(1)}%]</td>
              <td>{r.confidence}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
