// frontend/src/api/axios.ts
import axios from "axios";

function computeBaseUrl(): string {
  if (typeof window === "undefined") return "/api";
  const proto = window.location.protocol;
  const host = window.location.hostname;
  const apiPort = "8080"; // backend port in docker-compose / local
  return `${proto}//${host}:${apiPort}/api`;
}

const api = axios.create({
  baseURL: computeBaseUrl(),
  headers: { "Content-Type": "application/json" }
});

api.interceptors.request.use((config) => {
  const tok = localStorage.getItem("auth_token");
  if (tok) config.headers = { ...(config.headers || {}), Authorization: `Bearer ${tok}` };
  return config;
});

export default api;

