# Accessibility Checklist

Accessibility is a release gate for interactive UI.

## Minimum Gates

- Text contrast meets WCAG 2.2 AA: 4.5:1 for normal text, 3:1 for large text and meaningful UI graphics.
- Focus indicators are visible, not removed, and have at least 3:1 contrast against adjacent colors.
- Touch targets are at least 24 by 24 CSS pixels minimum; prefer 44 by 44 where layout allows.
- At 200% zoom, content remains usable without two-dimensional scrolling except for data tables, maps, canvas tools, and other intrinsically two-dimensional surfaces.
- Custom dialogs, menus, tabs, comboboxes, and popovers follow WAI-ARIA Authoring Practices keyboard behavior or use a proven accessible primitive.
- Reduced-motion preferences are respected for nonessential animation.

## Semantics

- Use native controls before custom ones.
- Headings form a logical document outline.
- Landmarks identify main regions.
- Tables are used for tabular data.
- Lists are real lists when list semantics matter.
- Dialogs, menus, tabs, comboboxes, and popovers follow established patterns.

## Keyboard And Focus

- Every interactive element is reachable by keyboard.
- Controls are usable with expected keys.
- Focus indicators are visible against every background and state.
- Dialog focus is trapped when modal and restored on close.
- Escape closes dismissible overlays.
- No interaction requires hover, drag, or pointer precision only.

## Names And Labels

- Inputs have associated labels.
- Icon buttons have accessible names.
- Repeated actions include context, such as "Edit invoice 1042".
- Ambiguous labels like "More", "Submit", and "Click here" are avoided or contextualized.
- Placeholder text is not the only label.

## Contrast And Color

- Body text, muted text, links, icons, focus rings, errors, badges, chart labels, selected states, and text over images are readable.
- Color is not the only channel for required, selected, status, error, or chart information.
- Low contrast is not accepted as a premium styling shortcut.

## Motion

- Nonessential motion respects `prefers-reduced-motion`.
- Motion is not required to understand state.
- Avoid mandatory parallax, scroll-jacking, looping backgrounds, and animated counters that impair orientation.

## Forms And Errors

- Required fields and constraints are clear.
- Errors are associated with fields.
- Complex forms provide an error summary when useful.
- User input is preserved after failure.
- Toasts are not the only place where blocking errors appear.
- Focus moves intentionally after blocking validation errors.

## Responsive And Zoom

- Test narrow mobile widths.
- Test 200% browser zoom.
- Text does not clip or overlap.
- Touch targets are large and spaced enough.
- Sticky headers, toolbars, filters, modals, and nav remain usable.
