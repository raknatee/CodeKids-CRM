import type { AdsInteraction, ContactSessionDetails, ContactType, FollowUp, Platform, Requirement } from "./types";

const CONTACT_SESSION_URL = "/api/backend/contact-session";

export interface ContactSessionCreatePayload {
    internal_id: string;
    contacted_at: string;
    admin_responded_at: string | null;
    followup_tag: string | null;
    requirement: Requirement | null;
    contact_type: ContactType | null;
    insight: string | null;
    ads: { ads_id: string; platform: Platform }[];
}

export interface ContactSessionOut extends ContactSessionCreatePayload {
    session_id: string;
    updated_at: string;
}

export interface ContactSessionForm {
    internalId: string;
    details: ContactSessionDetails;
    followUp: FollowUp;
    adsInteractions: AdsInteraction[];
}

const orNull = (value: string | null): string | null => value?.trim() || null;

export function toContactSessionCreatePayload({ internalId, details, followUp, adsInteractions }: ContactSessionForm): ContactSessionCreatePayload {
    if (!internalId) throw new Error("No customer: open this page as /contact-session?internal_id=<customer uid>");
    if (!details.contactedAt) throw new Error("Contacted at is required");

    const ads = adsInteractions.flatMap(({ platform, value }) => {
        const adsId = value.trim();
        if (!platform && !adsId) return [];
        if (!platform || !adsId) throw new Error("Each ads interaction needs both a platform and an ads ID");
        return [{ ads_id: adsId, platform }];
    });

    return {
        internal_id: internalId,
        contacted_at: details.contactedAt,
        admin_responded_at: details.adminRespondedAt,
        followup_tag: orNull(followUp.tag),
        requirement: details.requirement,
        contact_type: details.contactType,
        insight: orNull(details.insight),
        ads,
    };
}

export async function createContactSession(payload: ContactSessionCreatePayload): Promise<ContactSessionOut> {
    const res = await fetch(CONTACT_SESSION_URL, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload),
    });
    if (!res.ok) {
        throw new Error(`Save failed (${res.status}): ${await res.text()}`);
    }
    return res.json();
}