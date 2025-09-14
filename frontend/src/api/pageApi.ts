// frontend/src/api/pageApi.ts
import api from "./axios";

export async function listPages(business_id?: number) {
  const res = await api.get("/pages", { params: { business_id } });
  return res.data as any[];
}

export async function createPage(payload: any) {
  const res = await api.post("/pages", payload);
  return res.data;
}
