// frontend/src/api/batchApi.ts
import api from "./axios";

export async function createBatch(payload: any) {
  const res = await api.post("/batches", payload);
  return res.data;
}

export async function closeBatch(batch_id: number) {
  const res = await api.post(`/batches/close/${batch_id}`);
  return res.data;
}
