<template></template>

<script setup lang="ts">

const emit = defineEmits<{
    getClientId: [data: string]
}>()

const resp = await fetch("/api/backend/google_login", {
  method: "GET",
  headers: { "Content-Type": "application/json" },
});
if (!resp.ok) {
  throw new Error(`Save failed (${resp.status}): ${await resp.text()}`);
}

const respJson = await resp.json()

emit("getClientId", respJson['client_id'])

</script>