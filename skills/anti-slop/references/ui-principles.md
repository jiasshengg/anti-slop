# UI Principles

Use this reference when justifying tradeoffs or testing whether a design decision violates durable human-factors principles. Apply `SKILL.md` for the canonical Defect vs Taste Test, Personality Test, and interactive state list. To choose a direction for new UI, use `visual-direction.md`.

## Timeless Principles & Falsifiable Tests

1. **Purpose before polish**
   - *Rule:* The interface immediately reveals the current object, available primary action, and consequence.
   - *Observable test:* In 5 seconds on a `1280×720` laptop or `375px` mobile screen, is the primary working object (or core proposition on editorial/marketing pages) above the fold with a clear primary path—free of unrequested filler?

2. **Hierarchy is structural**
   - *Rule:* Size, weight, spacing, contrast, and position establish priority before decorative color is applied; chromatic accent is budgeted so focal targets pop.
   - *Observable test:* Convert the screen to grayscale—does priority still hold via spacing and typography? Then isolate the primary accent hue—does it spotlight primary actions/active state rather than flooding borders, passive icons, and backgrounds?

3. **Proximity & containment communicate grouping**
   - *Rule:* Related items sit closer to each other than to neighbors; explicit borders are the last grouping tool, not the first.
   - *Observable test:* Verify `intra-group gap < inter-group gap` (e.g., `label-to-input < field-to-field`). Mentally strip one border/card wrapper: if spacing, alignment, and type weight already keep the group unambiguous, that wrapper is visual noise.

4. **Consistency serves predictability, not sameness**
   - *Rule:* Equivalent actions share location, naming, state semantics, and keyboard behavior across views; layout geometry adapts to the content's job.
   - *Observable test:* Do destructive, primary, disabled, and navigation controls behave identically across screens, while unequal tasks avoid being forced into identical symmetric templates?

5. **Feedback closes temporal loops**
   - *Rule:* Every user action communicates pending progress, completion, failure recovery, or undo proportional to risk.
   - *Observable test:* Click/trigger an action under throttled latency—does the control prevent duplicate submission without width jump, show progress or optimistic update with guaranteed error rollback, and preserve keyboard focus afterward?

6. **Constraints prevent recoverable and irreversible errors**
   - *Rule:* Smart defaults, inline format hints, validation at the point of input, and blast-radius-matched undo/confirm paths prevent mistakes before they happen.
   - *Observable test:* Can a user trigger silent data loss (via backdrop click, `Escape`, Back navigation, or unguarded destructive click) or encounter a disabled action with zero explanation?

7. **Recognition beats recall**
   - *Rule:* Decisions rely on visible domain nouns, units, baselines, and current state rather than memorized icon meanings or hidden gestures.
   - *Observable test:* Can a first-time domain user interpret every icon, metric delta (`vs. prior period`), status indicator, and row action without hovering every element or guessing hidden gestures?

8. **Scanning beats reading**
   - *Rule:* Repeat-use screens enable vertical comparison and exception spotting at a glance, free of echoed subtitles and aligned along clean rails.
   - *Observable test:* Can users compare values down a column (`tabular-nums`, shared alignment rails, clear units) without opening each item, and does deleting any subtitle/helper line actually remove decision-relevant information?

9. **State coverage & layout stability are part of the design**
   - *Rule:* Every state in `SKILL.md`'s canonical state list is designed intentionally, and async transitions preserve geometry.
   - *Observable test:* Do skeletons/placeholders match loaded dimensions (`aspect-ratio` / reserved min-height), and do `0`, `1`, `500+`, error, and permission-restricted states provide clear next steps?

10. **Accessibility & optical comfort are baseline quality**
    - *Rule:* Native semantics, keyboard flows, contrast, target size, zoom resilience, and dark/light optical calibration serve all users.
    - *Observable test:* Complete the core workflow using keyboard only at `200%` zoom, check WCAG 2.2 AA contrast, and confirm dark surfaces avoid pure `#FFF`/`#000` glare (outside OLED media or high-contrast modes) and vibrating neon accents.

11. **Responsive design is priority preservation**
    - *Rule:* Reflow adapts layout density, disclosure, and ergonomics to viewport and input modality—not naive vertical stacking that buries primary actions.
    - *Observable test:* Test `375px`, `768px`, `1280px`, `1440px+`, and awkward intermediate widths (`~520px`, `~900px`)—do comparison anchors survive, prose lines stay readable (`45–75ch`, `~65ch` target), and touch targets stay uncrowded?

12. **Performance shapes trust**
    - *Rule:* Compositor-friendly motion, scoped blur/shadows, and non-blocking updates make software feel dependable.
    - *Observable test:* Does the UI avoid `transition-all` layout thrashing, full-page scroll-jacking, perpetual background animation loops, and main-thread input lag?

## Valid Style Preferences (Context-Dependent, Never Universal Rules)

Any of these can be high quality when earned by the product context—and slop when applied reflexively:

- Minimalist & spacious vs. dense operational workbenches
- Editorial typography & asymmetry vs. utilitarian grids
- Brutalist hairline planes vs. layered tonal surfaces
- Subtle glass/translucency on overlays vs. opaque flat chrome
- Dark-first, light-first, or adaptive dual-polarity themes
- Muted monochrome palettes vs. vibrant multi-hue brand systems
- Expressive illustration & motion vs. zero-ornament clinical clarity
- Rounded soft containers vs. crisp `0px–4px` industrial geometry

## Tradeoff Prompts

When two valid principles pull in opposite directions, resolve the tension explicitly against `User`, `Frequency`, and `Stakes`:

- **Consistency vs. emphasis:** Does uniform styling aid predictability, or flatten the one urgent exception the user came to catch?
- **Whitespace vs. scan density:** Does open spacing clarify grouping for occasional users, or force daily operators to scroll past half the rows they need to compare?
- **Containment vs. openness:** Does a card border clarify an independent interactive object, or add matryoshka clutter where alignment and spacing already suffice?
- **Iconography vs. calm rails:** Does an icon encode distinct status/type recognition at a glance, or add left-edge stutter beside clear labels?
- **Inline speed vs. modal isolation:** Does keeping edits inline preserve comparison context, or does high-stakes irreversibility warrant modal interruption?
- **Deterministic controls vs. AI assistance:** Are structured filters/actions faster and more trustworthy, or is the user's input genuinely unstructured and open-ended?
- **Brand expression vs. task velocity:** Does a signature typographic/motion moment deepen recognition on entry surfaces, or tax repeat operational speed?
- **Abstraction vs. local fit:** Does extracting a shared component enforce accessible contracts, or prematurely freeze an unsettled workflow?
