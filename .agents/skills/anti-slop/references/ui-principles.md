# UI Principles

## Timeless Principles

- **Purpose before polish:** The user should understand what they can do next and why it matters.
- **Hierarchy is structural:** Size, weight, spacing, contrast, position, and grouping must reveal importance and relationships.
- **Proximity communicates meaning:** Labels, values, controls, validation, and outcomes should live near the things they explain.
- **Consistency reduces cognitive load:** Similar actions should look and behave similarly. Exceptions need product reasons.
- **Feedback closes loops:** Actions need visible results: loading, saved, failed, selected, disabled, focused, changed, or undone.
- **Constraints prevent mistakes:** Defaults, validation, input limits, confirmations, and recovery paths reduce user error.
- **Recognition beats recall:** Users should not need hidden knowledge, memorized shortcuts, or ambiguous icons to proceed.
- **Scanning beats reading:** Frequent-use UI should make comparison and action possible at a glance.
- **State is design:** Empty, loading, error, partial, stale, offline, permission-limited, selected, focused, and long-content states are part of the product.
- **Accessibility is baseline quality:** Keyboard, focus, labels, semantics, contrast, motion control, and target size improve usability for everyone.
- **Responsive design is content behavior:** The interface must preserve priority and interaction quality, not merely fit on a small screen.
- **Performance affects trust:** Jank, layout shift, slow feedback, and heavy decoration make UI feel unreliable.

## Observable Tests

- **Purpose before polish:** In 5 seconds, can the user identify the current object, the primary action, and the consequence?
- **Hierarchy is structural:** If color is removed, do spacing, grouping, type, and position still reveal priority?
- **Proximity communicates meaning:** Are labels, controls, validation, and outcomes close enough that cause and effect are clear?
- **Consistency reduces cognitive load:** Do repeated actions have the same location, label pattern, state behavior, and keyboard behavior?
- **Feedback closes loops:** After each action, can the user tell whether it is pending, succeeded, failed, or changed data?
- **Constraints prevent mistakes:** Does the UI prevent invalid action or explain how to fix it at the point of action?
- **Recognition beats recall:** Can a first-time user understand icons, filters, statuses, and navigation without remembering hidden rules?
- **Scanning beats reading:** Can repeated items be compared without opening each one?
- **State is design:** Are empty, loading, error, disabled, permission, selected, focused, and long-content states visible in the implementation or spec?
- **Accessibility is baseline quality:** Can the task be completed with keyboard, visible focus, readable contrast, and programmatic labels?
- **Responsive design is content behavior:** At narrow and awkward widths, are priority, grouping, and action paths preserved?
- **Performance affects trust:** Does the UI avoid layout shift, blocked input, heavy decoration, and delayed feedback?

## Defect vs Taste Test

- A choice is a defect if it harms comprehension, task speed, accessibility, trust, recovery, responsiveness, maintainability, or implementation resilience.
- A choice is a style preference if another valid aesthetic could satisfy the same product need.
- Mixed choices such as density, cards, motion, large type, expressive color, or low contrast must be judged by observable harm, not taste language.

## Style Preferences

These can be valid, but none are universal quality rules:

- Minimalism
- Dense dashboards
- Editorial layouts
- Brutalism
- Glassmorphism
- Dark mode
- Playful illustration
- Muted palettes
- Bright palettes
- Large type
- Compact type
- Rounded cards
- Flat surfaces
- Strong motion
- No motion

## Tradeoff Prompts

- Does consistency improve comprehension, or flatten needed emphasis?
- Does whitespace improve grouping, or slow scanning?
- Does novelty improve fit, or force users to relearn common controls?
- Does brand expression build trust, or interfere with task completion?
- Does motion clarify a state change, or delay action?
- Does abstraction reduce duplication, or freeze awkward patterns?
- Does density support expert work, or create fatigue?
