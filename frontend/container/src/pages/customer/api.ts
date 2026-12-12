import type {
  CodingExperience,
  CustomerBackground,
  CustomerIdentity,
  CustomerLocation,
  LeadInfo,
  LeadReason,
  LeadStatus,
} from "./types";

const CUSTOMER_URL = "/api/backend/customer";

// Backend shape (flat snake_case). socialAccounts / relationships have no backend field yet.
export interface CustomerCreatePayload {
  codekids_id: string | null;
  first_name: string | null;
  last_name: string | null;
  nickname: string | null;
  dob: string | null;
  email: string | null;
  phone: string | null;
  district: string | null;
  city: string | null;
  education: string | null;
  workplace: string | null;
  lead_status: LeadStatus;
  experience: CodingExperience | null;
  notes: string | null;
  why_codekids: LeadReason | null;
}

export interface CustomerOut extends CustomerCreatePayload {
  uid: string;
  updated_at: string;
}

export interface CustomerForm {
  identity: CustomerIdentity;
  location: CustomerLocation;
  background: CustomerBackground;
  leadInfo: LeadInfo;
}

// Empty strings become null so Mongo does not store "".
const orNull = (value: string | null): string | null => value?.trim() || null;

export function toCustomerCreatePayload({ identity, location, background, leadInfo }: CustomerForm): CustomerCreatePayload {
  return {
    codekids_id: orNull(identity.codeKidsId),
    first_name: orNull(identity.firstName),
    last_name: orNull(identity.lastName),
    nickname: orNull(identity.nickname),
    dob: identity.dateOfBirth,
    email: orNull(identity.email),
    phone: orNull(identity.phone),
    district: orNull(location.district),
    city: orNull(location.city),
    education: orNull(background.education),
    workplace: orNull(background.workplace),
    lead_status: leadInfo.status,
    experience: background.codingExperience,
    notes: orNull(leadInfo.notes),
    why_codekids: leadInfo.reason,
  };
}

// Reverse of toCustomerCreatePayload, to fill the form when editing. Missing keys come back as undefined.
export function toCustomerForm(customer: CustomerOut): CustomerForm {
  return {
    identity: {
      codeKidsId: customer.codekids_id ?? "",
      nickname: customer.nickname ?? "",
      firstName: customer.first_name ?? "",
      lastName: customer.last_name ?? "",
      email: customer.email ?? "",
      phone: customer.phone ?? "",
      dateOfBirth: customer.dob?.slice(0, 10) ?? null, // backend returns a datetime, the picker wants yyyy-mm-dd
    },
    location: { district: customer.district ?? "", city: customer.city ?? "" },
    background: {
      education: customer.education ?? "",
      workplace: customer.workplace ?? "",
      codingExperience: customer.experience ?? null,
    },
    leadInfo: {
      status: customer.lead_status ?? "NEW_LEAD",
      reason: customer.why_codekids ?? null,
      notes: customer.notes ?? "",
    },
  };
}

async function request(url: string, init: RequestInit = {}): Promise<CustomerOut> {
  const res = await fetch(url, { ...init, headers: { "Content-Type": "application/json" } });
  if (!res.ok) {
    throw new Error(`Request failed (${res.status}): ${await res.text()}`);
  }
  return res.json();
}

export function getCustomer(uid: string): Promise<CustomerOut> {
  return request(`${CUSTOMER_URL}?${new URLSearchParams({ uid })}`);
}

export function createCustomer(payload: CustomerCreatePayload): Promise<CustomerOut> {
  return request(CUSTOMER_URL, { method: "POST", body: JSON.stringify(payload) });
}

export function updateCustomer(uid: string, payload: CustomerCreatePayload): Promise<CustomerOut> {
  return request(`${CUSTOMER_URL}?${new URLSearchParams({ uid })}`, { method: "PUT", body: JSON.stringify(payload) });
}
