// frontend/src/api/analyticsApi.ts
import api from "./axios";

export async function updatePageYield(page_id: number, successes: number, trials: number) {
  const res = await api.post("/analytics/update_page_yield", { page_id, successes, trials });
  return res.data;
}

export async function getAllocation(business_id: number, total: number) {
  const res = await api.get("/analytics/allocation", { params: { business_id, total } });
  return res.data as Record<string, number>;
}
