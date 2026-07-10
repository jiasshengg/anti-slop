# Design System Rules

Use design systems to preserve quality without making every product look the same.

## System Before Style

- Define semantic tokens for roles: surface, text, border, focus, action, danger, success, warning, info, muted.
- Avoid vibe tokens such as `premiumGradient`, `fancyPurple`, or `coolShadow`.
- Token categories should include color, typography, spacing, radius, border, shadow, opacity, motion, density, breakpoint, layout width, and z-index.
- Component variants should describe intent, size, tone, and state.

## Component Contracts

Each reusable component should define:

- Anatomy and slots
- Allowed variants
- State behavior
- Accessibility contract
- Responsive behavior
- Content limits and fallbacks
- Examples of when not to use it

Avoid page-specific primitive forks such as `DashboardButton`, `HeroButton`, or `SettingsButton` when a normal `Button` variant fits.

## Extend, Compose, Fork, Or Create

- Add a variant when intent or state differs but anatomy, semantics, and behavior remain the same.
- Compose locally when the pattern is page-specific, uses existing primitives, and is unlikely to repeat.
- Create a new primitive when anatomy, behavior, accessibility contract, or semantic role differs.
- Fork only when reuse would make the base primitive misleading, unstable, or overloaded.
- Do not add generic variants for one-off styling.

## Where Consistency Matters

- Focus behavior
- Keyboard behavior
- Error handling
- Loading behavior
- Disabled behavior
- Form labeling
- Spacing rhythm
- Typography scale
- Status colors
- Destructive actions

## Where Rules Can Bend

- Expert operational tools may need denser layouts.
- High-stakes medical, financial, or destructive flows may need conservative visuals.
- Campaign, hero, editorial, and storytelling surfaces may need one-off expression.
- Early product exploration may need less abstraction until the workflow stabilizes.
- Brand expression may be strong when it does not mutate core affordances.

Rules may bend for expression, but these should stay stable:

- Focus behavior
- Semantic roles
- Disabled, loading, selected, and error meanings
- Destructive-action treatment
- Readable contrast
- Target size
- Navigation location cues
- Form labeling and validation behavior

When creating a one-off, state which invariants remain unchanged.

## When Personality Has A Job

Keep or strengthen personality when it improves recognition, trust, domain fit, emotional tone, memorability, or comprehension.

Classify expressive elements as:

- `Keep:` It supports a user or brand job and does not harm usability.
- `Refine:` The idea fits, but execution hurts hierarchy, contrast, responsiveness, performance, or state clarity.
- `Replace:` The expression has a job, but the current form is generic, misleading, or inaccessible.
- `Remove:` It has no job or harms task completion.

## Pattern Guidance

- Cards are appropriate for bounded objects, repeated collections, modals, previews, and surfaced tools.
- Cards are weak as the default wrapper for every section of a dense workflow.
- Centered layouts are valid for singular propositions, auth, search-first flows, and focused onboarding.
- Equal grids are valid when comparison is the task.
- Neutral fonts are valid when neutrality serves the product.
- Expressive typography, color, imagery, and motion are valid when they support domain fit, brand, trust, or comprehension.
