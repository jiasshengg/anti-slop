# Component Review Checklist

Use this for component-level review. This file owns component contracts, variants, primitives, and per-component state behavior. Use `anti-slop-checklist.md` for page-level product review and `accessibility-checklist.md` for full accessibility release gates.

## Universal Component Questions

- What user job does this component support?
- Is it interactive, informational, navigational, structural, or decorative?
- What data does it accept?
- What happens with missing, long, zero, many, loading, failed, disabled, and permission-limited data?
- Does it reuse an existing primitive or require a new one?
- Are variants explicit and meaningful?
- Are hover, active, focus-visible, selected, disabled, loading, error, and success states distinct?
- Does it work with keyboard, screen reader names, and visible focus?
- Does it preserve layout under real content?

## Component Contract Template

Use this template when creating or changing reusable controls:

```text
Component:
Purpose:
Native element or primitive:
Props/data accepted:
Variants:
Sizes/density:
States:
Keyboard behavior:
Accessible name/description rules:
ARIA rules, if any:
Layout constraints:
Content limits and fallbacks:
Loading/error/empty behavior:
When not to use:
Required tests/verification:
```

## Buttons And Links

- Buttons perform actions; links navigate.
- Primary, secondary, ghost, danger, and icon variants have distinct intent.
- Loading buttons prevent duplicate submission and preserve width where needed.
- Icon-only buttons have accessible names and tooltips where helpful.
- Disabled buttons explain why when users can reasonably ask.

## Forms

- Inputs have visible or programmatically associated labels.
- Placeholder text is not the only label.
- Required fields, constraints, validation, and errors are clear.
- Errors are associated with fields and do not rely on color alone.
- Form submission has pending, success, failure, retry, and dirty states where relevant.
- User input survives failure.

## Cards

- Use cards for discrete objects, repeated items, previews, modals, and surfaced tools.
- Avoid cards for every section of a continuous workflow.
- Card header, body, metadata, actions, and status have predictable placement.
- Cards handle long titles, missing media, variable metadata, and different action counts.

## Tables And Lists

- Use tables for tabular comparison.
- Columns have clear labels, units, sorting, filtering, and empty states where relevant.
- Long lists use pagination, virtualization, or progressive loading when needed.
- Row actions are discoverable and keyboard reachable.
- Status, severity, ownership, recency, and next action are visible when they affect decisions.

## Navigation

- Navigation follows the user's mental model, not internal feature categories.
- Current location is visible.
- Similar destinations are grouped.
- Icon-only nav is avoided unless the audience already recognizes the icons and labels remain accessible.
- Mobile navigation preserves context and important actions.

## Dialogs, Menus, Tabs, Popovers

- Prefer proven accessible primitives.
- Focus moves into dialogs and returns after close.
- Escape closes dismissible overlays.
- Menus and tabs support expected keyboard behavior.
- Popovers do not contain critical information unavailable elsewhere.
