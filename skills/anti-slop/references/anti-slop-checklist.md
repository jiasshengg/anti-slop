# Anti-Slop Checklist

Use this file to diagnose AI-generated UI tells, product-truth failures, microcopy bloat, spatial/optical defects, and happy-path data fragility. Start from the canonical `Context Snapshot` and state list in `SKILL.md`. Use `component-review-checklist.md` for per-component contracts, `accessibility-checklist.md` for WCAG/DOM gates, and `implementation-workflow.md` for code and verification steps.

## First-Order vs Second-Order Slop Scan

When creating UI, use this file after the first render; `visual-direction.md` covers what to do beforehand. A tell is a reason to look again, not proof of a defect. Clusters of unchosen traits matter more than any single one.

Run the **Competitor & Template Swap Test**: if you replaced the brand name and domain nouns, would this UI look like either a default LLM starter template or a generic "agency taste" template?

### First-Order Default Slop (Statistical Median)
- **Unrequested dashboard shell:** 4 equal KPI cards (with ungrounded `+12.4%` green pills and unlabeled sparklines) above a chart and table—even when the user's job is triage, editing, or search.
- **Matryoshka container soup:** Tinted canvas → bordered/shadowed outer card → bordered inner sub-panel → bordered item card → colored pills.
- **Uniform rhythm & cloning:** Identical `p-6 gap-6` spacing at every hierarchy tier; cookie-cutter `Eyebrow Pill ✨ → Centered Gradient Headline → Dual CTAs → Logo Row → 3 Equal Icon-Box Cards`.
- **Unconfigured starter tokens:** Raw library defaults shipped with zero domain calibration, paired with indigo/violet glows and decorative `border-left` stripes that impersonate status states.
- **Potemkin chrome & trust theater:** Inert search/bell/menu icons, pulsing fake "live" dots, fabricated personas ("Sarah Chen", "Acme Corp"), and plausible hardcoded numbers disconnected from data.

### Second-Order Overcorrection Slop ("Taste-Template" Dogma)
- **Editorial/luxury cosplay inside tools:** Giant `clamp()` display serifs, single colored italic-serif accent words (*"Operate with *precision*"*), warm-cream/terracotta fallback palettes, and `py-32` gallery spacing applied to repeat-use operational apps, starving above-the-fold data density.
- **Fake brutalist / HUD cosplay:** Decorative `[ SYS // 01 ]`, `REV 2.6`, ASCII crosshairs, barcodes, scanlines, or ALL-CAPS micro-labels added to products where they carry zero domain, cultural, or editorial meaning.
- **Black plus acid:** Near-black ground, one neon accent, colored glows, and gray body text on products with no reason to be dark.
- **Broadsheet by reflex:** Hairline rules, zero radius, and newspaper columns where nothing about the subject is editorial.
- **Bento by reflex:** Linear workflows, forms, or comparisons cut into mismatched tiles with empty dead zones.
- **Performative motion & scroll-jacking:** Perpetual loops, typewriter inputs, cursor glows, `ScrollTrigger` pinning, `opacity: 0.1` scroll-scrubbed text, or slow `blur()` entrance reveals that delay reading or ignore reduced-motion preferences.
- **"Taste-first" contrast loss:** Warm muted gray-on-bone text, low-contrast red accents on black, full-screen SVG noise/grain, or background photos behind body prose pushing effective contrast below 4.5:1.

### Convergence And Small Tells (reviewed December 2026)

These are current habits, drawn from designer write-ups, vendor guidance, and our own test builds. Each is fine when chosen for a reason.

- **House palette:** The same faintly tinted off-white, near-black ink of the same tint, and lone accent across unrelated products, or the usual escape from it: saturated blue, yellow highlight, and heavy grotesque headlines.
- **Name-as-concept:** The hero or signature graphic illustrates the product's name or the category's most obvious symbol.
- **Meta furniture:** Tiny all-caps or monospace eyebrows over every heading, `A · B · C` detail strings on every row, `//` prefixes, and `01 / 02 / 03` on things that are not a sequence.
- **Accent word:** One headline word in a different color or style.
- **Uniform softness:** One radius, one shadow, and pill buttons on every element whatever its role.
- **Reflex details:** `→` on every link, emoji as icons, colored top or left edges on cards, the same fade-up on every section, hover-lift on things that are not clickable.
- **Stock marketing order:** Stat banner, three steps, three features, three prices with "Most popular", FAQ, closing banner that repeats the hero.
- **Narrating copy:** Text that explains the interface ("Select a row to see details" beside obvious rows) or the build ("processed locally", "no mock data", raw field names as labels).
- **Copy rhythm:** Short paired sentences as headlines ("X first. Then Y."), "No X. No Y.", and reflexive groups of three.
- **Invented proof:** Fabricated testimonials, logos, statistics, prices, features, or legal terms.

After removing a tell, check what took its place.

## Product Truth & Potemkin Audit

- **Direct workflow entry:** Opens on the user's real object and primary task, not a marketing hero or decorative overview unless requested.
- **Zero inert chrome:** Every rendered control (global search, notification bell, filter chip, sort header, `...` menu item, avatar menu, `Export` button) triggers real state/navigation or is omitted (or explicitly disabled with an inline reason). No `onClick={() => {}}`, `href="#"`, fake unread count `3`, or toast-only fake exports.
- **Telemetry grounding ("Compared to what?"):**
  - Every delta (`+12.4%`, `-$4.2K`) states its baseline window (`vs. prior 30d`, `vs. target`) and uses **domain-accurate polarity** (rising latency, churn, or error rate is bad—never auto-green because the sign is `+`).
  - Trend sparklines declare time window and unit (with min/max or hover/focus readout so minor noise does not look like an outage).
  - Composite scores (`Health: 92%`, `AI Score`) expose inputs/thresholds and link to actionable remediation—otherwise replace with direct counts (`6 of 74 docs missing owners`).
  - Day-0 / `<2` data points show an honest empty comparison (`Needs 7d history`), never fabricated curves or `NaN%`.
  - Summary KPI totals reconcile mathematically with adjacent charts and table row counts.

## Information Architecture Review

Map before restyling:
- Core domain objects, relationships, and primary action per object.
- User entry point, happy path, recovery/undo path, and escape path.
- Decision-critical fields that must remain visible while acting vs. secondary detail suited for progressive disclosure.
- Navigation structured around user jobs rather than internal database tables or org charts.

## Content UX & AI-Chrome Discipline

- **Information-Gain ("Delete It") & 3-Layer Echo Scan:** Check Page Title → Subtitle → Section/Card Title → Empty State. If a subtitle only echoes the heading (`Team Members` → *"Manage your team members and roles"* → `Team Overview`), delete it or replace it with information the user needs for a decision here.
- **Return-Frequency Voice Test:** Reserve welcome banners and value-prop cheerleading (*"Welcome back, Sarah! 👋 Supercharge your day"*) for marketing or dismissible first-run onboarding—never permanent chrome above daily tools.
- **No-Hype & Competitor-Swap Copy:** Use domain nouns and consequence-specific verbs (`Approve 4 payouts`, `Revoke API key`). Cut buzzwords (*seamless, supercharge, unlock insights, elevate, magic, next-gen*) and formulaic *"It's not just X — it's Y"* filler.
- **Deterministic vs. Stochastic (`AI ✨`) Control Test:**
  - Keep deterministic filters, sorts, tables, and direct manipulation primary whenever attributes are structured and finite.
  - Never slap `✨` badges onto deterministic features or replace 1-click controls with a blank floating chat box.
  - When AI assistance is genuinely earned (open-ended synthesis, drafting, unstructured search), scope it to the target object, label draft/probabilistic output honestly, and support inspect, edit, cancel, and rollback.
- **Actionable operational copy:** Explain disabled controls, plan/permission gates, and validation limits at the point of interaction. Error copy must state what failed, whether user input was saved, and the next recovery action. Destructive prompts must name the exact target, blast radius, and reversibility.

## Visual & Spatial Structure (Aesthetic-Agnostic Tests)

- **Containment depth (≤2 enclosed levels default):** Escalate grouping through *whitespace → alignment → surface tone → border*. Flag 3+ stacked padded/shadowed visual enclosures (canvas → card → inner box → item card) or redundant `border + shadow + fill` on the same wrapper. *(Flat hairline grids are a valid alternative when the brief or domain gives a reason for them.)*
- **Proximity ratio (`intra-group < inter-group`):** Label-to-control gap must be tighter than field-to-field gap; internal card padding and item gaps must bind related content more tightly than inter-section spacing (never uniform `p-6 gap-6` everywhere).
- **Earned equal grids & Bento layouts:** Use equal-width 3-card grids, KPI strips, or Bento mosaics only when items are parallel peers meant for comparison. Flag forced `h-full` empty voids, sequential steps broken into grids, or trivial metadata given equal area to core alerts.
- **Alignment rails & laptop fold budget:** Trace shared left/right edges across header, filters, and content (eliminate accidental 2–8px padding drift). At `1280×720`, persistent chrome in repeat-use tools must not push the primary working object or first data rows below the fold.
- **Accent isolation & badge restraint:**
  - Squint test: primary CTA and active selection must stand out chromatically instead of sharing the exact same saturated brand hue with borders, passive icons, section tints, and pills.
  - Avoid **badge confetti** (3+ colored pills per row/card in operational lists). On surfaces that display status or alerts, reserve `red`, `amber`, and `green` for semantic severity/state rather than neutral categories like `"Design"` or `"Enterprise"` (intentional multi-hue editorial or brand tag systems are fine when paired with clear labels and WCAG contrast).
- **Dark-mode optical sanity (when dark theme exists):** Communicate z-elevation with stepped surface luminance rather than vanished black shadows or glaring opaque white borders; avoid sustained `#FFFFFF`-on-`#000000` halation and thin `<400` strokes for body text (except OLED media canvases or explicit high-contrast/forced-colors modes); desaturate/adapt high-chroma accents so they do not vibrate on dark surfaces.
- **Typography & icon discipline:**
  - Limit a component to 3–4 clear type roles using weight, tone, and position before adding new sizes (avoid 1px arbitrary font-size sprawl and hero-scale headers inside dense tools).
  - Cap continuous reading prose at `45–75ch` (`~65ch` target) on `1440px+` screens (do **not** cap data tables, logs, code editors, or toolbars) and check multi-line headings for single-word orphans.
  - **Icon masking test:** If hiding an icon loses zero recognition/status speed—and hiding the text leaves an arbitrary metaphor (`Sparkles`, `Zap`, `Layers` on every stat/heading)—remove the icon confetti. Never use icon-only controls without accessible names and universally recognized glyphs.

## Adversarial Data Stress (7-Class Fixture Pack)

AI seed arrays default to 3–4 balanced `Acme Corp` items with 18-character titles, round numbers, and 100% populated fields—hiding layout collapse. Test with:

1. **Cardinality sweep:** `0` (distinguish true first-run empty from filtered-zero with `[Clear filters]`), `1` (check orphan grid stretch), `2`, and `500+` (pagination/virtualization, sticky headers, `"25 selected on this page"` vs. `"Select all 500"`).
2. **Unbroken tokens:** Long emails, UUIDs, file paths, and query URLs (verify flex/grid `min-w-0` wrapping/truncation without horizontal blowout or hiding distinguishing ID suffixes).
3. **Multi-line & localization expansion:** 110-char title next to a 3-char title, `+30%` German/localized button labels, CJK/RTL scripts, and `200%` browser zoom.
4. **Numeric extremes & skew:** `0`, negative values (`-$14,230.99`), `9,842,190,441`, `null` (`—`, never coerced to `$0`), `tabular-nums` decimal alignment, and `[0, 2, 3, 4200]` chart outliers.
5. **Sparse optional fields:** Missing avatar, owner, description, due date, and tags (clean fallbacks—never literal `null`, `undefined`, or collapsed row heights).
6. **Extreme media ratios:** Broken/404 image, `16:1` wide logo, `1:4` tall screenshot, dark transparent PNG on dark surface, dimensioned aspect slots (zero CLS).
7. **Temporal edge cases:** `Just now`, `5 years ago`, future dates, stale feeds, mixed timezones, and slow-network pending transitions.

## Reject Vague Fixes And Dogmatic Bans

Translate every vague prompt or aesthetic prejudice into a falsifiable defect before acting:

- **Reject vague fixes:** *"Make it modern / clean / sleek / premium"*, *"Add cards / gradients / glass / animation"*, *"Put it in a modal"*, *"Add an AI ✨ assistant"*, *"Lower contrast so it feels calm"*, *"Fill it with mock KPIs so it looks complete."*
- **Reject dogmatic bans:** *"Remove all cards / gradients / modals / sparklines / illustrations"*, *"Ban Inter / Geist / Tailwind / shadcn / Lucide / em dashes"*, *"Never center hero text"*, *"Never use Bento grids"*, *"Strip all personality."* *(Primitives and fonts are not slop; unconfigured defaults and context mismatches are.)*

## Bad vs Good Critique

```text
Bad: Make this dashboard cleaner and less AI-looking.
Why bad: Names a vibe without diagnosing product truth or visual hierarchy.
Better: The top 4 KPI tiles repeat ungrounded "+12%" green pills with no baseline period and push the delayed-shipments table below the 1280×720 fold; remove unbacked KPIs (or collapse into inline status counts with "vs. yesterday") so actionable rows open above the fold.
```

```text
Bad: Ban Inter and shadcn cards; switch to warm cream, editorial serifs, and py-32 sections.
Why bad: Replaces first-order SaaS clichés with second-order editorial cosplay that harms dense operational scanning.
Better: Keep the existing sans typeface for dense legibility, enable tabular-nums on financial columns, remove two redundant nested card borders around the table, and tighten label-to-value spacing relative to row-to-row spacing.
```

```text
Bad: Remove all badges and icons.
Why bad: Blanket ban destroys useful status scanning along with decoration.
Better: Each row currently renders 4 colored pills (department, plan, region, status) plus decorative Sparkles/Layers icons, burying overdue alerts; render neutral metadata as plain text columns and reserve high-chroma red/amber badges + warning icons strictly for actionable exceptions.
```
