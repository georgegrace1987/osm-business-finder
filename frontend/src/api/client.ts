import type { PaginatedResponse, SearchHistoryItem, SearchResponse, Business } from "../types";

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL ?? "http://localhost:8000/api";

async function request<T>(path: string, init?: RequestInit): Promise<T> {
  const response = await fetch(`${API_BASE_URL}${path}`, {
    headers: {
      "Content-Type": "application/json"
    },
    ...init
  });

  if (!response.ok) {
    const message = await response.text();
    throw new Error(message || `Request failed with status ${response.status}`);
  }

  return response.json() as Promise<T>;
}

export function searchBusinesses(payload: {
  city: string;
  locality: string;
  radius_meters: number;
}) {
  return request<SearchResponse>("/search", {
    method: "POST",
    body: JSON.stringify(payload)
  });
}

export function fetchHistory(page = 1, pageSize = 10) {
  return request<PaginatedResponse<SearchHistoryItem>>(`/history?page=${page}&page_size=${pageSize}`);
}

export function fetchResults(searchId: string, classification?: string) {
  const params = new URLSearchParams({
    page: "1",
    page_size: "500"
  });

  if (classification) {
    params.set("classification", classification);
  }

  return request<PaginatedResponse<Business>>(`/results/${searchId}?${params.toString()}`);
}

export function buildResultsExportUrl(searchId: string, classification?: string) {
  const params = new URLSearchParams();

  if (classification) {
    params.set("classification", classification);
  }

  const query = params.toString();
  return `${API_BASE_URL}/export/results/${searchId}${query ? `?${query}` : ""}`;
}

export function buildHistoryExportUrl(searchId: string) {
  return `${API_BASE_URL}/export/history/${searchId}`;
}
