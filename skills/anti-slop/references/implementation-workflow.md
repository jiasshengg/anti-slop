# Implementation Workflow

Use this reference when building, refactoring, or auditing frontend code. This file owns pre-coding setup, DOM/CSS/framework engineering, rendered verification, and the source-only audit fallback. Pair with `accessibility-checklist.md` for interactive UI.

## Before Coding (Creation & Refactor Pre-Flight)

Establish `SKILL.md`'s `Context Snapshot` (or a single assumption for small fixes) and its **6-point Pre-Flight**. When reusing the stack, check whether Tailwind is v3 (`tailwind.config.*`) or v4 (`@import "tailwindcss"`, `@theme`, `@custom-variant dark`) before writing utilities.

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
  - Apply `font-variant-numeric: tabular-nums` to numeric table columns and live counters, not to whole tables or pages. Some fonts also widen periods, commas, and spaces in tabular mode, so check decimals in the render.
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
- **Viewports & fold:** `320px` (reflow), `375px` (mobile), `768px` (tablet), `1280×720` (laptop above-the-fold workflow check), `1440px+` (wide prose `ch` measure check), plus awkward intermediate widths (`~520px`, `~900px`).
- **Interaction & accessibility:** Full keyboard-only traversal, visible focus rings on every background, `Escape`/focus-return on overlays, `200%` browser zoom, `prefers-reduced-motion`, and dark/light theme parity (when themed).
- **States & adversarial data:** `SKILL.md`'s canonical state set (`loading`, `empty`, `filtered-zero`, `error`, `partial/stale`, `disabled`, `permission-limited`, `pending/submitting`), slow/failed mutation rollback + double-click submit guard, URL refresh/Back persistence, long unbroken strings, and missing optional fields.
- **Runtime health:** Browser console errors/warnings, hydration warnings, broken network/asset loads, and available automated checks (tests, lint, axe, Lighthouse).

### 2. Source-Only Audit Fallback (When `Review access: source/repo-only`)
When no browser or dev server can be run, explicitly audit the code for:
- No-op or stubbed handlers (`onClick={() => {}}`, `href="#"`, `console.log` actions, hardcoded unread counts/metrics).
- Non-semantic interactive tags (`<div onClick>`), missing `type="button"` inside `<form>`, missing `<label>`/`htmlFor` or icon `aria-label`, and removed outlines without a real `focus-visible` outline.
- Missing `min-w-0` on flex/grid text wrappers, missing `shrink-0` on icons/avatars, fixed `h-*` on dynamic text, magic pixel offsets, arbitrary `z-[9999]`, `key={index}` on reorderable lists, `100vw`, `h-screen`, `overflow-x-hidden` above `sticky` elements, or `position: fixed` overlays trapped inside `transform` / `backdrop-filter` ancestors.
- Mixed hardcoded colors (`bg-white`, `text-gray-900`) alongside theme tokens, missing `color-scheme`, dynamic Tailwind string interpolation, missing `tabular-nums` on aligned/live figures, or `transition-all` / unguarded motion ignoring `prefers-reduced-motion`.
- Missing `loading` / `empty` / `error` render branches and uniform 3-item happy-path mock arrays.

Report verification honestly:

```text
Verification performed: [rendered widths, keyboard path, states, automated/static checks]
Not verified: [any unrun viewports, screen-reader audio, live API/network states, etc.]
```
