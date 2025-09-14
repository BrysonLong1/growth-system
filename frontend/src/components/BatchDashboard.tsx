// frontend/src/components/BatchDashboard.tsx
import React, { useEffect, useState } from "react";
import { listPages } from "../api/pageApi";
import { createBatch, closeBatch } from "../api/batchApi";
import { getAllocation, updatePageYield } from "../api/analyticsApi";
import PageSelector from "./PageSelector";
import CandidateForm from "./CandidateForm";
import CandidateList from "./CandidateList";

type Props = { businessId: number };

export default function BatchDashboard({ businessId }: Props) {
  const [pages, setPages] = useState<any[]>([]);
  const [selectedPage, setSelectedPage] = useState<number>(0);
  const [batchId, setBatchId] = useState<number>(0);
  const [alloc, setAlloc] = useState<Record<string, number>>({});
  const [statusMsg, setStatusMsg] = useState<string>("");

  async function loadPages() {
    const data = await listPages(businessId);
    setPages(data);
    if (data.length && !selectedPage) setSelectedPage(data[0].id);
  }

  async function refreshAllocation(total = 150) {
    const plan = await getAllocation(businessId, total);
    setAlloc(plan);
  }

  async function newBatch() {
    const dateStr = new Date().toISOString().slice(0, 10);
    const res = await createBatch({ business_id: businessId, date_str: dateStr, total_target: 150 });
    setBatchId(res.id);
    setStatusMsg(`Created batch #${res.id}`);
    await refreshAllocation(150);
  }

  async function endBatch() {
    if (!batchId) return;
    await closeBatch(batchId);
    setStatusMsg(`Closed batch #${batchId}`);
    setBatchId(0);
  }

  useEffect(() => {
    setBatchId(0);
    setAlloc({});
    setSelectedPage(0);
    loadPages();
  }, [businessId]);

  return (
    <div style={{ display: "grid", gap: 16, padding: 16 }}>
      <h2>Daily Portfolio for Business #{businessId}</h2>

      <div style={{ display: "flex", gap: 12, alignItems: "center" }}>
        <button onClick={newBatch}>New Batch</button>
        <button onClick={endBatch} disabled={!batchId}>Close Batch</button>
        {batchId ? <span>Active Batch: #{batchId}</span> : <span>No active batch</span>}
        <span style={{ marginLeft: "auto", color: "#666" }}>{statusMsg}</span>
      </div>

      <div style={{ display: "grid", gap: 16, gridTemplateColumns: "1fr 1fr" }}>
        <div>
          <h3>Source Page</h3>
          <PageSelector pages={pages} selectedId={selectedPage} onSelect={setSelectedPage} />

          <h4 style={{ marginTop: 16 }}>Allocation (Thompson sampled)</h4>
          <pre style={{ background: "#f8f8f8", padding: 12, borderRadius: 8 }}>
{JSON.stringify(alloc, null, 2)}
          </pre>

          {selectedPage ? (
            <>
              <h4>Quick Update Page Yield</h4>
              <YieldQuickUpdate pageId={selectedPage} onDone={loadPages} />
            </>
          ) : null}
        </div>

        <div>
          <h3>Add Candidate</h3>
          {batchId && selectedPage ? (
            <CandidateForm
              businessId={businessId}
              sourcePageId={selectedPage}
              batchId={batchId}
              onScored={() => setStatusMsg("Candidate scored and saved")}
            />
          ) : (
            <p>Create a batch and select a page to start adding candidates.</p>
          )}
        </div>
      </div>

      {batchId ? <CandidateList batchId={batchId} /> : null}
    </div>
  );
}

function YieldQuickUpdate({ pageId, onDone }: { pageId: number; onDone: () => void }) {
  const [s, setS] = useState<number>(0);
  const [n, setN] = useState<number>(0);
  const [busy, setBusy] = useState(false);
  const [err, setErr] = useState<string>("");

  async function submit() {
    if (n < s) {
      setErr("Trials must be >= successes");
      return;
    }
    setErr("");
    setBusy(true);
    try {
      await updatePageYield(pageId, s, n);
      setS(0);
      setN(0);
      onDone();
    } finally {
      setBusy(false);
    }
  }

  return (
    <div style={{ display: "grid", gap: 6, maxWidth: 260 }}>
      <input
        type="number"
        placeholder="successes"
        value={s}
        onChange={(e) => setS(Number(e.target.value))}
      />
      <input
        type="number"
        placeholder="trials"
        value={n}
        onChange={(e) => setN(Number(e.target.value))}
      />
      <button onClick={submit} disabled={busy}>
        {busy ? "Updating..." : "Apply Decayed Update"}
      </button>
      {err ? <small style={{ color: "crimson" }}>{err}</small> : null}
    </div>
  );
}
