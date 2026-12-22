# Component Review Checklist

Use this for component-level review and reusable control design. This file owns component contracts, interaction surfaces, data-viz/filter patterns, and mutation/URL ergonomics. Use `anti-slop-checklist.md` for page-level product/slop audits and `accessibility-checklist.md` for WCAG/DOM release gates.

## Universal Component Questions

- What specific user decision or action does this component support?
- Is its role interactive, informational, navigational, structural, or purely decorative?
- Does an existing repo primitive or variant already solve this without creating a fork?
- How does it behave across `SKILL.md`'s canonical interactive state set and adversarial data (`0 / 1 / 500+` items, long unbroken strings, missing optional fields)?
- Are hover, active, `focus-visible`, selected, disabled, pending, and error states visually and programmatically distinct—without relying on hover-only controls that vanish on touch/keyboard?
- Does it preserve geometry (`min-w-0`, stable button width on loading, reserved media ratios) under ugly real-world data?

## Component Contract Template

Use when creating shared primitives or changing their public API/behavior contract (skip for localized bug fixes):

```text
Component & semantic base:
User job:
Props/data contract:
Variants & density modes:
State matrix:
Keyboard & focus rules:
Accessible name/description/ARIA rules:
Overflow, wrap & content fallbacks:
Loading / empty / error behavior:
When NOT to use:
Verification checks:
```

## Buttons And Links

- `<button>` performs state/data actions (set explicit `type="button"` inside `<form>` unless submitting); `<a href="...">` navigates to a real URL. Never attach `onClick` to a bare `<div>`/`<span>` or render `<a href="#">` as a dead button.
- Primary, secondary, subtle/ghost, destructive, and icon variants have distinct visual weight—at most one dominant primary CTA per local action cluster.
- Pending buttons lock against duplicate clicks/`Enter` and preserve width so adjacent controls do not jump.
- Icon-only buttons carry explicit `aria-label`s (and tooltips where helpful); disabled actions explain *why* at the point of need when users could reasonably ask.

## Forms

- Every input has a visible `<label>` (preferred above the field) programmatically bound via `htmlFor`/`id`—never placeholder-only labeling.
- Mobile text inputs maintain `>=16px` effective font size on iOS/mobile web to prevent involuntary viewport auto-zoom on focus.
- Format rules, units, and optional/required status are visible before submission; validation errors bind to fields via `aria-describedby` and do not rely on red borders alone.
- Submission preserves all user-typed values on error, distinguishes clean vs. dirty state, and avoids toast-only error reporting for blocking field issues.

## Cards

- Earn every card boundary: use cards for independent bounded objects, selectable catalog items, previews, or movable widgets—not nested box-in-box wrappers around subsections of a continuous form or table.
- Avoid stacking border + heavy drop shadow + tinted background fill on the same container unless elevation requires it; when nesting rounded elements, keep radii optically concentric (`innerRadius = max(0, outerRadius - padding)`).
- In side-by-side comparison cards (e.g., plans, options), align shared decision anchors (metrics, feature starts, CTAs via `flex-col` + `mt-auto` or CSS `subgrid`) and avoid forced `h-full` empty dead zones on mismatched content.
- Do not slap identical tinted icon bubbles onto every card header when the icons add zero category or status recognition.

## Tables And Lists

- Use semantic `<table>` (`<th>` with `scope`) for multi-attribute comparison; right-align quantitative magnitude columns, apply `font-variant-numeric: tabular-nums` to numbers, currencies, percentages, dates, and numeric IDs, and use `monospace` for aligned alphanumeric hashes/keys.
- On live-updating feeds or tables, pause or buffer incoming row insertions (`"4 new events — Show"`) while a user has row focus or pointer hover so targets never jump under a click.
- Never silently clip the distinguishing suffix of IDs, hashes, API keys, or filenames with end-ellipsis alone—use middle truncation or pair truncation with one-click copy and accessible full-value reveal.
- Keep row actions keyboard-reachable and touch-discoverable (never hover-only with zero keyboard/mobile path); include row context in accessible names (`"Approve invoice 1042"`).
- Restrain colored pills: default categorical metadata to plain text or subtle neutral tags so high-salience `red`/`amber`/`green` status indicators stand out immediately.
- For large datasets (`500+`), specify pagination, infinite load, or virtualization—and on paginated bulk selection, distinguish `"25 selected on this page"` from `"Select all 500 matching items"`.

## Filters, Search And Command Bars

- Keep structured, finite attributes (`Status`, `Owner`, `Date range`, `Severity`) as deterministic 1-click filters/sorts rather than hiding them behind an `AI ✨` prompt box.
- Show active filter count/chips clearly with a 1-click `Clear filters` recovery path, especially in filtered-zero (`No matching items`) states.
- Debounce or cancel in-flight async search queries without stealing input focus or overwriting newer keystrokes with stale responses.
- Never render a global `⌘K` / search input unless backed by a real index and keyboard result navigation.

## KPI Tiles, Charts And Data Visualizations

- Answer *"Compared to what?"*: every KPI delta (`+12.4%`) states its baseline period (`vs. prior 30d`, `vs. target`), metric unit, and domain-accurate polarity (rising error rate/churn/latency = negative outcome, not auto-green for `+`).
- Anchor sparklines and charts with time window and scale cues (min/max or accessible hover/focus readout) so flat noise does not impersonate a spike or crash; test outlier skew (`[0, 2, 3, 4200]`) and `<2`-point zero-history states.
- Expose accessible text summaries or tabular breakdowns for screen-reader users; ensure summary KPI totals mathematically match filtered table/chart counts on the same view.

## Navigation

- Organize destinations around user mental models and jobs, not internal microservice or schema names.
- Indicate active location visually and via `aria-current="page"`.
- Avoid unlabelled icon-only navigation rails unless icons are universally unambiguous for daily users and labels remain keyboard/tooltip/screen-reader accessible.

## Surface Selection: Inline vs Popover vs Drawer vs Modal vs Route

Replace the "modal-for-everything" reflex with the lightest surface that preserves needed decision context:

| Surface | Choose When | Avoid When |
| :--- | :--- | :--- |
| **Inline edit** | 1–2 fields, frequent status/tag/rename tweaks inside lists or tables. | Multi-field cross-validation or high-stakes irreversible change. |
| **Popover / Menu** | Compact picker, filter, or row menu anchored to its trigger. | Scrolling forms, multi-step flows, or critical info needed continuously. |
| **Side Drawer / Sheet** | Inspecting or editing an item *while comparing* against the parent list/table. | Standalone deep creation flows or mobile-first long forms where background peek adds zero value. |
| **Modal Dialog** | Blocking high-stakes confirmations or brief self-contained interrupts (`<5` fields). | Long reading, copying values from obscured background rows, routine edits, or modal-on-modal stacking. |
| **Dedicated Route** | Multi-step flows, deep detail views, long forms, or views users bookmark, share, and refresh. | Trivial toggles where full navigation loses scroll/filter context. |

For overlays (dialogs, drawers, popovers, menus): use tested accessible primitives, trap focus when modal, close on `Escape`, restore focus on close, and **guard dirty forms** so an accidental backdrop click or `Escape` press prompts `"Discard unsaved changes?"` (or saves draft) instead of silently wiping user input.

## Mutations, Recovery And URL State

- **Optimistic vs. pessimistic honesty:** Use optimistic UI only for low-stakes, high-reliability, reversible tweaks (toggle, archive, reorder) *with automatic rollback + clear error retry on failure*. Use explicit pending confirmation (pessimistic) for financial, destructive, permission, external-send, or server-validated mutations.
- **Blast-radius proportionality:**
  - *Reversible / low risk (archive, status change, dismiss):* Execute immediately + accessible `Undo` action (no confirmation modal spam).
  - *Moderate risk (discard dirty draft, bulk edit, remove shared item):* Explicit confirmation naming target, item count, and consequence.
  - *Irreversible / high blast radius (delete workspace, revoke production key):* Blocking modal naming exact impact + proportional friction (e.g., typed resource name).
- **Post-mutation focus continuity:** After deleting or archiving row `i`, move keyboard focus deterministically to sibling `i+1` (or `i-1`, or the empty-state CTA)—never drop focus to `<body>`. Announce async count/status changes via polite `aria-live`.
- **URL & History state sync:** Sync navigable view state (search query, filters, sort, page, active tab, open detail record/drawer) to URL params/routes so **Refresh**, **Copy Link**, and **Browser Back/Forward** preserve the working view instead of resetting to page 1. Keep transient micro-state (open tooltip, unsaved input characters) local.
