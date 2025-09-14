// frontend/src/components/CandidateList.tsx
import React, { useEffect, useState } from "react";
import { listCandidates } from "../api/candidateApi";

export default function CandidateList({ batchId }: { batchId: number }) {
  const [rows, setRows] = useState<any[]>([]);
  async function load() {
    const data = await listCandidates(batchId);
    setRows(data);
  }
  useEffect(() => { if (batchId) load(); }, [batchId]);
  return (
    <div>
      <h3>Candidates</h3>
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
