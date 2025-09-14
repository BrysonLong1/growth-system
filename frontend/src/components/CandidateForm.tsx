// frontend/src/components/CandidateForm.tsx
import React, { useState } from "react";
import { createCandidate } from "../api/candidateApi";

type Props = {
  businessId: number;
  sourcePageId: number;
  batchId: number;
  onScored: () => void;
};

export default function CandidateForm({ businessId, sourcePageId, batchId, onScored }: Props) {
  const [form, setForm] = useState<any>({
    handle: "",
    is_public: true,
    followers: 0,
    following: 0,
    mutuals: 0,
    ff_ratio: 0,
    bio_tags: "",
    city_campus: "",
    total_posts: 0,
    posts_window: 0,
    er10: 0,
    likes_hidden: false,
    comments_hidden: false,
    days_since_last: 9999,
    posts_30d: 0,
    followed: true
  });

  function setField(k: string, v: any) {
    setForm((s: any) => ({ ...s, [k]: v }));
  }

  async function submit() {
    const payload = { business_id: businessId, source_page_id: sourcePageId, batch_id: batchId, ...form };
    await createCandidate(payload);
    onScored();
  }

  return (
    <div style={{ display: "grid", gap: 8 }}>
      <input placeholder="handle" value={form.handle} onChange={e => setField("handle", e.target.value)} />
      <input placeholder="followers" type="number" onChange={e => setField("followers", Number(e.target.value))} />
      <input placeholder="following" type="number" onChange={e => setField("following", Number(e.target.value))} />
      <input placeholder="mutuals" type="number" onChange={e => setField("mutuals", Number(e.target.value))} />
      <input placeholder="total_posts" type="number" onChange={e => setField("total_posts", Number(e.target.value))} />
      <input placeholder="posts_window (<=20)" type="number" onChange={e => setField("posts_window", Number(e.target.value))} />
      <input placeholder="er10 (0-0.2)" type="number" step="0.001" onChange={e => setField("er10", Number(e.target.value))} />
      <input placeholder="days_since_last" type="number" onChange={e => setField("days_since_last", Number(e.target.value))} />
      <input placeholder="posts_30d" type="number" onChange={e => setField("posts_30d", Number(e.target.value))} />
      <input placeholder="bio_tags" onChange={e => setField("bio_tags", e.target.value)} />
      <label><input type="checkbox" checked={form.is_public} onChange={e => setField("is_public", e.target.checked)} /> public</label>
      <label><input type="checkbox" checked={form.likes_hidden} onChange={e => setField("likes_hidden", e.target.checked)} /> likes hidden</label>
      <label><input type="checkbox" checked={form.comments_hidden} onChange={e => setField("comments_hidden", e.target.checked)} /> comments hidden</label>
      <button onClick={submit}>Score & Follow</button>
    </div>
  );
}
