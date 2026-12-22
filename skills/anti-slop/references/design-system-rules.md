# Design System Rules

Use design systems to enforce behavioral reliability, accessibility, and optical coherence without flattening every product into the same aesthetic.

## System Before Style (Semantic Token Architecture)

Define tokens by **semantic role and relational tier**, never vibe labels (`premiumGradient`, `coolShadow`, `fancyPurple`):

- **Surface & elevation tokens:** Define canvas, raised container, overlay/popover, sunken/input, and subtle tint roles.
  - *Dark-mode optical calibration:* Never build dark mode by mechanically inverting light tokens. Drop shadows disappear on dark backgrounds, so communicate higher z-elevation through **stepped surface luminance** (or subtle tonal shifts) paired with quiet low-alpha borders—not glaring opaque white strokes. Avoid pure `#FFFFFF` body text on `#000000` canvases for sustained reading (except OLED media canvases or explicit high-contrast/forced-colors modes), keep neutral grays in one cohesive temperature family unless contrast is intentional, and set `color-scheme` per theme so native inputs and scrollbars match.
- **Chromatic budget & status separation:** Separate `action-primary` tokens from `surface-tint`, `brand-decorative`, and `status` (`danger`, `warning`, `success`, `info`) tokens.
  - Do not bind borders, icons, pills, section backgrounds, and primary CTAs to one raw accent hex.
  - On operational surfaces with status/alert semantics, do not recycle `danger`/`warning`/`success` hues for neutral categorical tags.
  - On dark surfaces, desaturate/adapt high-chroma light-mode accents and pastel badge fills so they do not appear to vibrate or overpower primary copy.
- **Relational spacing tiers:** Define spacing by structural relationship—`micro` (icon-to-label, label-to-input), `component` (control/card padding), `group` (between sibling fields/cards), `section` (between distinct task groups), and `layout` (outer gutters)—so `intra-group < inter-group` proximity holds automatically instead of collapsing into `p-6 gap-6` everywhere.
- **Typography & layout-measure tokens:**
  - Limit the design system to a tight set of semantic type roles (`display`, `heading`, `title`, `body`, `label`, `meta`, `code`)—with any individual component typically using 3–4—creating hierarchy through weight, tone, and spacing before adding intermediate pixel sizes.
  - Encode figure styles explicitly: proportional figures for narrative prose vs. `tabular-nums` for numeric table columns and live counters, not whole tables or pages.
  - Separate `prose` reading measure (`45–75ch`, `~65ch` target) from wide `app/grid` container widths.
- **Geometry, motion & layering tokens:** Include radius (respecting concentric nesting `inner = max(0, outer - padding)`), border width, opacity, compositor-safe motion durations/easings, density modes, breakpoints, and a documented semantic `z-index` scale (base, sticky, dropdown, drawer/modal, toast, tooltip) to prevent arbitrary `z-[9999]` wars.

## Component Contracts

Every shared primitive must specify:

- Purpose, semantic HTML/native base, anatomy, and named slots
- Explicit intent/size/density/tone variants
- Full state matrix (matching `SKILL.md`'s canonical interactive states)
- Keyboard, focus-ring, and screen-reader naming contract
- Layout & overflow constraints (flex/grid shrink behavior, truncation vs. wrap, min target size)
- Content limits, missing-data fallbacks, and examples of **when not to use it**

Avoid page-named primitive forks (`DashboardButton`, `HeroCard`, `SettingsInput`) when an intent or density variant on the core primitive fits.

## Extend, Compose, Fork, Or Create

- **Add a variant** when intent, tone, or density differs while anatomy, semantics, and keyboard contract stay identical.
- **Compose locally** when a pattern combines existing primitives for one workflow and is not yet proven to repeat across routes.
- **Create a new primitive** when semantic role, DOM anatomy, or WAI-ARIA keyboard behavior differs.
- **Fork** only when accommodating a use case would make the base primitive's contract misleading, inaccessible, or brittle.
- Never add global variants for one-off art direction.

## Invariants vs Where Rules Can Bend

Rules should flex across contexts:
- **Expert operational workbenches** may tighten density, reduce vertical chrome, and favor compact tables over spacious cards.
- **High-stakes financial, medical, compliance, or destructive flows** should favor unambiguous predictability over visual novelty.
- **Campaign, editorial, onboarding, and brand storytelling surfaces** may introduce custom layout choreography, expressive display type, or bespoke art direction.
- **Early product exploration** should avoid premature abstraction before the user workflow stabilizes.

Even when visual expression bends layout or aesthetic tokens, **keep behavioral invariants stable**:
- Visible keyboard focus and expected key bindings
- Semantic HTML / ARIA roles and programmatic form labels + inline error binding
- Distinct, consistent meanings for `disabled`, `loading`, `selected`, `error`, and destructive actions
- WCAG 2.2 AA readable contrast (and dark-mode optical legibility)
- Minimum pointer/touch target sizes (`24×24px` minimum; `44×44px` preferred on touch)
- Predictable navigation landmarks and Escape/Back dismissal rules

When shipping an intentional one-off surface, state which system invariants remain preserved.

## Governing Expressive Elements

Evaluate existing or proposed visual personality against `SKILL.md`'s Personality Test and classify each element explicitly:

- `Keep:` Supports domain recognition, trust, orientation, or brand voice without harming task clarity.
- `Refine:` Good product fit, but execution hurts hierarchy, contrast, layout resilience, reduced-motion comfort, or load cost.
- `Replace:` Expression has a valid job here, but the current execution is an unearned AI cliché, misleading affordance, or inaccessible pattern.
- `Remove:` Carries no user or brand job, or actively slows/obscures the workflow.

## Pattern Guidance (Context Over Dogma)

- **Cards:** Strong for bounded independent objects, selectable media/catalog items, previews, and movable widgets. Weak as nested default wrappers around every subsection of a single form or table view.
- **Equal grids & Bento mosaics:** Strong when cells hold peer items compared side by side or sampled at comparable priority. Weak when forcing mismatched content into `h-full` empty boxes or chopping sequential steps into tiles.
- **Centered layouts:** Strong for focused auth, search-first entry, single-decision prompts, and singular editorial propositions. Weak when centering multi-line operational body data or left-aligned scanning tables.
- **Neutral vs. expressive typography & color:** Neutral sans workhorses (`Inter`, `Geist`, system fonts) are valid when data clarity and neutrality serve the domain—calibrate scale, weight, tracking, and `tabular-nums` instead of banning fonts. Expressive serifs, monospaces, bold palettes, illustration, and motion are equally valid when grounded in subject matter and subordinate to readability.
