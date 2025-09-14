// frontend/src/api/candidateApi.ts
import api from "./axios";

export async function createCandidate(payload: any) {
  const res = await api.post("/candidates", payload);
  return res.data;
}

export async function listCandidates(batch_id?: number) {
  const res = await api.get("/candidates", { params: { batch_id } });
  return res.data as any[];
}
