import type { CustomerListQuery, CustomerListResponse } from "./types";

const CUSTOMER_LIST_URL = "/api/backend/customer/list";

export async function listCustomers({ skip, limit, search }: CustomerListQuery): Promise<CustomerListResponse> {
  const params = new URLSearchParams({ skip: String(skip), limit: String(limit) });
  if (search.trim()) params.set("search", search.trim());

  const res = await fetch(`${CUSTOMER_LIST_URL}?${params}`);
  if (!res.ok) {
    throw new Error(`Could not load customers (${res.status})`);
  }
  return res.json();
}