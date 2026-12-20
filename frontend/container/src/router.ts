import { createRouter, createWebHistory } from "vue-router";
import ClassForm from "./pages/class-form/index.vue";
import { meRoutes } from "./pages/me/meRouter.ts";
const routes = [
  { path: '/', component: ()=>import('./pages/Home.vue') },
  { path: '/about', component: ()=>import('./pages/about.vue') },
  { path: '/login', component: ()=>import('./pages/login/index.vue')},
  { path: "/contact-session", component: ()=>import('./pages/contact-session/index.vue') },
  { path: "/customer", component: ()=>import("./pages/customer/index.vue")},
  { path: "/customers", component: ()=>import("./pages/customers/index.vue")},
  { path: "/class-form", name: "class-form", component: ClassForm },
  ...meRoutes
]

export const router = createRouter({
  history: createWebHistory(),
  routes: routes,
});