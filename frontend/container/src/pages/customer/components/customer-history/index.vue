<template>
  <section class="history">
    <header class="history__header">
      <h2 class="history__title">Contact history ({{ sessions.total }})</h2>
      <RouterLink :to="{ path: '/contact-session', query: { internal_id: uid } }" class="history__link">+ Add contact session</RouterLink>
    </header>
    <p v-if="sessionsError" class="history__error">{{ sessionsError }}</p>
    <p v-else-if="!sessions.items.length" class="history__empty">No contact sessions yet.</p>
    <div v-else class="history__scroll">
      <table class="history__table">
        <thead>
          <tr><th>Contacted</th><th>Type</th><th>Requirement</th><th>Follow-up</th><th>Ads</th><th>Insight</th></tr>
        </thead>
        <tbody>
          <tr v-for="session in newestFirst" :key="session.session_id">
            <td>{{ formatDateTime(session.contacted_at) }}</td>
            <td>{{ session.contact_type || "—" }}</td>
            <td>{{ session.requirement || "—" }}</td>
            <td>{{ session.followup_tag || "—" }}</td>
            <td>{{ session.ads.map((ad) => `${ad.platform} ${ad.ads_id}`).join(", ") || "—" }}</td>
            <td>{{ session.insight || "—" }}</td>
          </tr>
        </tbody>
      </table>
    </div>
  </section>

  <section v-if="studentId" class="history">
    <header class="history__header">
      <h2 class="history__title">Class forms ({{ classForms.total }})</h2>
    </header>
    <p v-if="classFormsError" class="history__error">{{ classFormsError }}</p>
    <p v-else-if="!classForms.items.length" class="history__empty">No class forms for {{ studentId }} yet.</p>
    <div v-else class="history__scroll">
      <table class="history__table">
        <thead>
          <tr><th>Payment date</th><th>Course</th><th>Class</th><th>Session</th><th>Teacher</th><th>Engagement</th><th>Learnings</th></tr>
        </thead>
        <tbody>
          <tr v-for="form in classForms.items" :key="form.class_form_id">
            <td>{{ formatDateTime(form.payment_date) }}</td>
            <td>{{ form.course }}</td>
            <td>{{ form.class_id }}</td>
            <td>{{ form.session_number }}</td>
            <td>{{ form.teacher_name }}</td>
            <td>{{ form.student_engagement_score }}/10</td>
            <td>{{ form.learnings }}</td>
          </tr>
        </tbody>
      </table>
    </div>
  </section>
</template>

<script setup lang="ts">
import { computed, ref, watch } from "vue";
import { RouterLink } from "vue-router";
import { formatDateTime, listClassForms, listContactSessions } from "../../api";
import type { ClassFormItem, ContactSessionItem, ListResponse } from "../../api";

const props = defineProps<{
  uid: string;
  studentId: string;
}>();

const sessions = ref<ListResponse<ContactSessionItem>>({ total: 0, items: [] });
const sessionsError = ref<string | null>(null);
const classForms = ref<ListResponse<ClassFormItem>>({ total: 0, items: [] });
const classFormsError = ref<string | null>(null);

// Backend sorts oldest first; show the latest contact on top.
const newestFirst = computed(() => [...sessions.value.items].reverse());

const message = (error: unknown) => (error instanceof Error ? error.message : String(error));

watch(
  () => props.uid,
  async (uid) => {
    sessionsError.value = null;
    try {
      sessions.value = await listContactSessions(uid);
    } catch (error) {
      sessionsError.value = message(error);
    }
  },
  { immediate: true },
);

watch(
  () => props.studentId,
  async (studentId) => {
    classFormsError.value = null;
    classForms.value = { total: 0, items: [] };
    if (!studentId) return;
    try {
      classForms.value = await listClassForms(studentId);
    } catch (error) {
      classFormsError.value = message(error);
    }
  },
  { immediate: true },
);
</script>

<style scoped>
.history {
  border: 1px solid #d1d5db;
  border-radius: 0.75rem;
  padding: 1.5rem;
  margin-top: 1.5rem;
}

.history__header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 1rem;
}

.history__title {
  margin: 0;
  font-size: 0.9rem;
  font-weight: 600;
}

.history__link {
  font-size: 0.8rem;
  color: #2563eb;
}

.history__empty,
.history__error {
  margin: 0;
  font-size: 0.8rem;
  color: #6b7280;
}

.history__error {
  color: #b91c1c;
}

.history__scroll {
  overflow-x: auto;
}

.history__table {
  width: 100%;
  border-collapse: collapse;
  font-size: 0.8rem;
}

.history__table th {
  text-align: left;
  color: #6b7280;
  font-weight: 500;
  padding: 0.5rem;
  border-bottom: 1px solid #e5e7eb;
  white-space: nowrap;
}

.history__table td {
  padding: 0.5rem;
  border-bottom: 1px solid #f3f4f6;
  color: #111827;
  vertical-align: top;
}
</style>