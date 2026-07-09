# Implementation Workflow

Use this when implementing or refactoring frontend UI. This file owns coding sequence and rendered verification. Use `anti-slop-checklist.md` for product/UI audit criteria, `component-review-checklist.md` for reusable control contracts, and `accessibility-checklist.md` for full accessibility gates.

## Before Coding

1. Create a context snapshot: user, task, stakes, frequency, domain constraints, device context, data reality, existing personality, success criteria, and assumptions.
2. Inspect existing routes, components, tokens, styles, and accessibility patterns.
3. Decide which existing primitives to reuse.
4. Define required states: loading, empty, error, success, disabled, selected, focused, long-content, missing-content, and permission-limited.
5. Choose a visual direction that fits the product instead of copying a generic aesthetic.
6. For substantial UI work, do separate product UX, visual design, accessibility, design-system, implementation, and skeptical anti-slop critique passes before editing.

## During Coding

- Use semantic HTML first: `button`, `a`, `form`, `label`, `input`, `select`, `table`, `main`, `nav`, `header`, `aside`.
- Avoid clickable `div`s unless native elements cannot work and keyboard behavior is restored.
- Render repeated content from structured data unless truly static.
- Keep component contracts explicit: variants, size, tone, disabled, loading, selected, error, accessible name.
- Use layout primitives with constraints: wrapping, min/max widths, stable aspect ratios, content-aware breakpoints.
- Avoid using absolute positioning as the primary page or component layout mechanism; reserve it for overlays, adornments, and controlled local positioning.
- Avoid fixed heights that clip dynamic text.
- Preserve layout during loading.
- Add reduced-motion handling for nontrivial motion.
- Keep assets relevant, responsive, dimensioned, and correctly described or hidden from assistive tech.

## Framework Notes

- **React:** Keep prop contracts explicit, distinguish controlled from uncontrolled state, render lists with stable keys, preserve server/client boundaries, and memoize only when rendering cost is real.
- **Tailwind:** Avoid repeated arbitrary values and unreadable class blobs. Use existing tokens, `cn()` helpers, and variant utilities for repeated primitives. Treat responsive, dark, hover, focus, disabled, and data-state classes as part of the component contract.
- **shadcn/ui:** Prefer existing Radix-backed primitives for dialogs, menus, popovers, tabs, selects, and tooltips. Preserve accessibility behavior when restyling. Extend variants before forking, and do not treat default shadcn styling as mandatory or inherently generic.
- **React Native:** Do not apply web-only assumptions such as hover, semantic HTML, or browser zoom. Use `Pressable`, `Text`, `TextInput`, accessibility labels/roles, hit slop, safe areas, dynamic type, keyboard avoidance, reduced motion, and platform navigation conventions.

## Verification

Verify rendered UI, not just code:

- Start the app or open the built artifact when possible.
- Capture or inspect at 375px, 768px, 1280px, plus one awkward intermediate width.
- Desktop, tablet, mobile, and awkward intermediate widths.
- Keyboard-only navigation.
- Visible focus on all interactive controls.
- 200% zoom.
- Reduced motion.
- Empty, loading, error, disabled, permission, and long-content states.
- Console errors.
- Slow network or delayed async states where relevant.
- Realistic content lengths and missing optional fields.
- Available automated checks, such as project tests, lint rules, axe, Lighthouse, or framework accessibility tooling.

For each implementation recommendation, include:

```text
Verify by:
- Viewport/content/state to test:
- Expected behavior:
- Failure signal:
```

Final verification evidence should report:

```text
Rendered widths checked:
Keyboard path checked:
States checked:
Accessibility checks:
Console errors:
Screenshots or tool output:
Not verified:
```

## Implementation Red Flags

- Hardcoded repeated cards with divergent classes.
- Components that only work for demo data.
- `100vw` causing horizontal scroll.
- Magic positioning such as `top: -17px; left: 243px`.
- `!important` escalation.
- One-off button, input, badge, or card styles for routine UI.
- Heavy animation or blur with no product reason.
- Fake controls that do nothing.
- Missing accessible names.
- Nested interactive elements such as a button inside a link.
- Anchors used as disabled buttons.
- ARIA roles added to non-semantic elements without matching keyboard behavior.
- Custom select, menu, dialog, tabs, or combobox built without a tested accessibility pattern.
- `overflow: hidden` masking clipped text or focus rings.
- Sticky headers or overlays covering focused content.
- Loading skeletons that change final layout dimensions.
- Client-only layout assumptions that cause hydration mismatch.
- Portal, stacking, or z-index conflicts that hide overlays or focus.
