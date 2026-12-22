# Implementation Workflow

Use this reference when building, refactoring, or auditing frontend code. This file owns pre-coding setup, DOM/CSS/framework engineering, rendered verification, and the source-only audit fallback. Pair with `accessibility-checklist.md` for interactive UI.

## Before Coding (Creation & Refactor Pre-Flight)

Establish `SKILL.md`'s `Context Snapshot` (or single assumption for small fixes), then lock in `SKILL.md`'s **6-point Pre-Flight**:

1. **Primary object & first screen:** Open directly on the user's task—no unrequested marketing hero, greeting banner, or 4-KPI strip.
2. **Reuse & stack honesty:** Inspect routes, tokens, primitives, `package.json`, and CSS/Tailwind version (Tailwind v3 `tailwind.config.*` vs. v4 `@import "tailwindcss"` / `@theme` / `@custom-variant dark`) before importing packages or utilities.
3. **Subtraction list:** Omit unbacked Potemkin chrome (inert search, fake notification bells, stubbed `...` menus, fake live dots, unearned `AI ✨` chat boxes).
4. **Surface & spatial rhythm:** Pick the lightest editing surface (inline/popover/drawer/modal/route); keep `intra-group < inter-group` spacing and ≤2 default nested enclosures.
5. **States & adversarial data:** Cover `SKILL.md`'s canonical state set and seed realistic 7-class fixture data (`anti-slop-checklist.md`) instead of 3 uniform mock items.
6. **Earned visual direction:** Set palette/surface tokens, 3–4 per-component type roles, and a cohesive domain-grounded signature direction (skip aesthetic risk on high-stakes or expert operational tools).

## During Coding (Resilient DOM, CSS & Optics)

- **Native semantics first:** Use `<button>`, `<a href>`, `<form>`, `<label>`, `<input>`, `<select>`, `<table>`, `<dialog>`, `<main>`, `<nav>`, `<header>`. Set explicit `type="button"` on every non-submit `<button>` inside a `<form>`.
- **Flex & Grid overflow guards:**
  - Add `min-w-0` to shrinking flex/grid children so `truncate` and long unbroken strings (emails, UUIDs, URLs) shrink or wrap (`overflow-wrap: anywhere`) instead of blowing out horizontal layout.
  - Add `shrink-0` to icons, avatars, and status dots inside flex rows so long sibling text never squishes them into ovals.
  - Prefer CSS Grid (`grid-template-columns` + `gap`) over brittle `calc(33.33% - ...)` flex math; collapse negative-margin overlaps and rotations cleanly on narrow viewports (`<768px`).
- **Viewport, sticky & fixed-layer safety:**
  - Use `min-h-dvh` (`min-height: 100dvh`) rather than fixed `h-screen`/`100vh` (prevents mobile browser-bar clipping) and `w-full` (`100%`) rather than `100vw` (prevents desktop scrollbar-width horizontal overflow).
  - Do **not** slap `overflow-x: hidden` or `overflow: hidden` onto `<main>`/page wrappers to hide overflow—it creates a scroll container that silently breaks `position: sticky` headers/rails and clips focus rings. Fix the overflowing child first, or use `overflow-x: clip` when axis clipping is genuinely required.
  - Render modals, drawers, popovers, and tooltips through portals (`document.body` / top layer); placing `position: fixed` inside an ancestor with `transform`, `filter`, or `backdrop-filter` traps it inside that ancestor instead of the viewport.
- **Typography, numeric & geometric craft:**
  - Apply `font-variant-numeric: tabular-nums` to table numbers, KPIs, prices, timestamps, and live counters (leave running body prose proportional).
  - Constrain continuous reading prose to `45–75ch` (`~65ch` target, e.g., `max-w-[65ch]`) while letting tables, code, and dense grids use full container width; apply `text-wrap: balance` to multi-line headings and `text-wrap: pretty` to short descriptions where helpful.
  - Keep mobile form input text `>=16px` to prevent iOS Safari focus zoom; avoid fixed `height` on text containers so localized copy and `200%` zoom never clip.
  - Keep nested rounded containers optically concentric (`innerRadius = max(0, outerRadius - padding)`).
- **Theme & native-control hygiene:**
  - Never mix hardcoded light-only utilities (`bg-white`, `text-slate-900`, `border-gray-200`) with semantic theme tokens (`bg-background`, `text-foreground`) inside multi-theme components.
  - Declare `color-scheme` (`light`, `dark`, or `light dark`) on themed roots so native `<select>`, date inputs, checkboxes, and scrollbars match dark surfaces.
- **Compositor-friendly motion & media stability:**
  - Transition explicit properties (`transition-colors`, `transition-transform`, `transition-opacity`)—never `transition-all` or animated `filter: blur()` across lists/cards. Scope `backdrop-filter: blur()` to compact sticky/overlay chrome, never large scrolling containers.
  - Respect `prefers-reduced-motion`; never drive scroll/pointer frame loops through React `useState`; always clean up observers, listeners, and timers on unmount.
  - Dimension images/embeds (`width`/`height` or `aspect-ratio`) and match loading skeleton heights to final content to prevent CLS jumps.

## Framework Notes

- **React / Next.js:** Keep prop contracts explicit; use stable entity IDs (never `key={index}` on filterable/reorderable lists); avoid `useState` + `useEffect` prop-mirroring flashes; isolate `'use client'` to interactive leaf components in RSC apps; prevent SSR hydration mismatches by avoiding unguarded `Date.now()`, `Math.random()`, locale-dependent formatting, `localStorage` branching, or invalid HTML nesting (`<button>` inside `<button>`/`<a>`, `<div>` inside `<p>`) during initial render.
- **Tailwind CSS:** Never construct dynamic class names via string interpolation (`` `bg-${color}-500` `` or `` `col-span-${n}` ``)—Tailwind's static scanner strips them in production; use complete static lookup maps (`cva`, `Record<Variant, string>`) or CSS variables. Avoid repetitive unreadable utility blobs by extracting shared tokens/primitives.
- **shadcn/ui & Radix:** Reuse accessible Radix-backed primitives for dialogs, menus, popovers, selects, tabs, and comboboxes. Calibrate starter tokens (radius, spacing rhythm, surface ramp, typography roles) to the product rather than shipping unconfigured defaults—or arbitrarily forking accessible behavior away.
- **React Native / Mobile:** Replace web DOM assumptions (`<table>`, hover, browser `200%` zoom) with `Pressable`, `Text`, `TextInput`, `accessibilityRole`/`accessibilityLabel`, hit slop (`>=44×44pt` / `48×48dp`), `SafeAreaView`, Dynamic Type scaling, `KeyboardAvoidingView`, reduced-motion hooks, and native navigation patterns.

## Verification

### 1. Rendered Verification (Preferred Whenever Runnable)
Start or open the rendered UI and inspect:
- **Viewports & fold:** `375px` (mobile), `768px` (tablet), `1280×720` (laptop above-the-fold workflow check), `1440px+` (wide prose `ch` measure check), plus awkward intermediate widths (`~520px`, `~900px`).
- **Interaction & accessibility:** Full keyboard-only traversal, visible focus rings on every background, `Escape`/focus-return on overlays, `200%` browser zoom, `prefers-reduced-motion`, and dark/light theme parity (when themed).
- **States & adversarial data:** `SKILL.md`'s canonical state set (`loading`, `empty`, `filtered-zero`, `error`, `partial/stale`, `disabled`, `permission-limited`, `pending/submitting`), slow/failed mutation rollback + double-click submit guard, URL refresh/Back persistence, long unbroken strings, and missing optional fields.
- **Runtime health:** Browser console errors/warnings, hydration warnings, broken network/asset loads, and available automated checks (tests, lint, axe, Lighthouse).

### 2. Source-Only Audit Fallback (When `Review access: source/repo-only`)
When no browser or dev server can be run, explicitly audit the code for:
- No-op or stubbed handlers (`onClick={() => {}}`, `href="#"`, `console.log` actions, hardcoded unread counts/metrics).
- Non-semantic interactive tags (`<div onClick>`), missing `type="button"` inside `<form>`, missing `<label>`/`htmlFor` or icon `aria-label`, and `outline-none` without `focus-visible` indicator.
- Missing `min-w-0` on flex/grid text wrappers, missing `shrink-0` on icons/avatars, fixed `h-*` on dynamic text, `100vw`, `h-screen`, `overflow-x-hidden` above `sticky` elements, or `position: fixed` overlays trapped inside `transform` / `backdrop-filter` ancestors.
- Mixed hardcoded colors (`bg-white`, `text-gray-900`) alongside theme tokens, missing `color-scheme`, dynamic Tailwind string interpolation, missing `tabular-nums` on aligned/live figures, or `transition-all` / unguarded motion ignoring `prefers-reduced-motion`.
- Missing `loading` / `empty` / `error` render branches and uniform 3-item happy-path mock arrays.

Report verification honestly:

```text
Verification performed: [rendered widths, keyboard path, states, automated/static checks]
Not verified: [any unrun viewports, screen-reader audio, live API/network states, etc.]
```

## Implementation Red Flags

- Hardcoded repeated JSX blocks instead of structured data mapping—or 3-item `Acme Corp` mock arrays hiding overflow and zero/many states.
- Potemkin controls that do nothing, or KPI totals contradicting adjacent table counts.
- Matryoshka nested `border + shadow + bg` wrappers and uniform `p-6 gap-6` spacing across all hierarchy levels.
- Missing `min-w-0` on flex/grid children (breaking `truncate`/wrapping) or missing `shrink-0` on flex icons/avatars.
- `100vw` horizontal scrollbars, fixed `100vh`/`h-screen` mobile clipping, or root `overflow-x: hidden` breaking `position: sticky` and clipping focus rings.
- `position: fixed` modals/popovers trapped inside transformed or `backdrop-blur` parents instead of portaled.
- Mixed `bg-white`/`text-slate-*` utilities breaking dark mode, missing `color-scheme`, or glaring `#FFF`-on-`#000` uncalibrated dark surfaces.
- Dynamic Tailwind interpolation (`` `bg-${color}-500` ``), `!important` wars, magic pixel offsets (`top: -17px; left: 243px`), or arbitrary `z-[9999]` stacking sprawl.
- `transition-all` layout thrashing, animated `filter: blur()`, perpetual card animation loops, or `useState`-driven scroll/pointer handlers.
- Missing `tabular-nums` on numeric tables/counters, `<16px` mobile inputs triggering iOS zoom, or fixed heights clipping wrapped/zoomed text.
- `<button>` without `type="button"` inside `<form>`, nested interactive elements (`<button>` inside `<a>`), clickable `<div>`s, or custom selects/dialogs built without WAI-ARIA keyboard contracts.
- SSR hydration hazards (`Date.now()`, `Math.random()`, `window`/`localStorage` render branches, invalid HTML nesting) or loading skeletons that jump height on data arrival.
