import type { RouteRecordRaw } from 'vue-router';

const meRoutes: RouteRecordRaw[] = [
  { path: '/me', component: ()=>import('./index.vue') },
]

export {meRoutes}