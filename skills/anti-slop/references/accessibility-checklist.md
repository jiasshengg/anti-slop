# Accessibility Checklist

Accessibility is a non-negotiable release gate for interactive UI. Default checks target **web HTML/CSS/ARIA**; for React Native or native mobile apps, map these gates to platform accessibility roles/labels/states, focus order, Dynamic Type scaling, `44×44pt` / `48×48dp` hit targets, and OS reduced-motion settings.

## Release Gates

1. **Semantics & Landmarks**
   - Prefer native interactive elements (`<button>`, `<a href>`, `<input>`, `<select>`, `<textarea>`, `<dialog>`, `<details>`) over custom ARIA widgets.
   - Expose clear page structure via landmarks (`<main>`, `<nav>`, `<header>`, `<aside>`) and a logical, non-skipped heading outline (`<h1>`–`<h6>`).
   - Provide a skip link when repeated navigation precedes the main content.
   - Use `<table>` (`<th>` with `scope="col"` / `scope="row"`) for tabular data and semantic lists (`<ul>`/`<ol>`) where item count and list grouping matter.
   - Custom dialogs, menus, tabs, comboboxes, accordions, and popovers must implement full WAI-ARIA Authoring Practices keyboard + state contracts (or use a battle-tested accessible primitive).

2. **Keyboard, Focus & Pointer Independence**
   - Every interactive control is reachable via `Tab` / arrow keys in logical visual order (never use `tabIndex > 0`) and operable with standard keys (`Enter`/`Space` for buttons, arrow keys for menus/tabs/radios, `Escape` for dismissible overlays).
   - Focus indicators (`:focus-visible`) are unmistakable against every surface and state with **at least 3:1 contrast** against adjacent colors—never stripped without an accessible replacement or clipped by `overflow: hidden` / sticky headers.
   - Modal overlays trap focus while open, dismiss on `Escape` (respecting dirty-form guards), and restore focus to the trigger on close; deleting an item moves focus deterministically to a neighbor or fallback CTA rather than dropping to `<body>`.
   - Zero hover-only, drag-only, or multipoint-gesture-only actions without an accessible keyboard and single-pointer alternative.
   - Pointer/touch targets meet **24×24 CSS px minimum** (WCAG 2.5.8, which exempts sufficiently spaced, inline, equivalent, browser-default, and essential targets), preferring **44×44 CSS px** for primary and mobile controls.

3. **Names, Labels & Announcements**
   - Every form control has a persistent visible `<label>` bound via `htmlFor`/`id` (or explicit programmatic label when space is genuinely constrained—never placeholder-only).
   - Icon-only buttons and controls carry descriptive accessible names (`aria-label`); decorative SVGs/icons set `aria-hidden="true"`.
   - Repeated row/card actions include target context (`"Edit invoice 1042"`, not twenty identical `"Edit"` or `"More"` buttons).
   - Informative images have alt text that conveys their purpose; decorative images use `alt=""`. Prerecorded video with speech has captions.
   - Dynamic async feedback (filter result counts, background save failure, deleted row confirmation) announces concisely via `aria-live="polite"` / `role="status"` or `role="alert"`.

4. **Contrast, Color & Dark-Mode Optics**
   - Meet **WCAG 2.2 AA minimum luminance contrast**: **4.5:1** for normal text (including muted metadata, placeholders if carrying unique hints, badges, and text over gradients/images) and **3:1** for large text (`>=18pt` / `24px`, or `>=14pt` / `18.66px` bold) and meaningful UI boundaries/icons/chart series.
   - Never rely on color alone to convey required fields, errors, selection, status severity, or chart series (pair with text, icon, pattern, or shape).
   - Do not accept low-contrast gray-on-cream, gray-on-slate, grain/noise overlays, or unverified background imagery as a "minimal/premium" shortcut.
   - **Dark-mode optical comfort (beyond raw WCAG math):** WCAG 2 treats polarity symmetrically and does not catch light-on-dark glare. Avoid sustained `#FFFFFF`-on-`#000000` halation (except OLED media canvases or explicit high-contrast/forced-colors modes), thin `<400` font strokes that break up on dark fields, and hyper-saturated neon reds/blues/violets on near-black that appear to vibrate.

5. **Forms, Validation & Error Recovery**
   - State required fields, units, and input constraints upfront before the user submits.
   - Bind field errors programmatically (`aria-invalid="true"` + `aria-describedby` pointing to inline error text), preserve all user input on failure, and move focus to the first invalid field (or top error summary on long forms).
   - Set `autocomplete` on fields about the user, and let password managers and paste work in login and code fields (WCAG 1.3.5, 3.3.8).
   - Never report blocking validation or mutation errors exclusively via auto-dismissing toasts.

6. **Motion, Reflow & Zoom**
   - Honor `prefers-reduced-motion: reduce` by disabling or replacing nonessential movement, parallax, scroll-scrubbing, and auto-looping animations; satisfy WCAG 2.2.2 (Pause, Stop, Hide) for motion that starts automatically, lasts more than 5 seconds, and appears alongside other content.
   - Motion must never be the sole carrier of state change.
   - Text resizes to **200%** without loss (WCAG 1.4.4), and content reflows at **320 CSS px** width, equivalent to 400% zoom at 1280px (WCAG 1.4.10). All content and sticky chrome/modals remain readable and operable without clipping, overlap, or two-dimensional scrolling (except intrinsically 2D surfaces like data tables, maps, or canvases).

## Fast Code-Smell Triggers (Source Review)

Scan JSX/HTML/CSS directly for these high-frequency AI accessibility defects:

- `<div onClick>` / `<span onClick>` without native `<button>`/`<a>`, `role`, `tabIndex={0}`, and `onKeyDown` (`Enter` + `Space`).
- `outline: none` / `outline-none` with no replacement, or replaced only by a box-shadow ring (`ring-*`), which disappears in forced-colors mode. Use a real `focus-visible` outline, or keep a transparent one alongside the ring (`outline-hidden` in Tailwind v4).
- Hover-only controls (`opacity-0 group-hover:opacity-100` or `hidden group-hover:flex`) without `focus-within:` visibility and a touch-accessible action path.
- Icon `<button>` containing only `<SvgIcon />` with no `aria-label` or visually hidden text.
- `<input placeholder="...">` with no `<label htmlFor="...">` or `aria-label`.
- `<button>` inside `<form>` missing `type="button"` (causes accidental submit).
- Positive `tabIndex` (`tabIndex={1}`), nested interactive tags (`<button>` inside `<a>`), or `aria-hidden="true"` on a focusable element.
- Fixed heights (`h-10`, `max-h-24 overflow-hidden`) on containers holding multi-line text, error messages, or zoomed labels.
- Hand-rolled modal/dropdown `<div>` missing focus trap, `Escape` handler, outside-portal layering, and trigger focus restoration.
