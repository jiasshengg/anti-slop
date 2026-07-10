# Anti-Slop Checklist

Use this when reviewing AI-generated UI or vague UI advice. This file owns product truth, information architecture, content UX, and generic-fix rejection. Use `component-review-checklist.md` for individual component contracts, `accessibility-checklist.md` for detailed accessibility gates, and `implementation-workflow.md` for coding steps.

## Product Truth

- The screen opens on the user's real workflow, not a generic hero unless the task is a landing page.
- Labels use domain nouns and real actions, not vague phrases like "unlock insights" or "streamline workflows".
- Charts, metrics, feeds, badges, avatars, and maps answer a user question.
- Controls have consequences; tabs, filters, menus, toggles, and CTAs are not fake decoration.
- Empty, loading, error, disabled, permission, and long-content states are designed.

## Product Context Gate

Capture or state assumptions for:

- Primary user and expertise level
- Primary job-to-be-done
- Task frequency
- Stakes of failure
- Entry point and next step
- Device and context constraints
- Data reality: volume, freshness, permissions, missing data, errors
- Success measure
- Existing product personality

Ask for missing context only when it would materially change the UI.

## Information Architecture Review

Map:

- Core objects and their relationships
- Primary actions per object
- User entry points
- Happy path, recovery path, and escape path
- What must be visible for decisions
- What can move into progressive disclosure
- Whether navigation reflects user goals or internal implementation

## Content UX

- Use domain nouns and action-specific verbs.
- Show data freshness, timestamps, source, or confidence where trust depends on it.
- Explain permission limits, plan limits, validation failures, and disabled actions at the point of need.
- Destructive confirmations should name the object, consequence, reversibility, and next state.
- Error copy should say what failed, whether work was saved, what to try next, and whether the system will retry.
- Avoid motivational empty-state copy unless it also provides the next useful action.

## Visual Structure

- The primary action has distinct priority.
- Related elements are grouped by task, not by template.
- Typography scale matches the surface: hero-scale type is not used inside dense tools.
- Cards are used for bounded objects or repeated collections, not as default page texture.
- Color communicates role: action, status, grouping, emphasis, or brand.
- The palette is not one-note unless that restraint is intentional and still supports status and hierarchy.
- Icons clarify recognition and do not replace necessary labels.

## Real Content Stress

Test the design with:

- Long names and labels
- Missing avatars or images
- Zero results
- Many rows
- Large numbers
- Localized text
- Narrow mobile widths
- 200% zoom
- Permission-restricted users
- Server errors
- Slow loading

## Reject These Fixes

- "Make it modern."
- "Make it beautiful."
- "Make it premium."
- "Add cards."
- "Add gradients."
- "Add animation."
- "Make it cleaner."
- "Use icon-only navigation."
- "Lower contrast for elegance."
- "Just use the default component library style."

## Reject These Bans

- "Remove all cards."
- "Remove all gradients."
- "Make it minimal."
- "Make it neutral."
- "Remove illustration."
- "Use less color."
- "Make it more serious."
- "Avoid personality."

Translate each fix or ban into a concrete defect before acting.

## Finding Format

Use the output format defined in `SKILL.md`. Use the full format for high-impact findings and group minor findings.

## Bad vs Good Critique

```text
Bad: Make this dashboard cleaner.
Why bad: Names a taste preference, not an observed defect.
Better: The filter panel, chart legend, and export action compete at the same visual weight; reduce secondary control emphasis so the report status and export path are scannable first.
```

```text
Bad: Add gradients to make it modern.
Why bad: Adds a style before identifying a defect.
Better: The empty state has no next action; add a short explanation, one primary setup action, and a secondary import path before considering illustration or color treatment.
```

```text
Bad: Remove all illustration.
Why bad: Bans expression without proving harm.
Better: Replace the generic AI illustration because it does not show the product domain; use a real product state, domain object, or remove the image if it does not aid comprehension.
```
