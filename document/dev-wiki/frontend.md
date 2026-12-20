# Frontend

Vue 3 + TypeScript + Vite. Source is in `frontend/container/src/`.

## Layout

```
src/
├── router.ts        All routes
├── pkg/
│   └── apiHelper.ts callAPI(): use for every backend call
└── pages/
    ├── login/       Google Sign-In page (/login)
    ├── me/          Shows the logged-in user (/me)
    ├── customer/, customers/, class-form/, contact-session/
    ├── Home.vue
    └── about.vue
```

## Calling the backend

Always go through `callAPI` (see [Shared helpers](shared-helpers.md#callapipath-method-payload-onsuccess-onfail)). Use relative paths starting with `/api/backend/`; Traefik routes them to the backend on the same origin, so the session cookie is sent automatically.

## Adding a page

Give each page folder its own route file and spread it into `router.ts`:

```ts
// pages/me/meRouter.ts
import type { RouteRecordRaw } from 'vue-router';

const meRoutes: RouteRecordRaw[] = [
  { path: '/me', component: () => import('./index.vue') },
]
export { meRoutes }
```

```ts
// router.ts
import { meRoutes } from "./pages/me/meRouter.ts";
const routes = [
  // ...
  ...meRoutes,
]
```

Lazy-load page components with `() => import(...)`.

## Google login

The login page uses `vue3-google-login`. It asks the backend for the Google client ID (`GET /api/backend/google_login`), opens Google One Tap, and posts the returned credential to `POST /api/backend/google_login`. See [Authentication](authentication.md).
