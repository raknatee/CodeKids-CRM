<template>
  <div style="max-width: 48rem; margin: 0 auto; padding: 2rem 1rem">
    <h1 style="font-size: 1rem; font-weight: 500; color: #6b7280; margin-bottom: 1.5rem">
      ContactSession<span v-if="internalId"> · customer {{ internalId }}</span>
    </h1>

    <!-- key remounts the sections: each keeps a local copy of its modelValue, so this is how the form resets -->
    <div :key="formKey">
      <Details v-model="details" />
      <FollowUp v-model="followUp" />
      <AdsInteractions v-model="adsInteractions" />
    </div>

    <div style="display: flex; align-items: center; justify-content: flex-end; gap: 1rem; margin-top: 1.5rem">
      <span v-if="savedSessionId" style="font-size: 0.875rem; color: #15803d">Saved session {{ savedSessionId }}</span>
      <span v-if="errorMessage" style="font-size: 0.875rem; color: #b91c1c">{{ errorMessage }}</span>
      <button
        type="button"
        :disabled="saving"
        :style="{
          borderRadius: '0.5rem',
          border: 'none',
          backgroundColor: saving ? '#9ca3af' : isSaveHover ? '#1d4ed8' : '#2563eb',
          color: '#ffffff',
          padding: '0.625rem 1.5rem',
          fontSize: '0.875rem',
          fontWeight: 600,
          cursor: saving ? 'not-allowed' : 'pointer',
          transition: 'background-color 0.15s ease',
        }"
        @click="save"
        @mouseenter="isSaveHover = true"
        @mouseleave="isSaveHover = false"
      >
        {{ saving ? "Saving..." : "Save" }}
      </button>
    </div>
  </div>
</template>

<script setup lang="ts">
import { computed, ref } from "vue";
import { useRoute } from "vue-router";
import Details from "./components/details/index.vue";
import FollowUp from "./components/follow-up/index.vue";
import AdsInteractions from "./components/ads-interactions/index.vue";
import { createContactSession, toContactSessionCreatePayload } from "./api";
import type { ContactSessionDetails, FollowUp as FollowUpType, AdsInteraction } from "./types";

const emptyDetails = (): ContactSessionDetails => ({
  platform: null,
  contactType: null,
  contactedAt: null,
  adminRespondedAt: null,
  requirement: null,
  insight: "",
});
const emptyFollowUp = (): FollowUpType => ({ tag: "" });
const emptyAdsInteractions = (): AdsInteraction[] => [{ id: crypto.randomUUID(), platform: null, value: "" }];

const route = useRoute();
// The customer this session belongs to: /contact-session?internal_id=<customer uid>
const internalId = computed(() => (typeof route.query.internal_id === "string" ? route.query.internal_id : ""));

const details = ref(emptyDetails());
const followUp = ref(emptyFollowUp());
const adsInteractions = ref(emptyAdsInteractions());

const formKey = ref(0);
const saving = ref(false);
const isSaveHover = ref(false);
const savedSessionId = ref<string | null>(null);
const errorMessage = ref<string | null>(null);

function resetForm() {
  details.value = emptyDetails();
  followUp.value = emptyFollowUp();
  adsInteractions.value = emptyAdsInteractions();
  formKey.value++;
}

async function save() {
  saving.value = true;
  savedSessionId.value = null;
  errorMessage.value = null;
  try {
    const session = await createContactSession(
      toContactSessionCreatePayload({
        internalId: internalId.value,
        details: details.value,
        followUp: followUp.value,
        adsInteractions: adsInteractions.value,
      }),
    );
    savedSessionId.value = session.session_id;
    resetForm();
  } catch (error) {
    errorMessage.value = error instanceof Error ? error.message : String(error);
  } finally {
    saving.value = false;
  }
}
</script>