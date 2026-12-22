# Visual Direction

Use this when creating a screen, page, or product look that does not already have one. It owns how to choose a direction, what each kind of surface needs, and how to critique the render. If the repo has a design system or brand, that is the direction: skip to **Surface Guidance** and **Render Critique**.

Why this exists: a model that is only told what to avoid moves to its next most likely design. Each result can look fine alone while unrelated products come out looking like siblings. The fix is to choose, on the record, before writing code.

## Choose A Direction

Keep this to a short plan. Do it before any CSS.

1. **Write down both reflexes.** First, the design that arrives immediately: ground, ink, accent, typeface, layout, hero idea. The metaphor suggested by the product's name or category is almost always part of it. Second, the design you would jump to in order to look *unlike* the first. That one is just as predictable, and other runs of this brief will land on it too.
2. **Inventory the subject.** List six or more concrete things from the user's world: documents they handle, tools, packaging, signage, places, materials, notation, jargon, the time and light they work in. Prefer specifics a practitioner would recognize over symbols an outsider would pick.
3. **Deal two hands.** Run `python3 scripts/deal.py` from this skill's folder. It draws random starting constraints for ground, lead hue, headline type, composition, and how much area the strong color covers (which can override the ground). You cannot pick at random by introspection, so use the script. If it cannot run, use the digits of the current time to index the lists in it.
4. **Draft three directions.** One is your best idea without the hands. The other two each start from a dealt hand and an inventory item that makes sense of it. Each names:
   - ground, ink, and accent as actual color values
   - typefaces and the role of each
   - composition: what is largest, where the eye enters, how regions differ
   - imagery or graphic material, or a decision to have none
   - the product reason for the above

   Constraints are a starting point. Change at most two per hand if they fight the subject, legibility, or category expectations the user relies on, and say which. If a hand still does not suit the audience, redraw it once.
5. **Test and commit.** First drop any direction that hurts the job, or that the intended audience would find off-putting or wrong for this kind of product. Difference is not a merit by itself. Among those that genuinely fit, choose the one furthest from both reflexes, since your own favorite is usually the most probable one. If the user is available and the brief is open, show the options in a few lines each and let them choose.
6. **Write it down.** Put the reflexes, the hands, the three directions, and the choice in your response or working notes before the first line of CSS. A plan made silently tends to be the reflex with a justification attached.

**Sibling test**, used here and again on the render: *would I have given this same ground, ink, type, and layout to an unrelated product?* It fails if two or more of those have no reason specific to this product.

Scale the effort: an internal form needs a sentence per step; a launch page deserves the full plan.

## Carry It Through

- **Color:** Build the neutrals deliberately. A tinted off-white with near-black ink of the same tint is a choice like any other, so it needs a reason. Decide how much of the first screen the strongest color covers; one small accent on neutral is only one of the options, and a full-bleed saturated header is another.
- **Type:** Set the page-level scale before components: sizes, line heights, weights. Large text needs tighter leading and tracking than body text. Choose faces for the subject and the reading conditions, and check the weights, figures, and accented characters the content needs.
- **Composition:** Give the page one dominant element. Vary section structure because the content varies, and keep shared alignment edges while doing it.
- **Shape and depth:** Pick radius, border, and shadow as one decision that suits the direction. Different roles can have different shapes.
- **Imagery:** Prefer real product output, real photography the user supplies, or drawing that explains something. If an asset is missing, say so and leave a clearly labeled slot (group missing facts together instead of scattering placeholders through sentences); do not fill it with abstract blobs or icon tiles.
- **Motion:** Use it to explain a change or for one planned moment. The same entrance on every section is a default.

## Surface Guidance

Identify the surface first; these need different things.

| Surface | Optimize for | Commonly missing |
|---|---|---|
| **Work tool** (dashboard, admin, editor) | Speed, comparison, exceptions, density. Personality lives in type, color ramp, data marks, and wording. | A reason for the order of regions; what the user does after spotting a problem |
| **Consumer app** (personal, household, hobby) | Glanceability, reward, warmth, one-handed use. It can carry far more color, illustration, and voice than a work tool. | Any emotional register; it often ships as an admin list with rounded corners |
| **Marketing page** | One proposition, proof, one next step. The first screen must say what it is and who it is for. | The actual product; objections answered; sections that differ because their arguments differ |
| **Content** (article, docs, portfolio) | Reading rhythm, navigation, typographic detail. | Heading rhythm, captions, figures, and link styles designed as a set |

For work tools and apps, connect the objects: let orders, stock, and schedule explain each other, so a problem shown in one place leads to its cause and its fix. Make sure the sample data actually triggers the main exception the screen exists to catch.

For marketing and content:

- Order sections by the reader's questions, one claim per section. Cut any section that could sit unchanged on a competitor's page.
- Never invent customers, quotes, numbers, prices, certifications, legal claims, or product features. Use what the brief gives, label examples as examples, and list assumptions for the user to confirm.

For apps whose promise depends on something the build lacks (sync, accounts, notifications), tell the user in the handoff. Also say it in the interface at the point where someone would otherwise be misled, such as beside the sync or submit control, and nowhere else.

## Convention Or Slop?

Familiar is not the same as generic. Conventions carry usability; do not break them to look original.

- **Keep** a familiar pattern when it helps the user predict behavior: labeled buttons, standard nav placement, tables for comparison, list rows with an action, readable system-like type in dense UI, checkmarks for done.
- **Question** a familiar pattern when it only decorates or fills space, when it appears on every section regardless of content, or when nobody can say why it is there.
- **Judge clusters, not single traits.** One pill button proves nothing. A page where ground, type, radius, section order, and copy rhythm are all unchosen reads as generated.

Spend originality on expression (color, type, composition, imagery, voice) and keep interaction conventional.

## Render Critique

Do this on screenshots at desktop and mobile widths, not from the code. Two rounds at most.

1. Describe what you see in one sentence as a stranger would. Does it match the direction you committed to, or did it drift back to the reflex?
2. Repeat the sibling test on the image. Name the two traits most likely to appear on any other page you would make, then change them or justify them.
3. Squint: is there one clear entry point, and is the emphasis on the right thing? Is any large area empty for no reason, or any control hard to see against its background?
4. Now open `anti-slop-checklist.md` and scan for tells and defects.
5. Fix, render again, and check what replaced anything you removed. The replacement is often the next default.

When several screens or projects are in reach, compare them side by side. Sameness across unrelated products is invisible from inside one page.

If the user has asked for subagents or a review pass, give a fresh reviewer the screenshots and the brief, without your reasoning.

### Observed convergence (December 2026; revise as models change)

In small tests on one model:

- With no direction method, unrelated briefs mostly came back with a pale green-gray ground, near-black green or teal ink, and one accent.
- Told to avoid that, unrelated briefs moved together to saturated blue, a yellow highlight, and heavy grotesque headlines.

The second result is why the method deals random constraints instead of only naming what to avoid. With dealt constraints, the same briefs came back visibly different from each other, though one accepted a color that suited its audience poorly. Fit comes before difference. Treat a match with either as a prompt to rerun the sibling test, not as a ban.
