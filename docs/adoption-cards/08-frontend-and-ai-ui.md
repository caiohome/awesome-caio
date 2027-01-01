# Adoption card 08: Frontend stack, headless UI & AI-native streaming UI

List section: [§26 Frontend Engineering, UI Primitives & Design Taste](../../README.md#26--frontend-engineering-ui-primitives--design-taste)

## Decision record · 决策记录

- **Status:** Baseline for AI-facing and internal-data web applications (Vue and React tracks)
- **Accountable owner (role):** Web/Frontend platform lead + business product DRI + AppSec owner
- **Last review:** 2027-01-01

## Baseline pinned · 版本基线

- **React / AI streaming track:** [Next.js](https://github.com/vercel/next.js) App Router (pin a patched stable `16.x` release; standalone Docker deploy to internal K8s) + TypeScript + [Tailwind CSS](https://github.com/tailwindlabs/tailwindcss) (MIT core) + [shadcn/ui](https://github.com/shadcn-ui/ui) (copied source into repo; note new projects default to **Base UI** primitives since 2026-07-02 while Radix stays supported — standardize on one primitive family per app) + [TanStack Query](https://github.com/TanStack/query) for server-state + [Vercel AI SDK](https://github.com/vercel/ai) (Apache-2.0) for model streaming behind our §06 gateway.
- **Vue / back-office track:** [Nuxt](https://github.com/nuxt/nuxt) (`4.x`, routeRules hybrid rendering) or [Vite](https://github.com/vitejs/vite) (`8.x` Rolldown unified bundler) + [Element Plus](https://github.com/element-plus/element-plus) or [Ant Design](https://github.com/ant-design/ant-design) (for React CRUD pages) on complex form/table screens, optionally mixing headless `shadcn` screens for custom AI workflows via shared design tokens.
- **Heavy grids:** evaluate `@mui/x-data-grid` (MIT) vs **paid** `-pro` / `-premium` features first; for zero commercial grid fees use headless [TanStack Table](https://github.com/TanStack/table) + internal engineering capacity for custom cell UX.
- **Design & verification layer:** company tokens via [Style Dictionary](https://github.com/style-dictionary/style-dictionary) + `DESIGN.md` + vendored design skill (`taste-skill` / `impeccable` / Anthropic `frontend-design` pinned SHA) + [Storybook](https://github.com/storybookjs/storybook) + [Playwright](https://github.com/microsoft/playwright) screenshots + [axe-core](https://github.com/dequelabs/axe-core) WCAG CI checks.

## Data & license boundary · 数据与许可边界

- **Secrets & data residency:** browser code never holds LLM API keys. Streaming calls hit internal gateway/backend route handlers only; internal npm packages come from [Verdaccio](https://github.com/verdaccio/verdaccio) (or approved internal mirror) with lockfile integrity hashes.
- **Untrusted model output:** HTML/SVG/rich-text rendered from model responses passes through [DOMPurify](https://github.com/cure53/DOMPurify) or a strict no-raw-HTML Markdown renderer; tool-call approvals and external side effects require explicit user confirmation and server-side authorization.
- **License watch-outs on UI packages:**
  - [MUI X](https://github.com/mui/mui-x): `-data-grid` MIT, `-data-grid-pro` / `-premium` commercial EULA (inventory features before committing).
  - [Bun](https://github.com/oven-sh/bun): Bun MIT but statically links LGPL-2 JavaScriptCore — legal review before redistributing Bun binaries into proprietary appliances.
  - [PrimeVue / PrimeReact](https://github.com/primefaces/primevue): old repos are security-fix-only MIT lines migrating to PrimeUI unified/PRO licensing — not on new-build default track.
  - [Next.js](https://github.com/vercel/next.js) / React RSC: MIT open source, but self-hosting the server brings the runtime CVE patching burden (see exit triggers).
  - Skill packs: `vercel-labs/agent-skills` declares MIT in README (no root LICENSE file — attach MIT text when vendoring); bundled font/photo assets in taste skills keep their own licenses.

## Exit triggers · 退出触发条件

- **Security trigger (hour/day level, not quarterly):** a new critical advisory for React RSC / Next.js (React2Shell `CVE-2025-55182` pattern) affecting our version — patch or temporarily route SSR surfaces behind WAF mitigations while upgrading, never pin to a known-vulnerable RSC release for stability.
- Copied `shadcn/ui` files diverge so far from upstream registry that security/a11y fixes cannot be diffed cleanly — freeze fork API, document local diffs, or re-baseline a dedicated component package in the monorepo.
- Headless or component library maintenance stalls (e.g. >6 months without main commits with no security backport channel) — trigger migration evaluation like our Headless UI downgrade (`👀`) rule.
- Micro-frontend runtime adoption fails its exit condition: teams no longer need independent deployments or singleton/shared-dependency breakages exceed monthly tolerance — re-consolidate into monorepo workspace packages.

## Warm fallback & rollback · 热备与回退方案

- **Deployment rollback:** Next.js/Nuxt/Vite builds are immutable Docker artifacts pinned by image digest; rollback re-points internal K8s deployment to the previous verified image and restores previous serverless/static asset bundle from internal registry.
- **Streaming fallback:** if Vercel AI SDK / AG-UI streaming adapter fails or upstream gateway rejects streaming, frontend falls back to buffered JSON response mode with loading state (degraded UX, zero data corruption).
- **Rollback drill cadence:** test image rollback and offline npm package rebuild quarterly; keep a clean SBOM + lockfile snapshot per production release for reproducible internal rebuilds.
