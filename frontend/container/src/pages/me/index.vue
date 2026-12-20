<template>
<pre>
    {{ user }}
</pre>
</template>

<script setup lang="ts">
import { ref } from 'vue';
import { callAPI } from '../../pkg/apiHelper';
const user = ref({})

callAPI("/api/backend/who_am_i", "GET", null, (jsonData)=>{
    user.value = jsonData
})

</script>