# Presentation Design Patterns & Visual Vocabulary

Distilled from high-craft pitch decks, sales decks, cultural conference
keynotes, and brand presentations. Treat this as a **mix-and-match toolkit**—never
a fixed slide order or fixed palette.

## 1. Choose a Fresh Visual System Per Deck

Never reuse a canned palette or the same font pair across unrelated topics:

- **Palette direction:** Start from the user's brand colors if provided. When
  art-directing from scratch, pick ONE cohesive direction that genuinely fits
  the subject:
  - *Swiss Modern / Tech / Product:* Pure `#FFFFFF`, jet ink, cool neutral tint,
    and one sharp electric brand primary (cobalt, crimson, tangerine, or emerald).
  - *Executive / Finance / Research:* Pure `#FFFFFF`, deep midnight navy or
    charcoal anchor slides, and one restrained accent.
  - *Cultural / Conference Keynote:* Bold poster-grade high contrast (saturated
    primary fields, jet black, crisp white, or acid accent).
  - *Editorial / Culinary / Natural:* Crisp `#FFFFFF` (or subtle warm paper only
    when justified) paired with grounded botanical or mineral tones.
- **Typography pairing (strict 2-font ceiling):**
  - Vary by mode: clean geometric sans-only (e.g. Inter / Outfit / Plus Jakarta
    across weights), expressive condensed display + clean grotesque body (for
    stage talks), or high-contrast editorial serif + clean grotesque body.
  - Tight display tracking (`-0.025em` to `-0.03em`), generous body line-height
    (`1.50–1.58`), tabular numerals (`font-feature-settings: 'tnum' 1`).
  - Safe margins on `1920×1080`: `112px` left/right, `96–128px` top/bottom.

## 2. Two Primary Modes

- **Editorial / Pitch Mode** (investor decks, sales briefs, product overviews,
  educational briefings): Clean Swiss hierarchy, pure `#FFFFFF` light spreads
  alternated with deep saturated or dark anchor slides, bespoke diagrams, and
  authentic product screenshots.
- **Keynote / Stage Talk Mode** (conference talks, brand manifestos, creative
  reviews): Poster-scale display type filling 60–75% of the frame, one
  unmistakable punchline per slide, real cultural artifacts, collages, or
  sculptural cutouts—zero generic stock icons.

## 3. Mix-and-Match Layout Vocabulary (Non-Sequential)

Pick only the layouts that serve your narrative, invent variations freely, and
never repeat the same composition back-to-back.

### Openers, Section Resets & Closers
- **Seamless Hero Cover:** Full-bleed dark, white, or saturated brand canvas +
  one art-directed editorial photo, product hero, or bold typographic lockup.
  Sample the exact edge pixel RGB of any studio photo and match the canvas +
  gradient fade to that exact hex so zero tonal seam appears. Headline +
  optional single-sentence subtitle only—no kickers, footers, or slide numbers.
- **Typographic Manifesto / Poster Interlude:** Giant edge-to-edge display type
  filling 65–75% of a vivid solid or dark canvas as a chapter reset or bold
  thesis punchline, optionally paired with a single sculptural cutout or
  artifact overlapping the typography.
- **Quiet Single-Statement Closer:** Full-bleed rich brand color or dark
  canvas, optional minimal brand mark, and ONE natural flowing closing sentence
  (or contact address). No secondary tagline, no footer strip, no slide counter.

### Numbers, Traction & Proof
- **Monumental Single-Figure Hero:** One massive hero metric (`$1.5M`, `87%`,
  `10×`) anchoring half the slide, paired with 2–3 razor-short outcome lines on
  the opposite side—ideal for funding asks, headline ROI, or key breakthroughs.
- **Full-Bleed Edge-to-Edge Stat Columns:** Upper band (`~42%` height) on
  `#FFFFFF` with flowing headline left + concise companion sentence right;
  lower band (`~58%` height) split into 3–5 borderless solid color columns
  touching left, right, and bottom edges. Enforce dark ink on any high-LRV
  yellow, gold, or pastel column.
- **Edge-to-Edge Stepped Growth Bars:** Borderless vertical rising bars flush
  to the bottom edge with clean tonal progression and crisp top values—zero
  chart axes, zero background gridlines.
- **Proportional Scale Comparison:** Two or three geometrically scaled circles
  or shapes (overlapping or side-by-side) with clean pointer arcs to convey
  order-of-magnitude differences visually instead of a dry table.
- **Asymmetric Editorial + Clean Vector Chart:** Left half holds a clear
  headline + 3 hairline-separated rows (label + body grid, zero boxed borders);
  right half holds a single calm light-neutral panel with one bespoke `<svg>`
  chart (donut ring or bar split) flush with the left rows' bottom baseline.

### Comparisons, Tiers & Systems
- **Clean 50/50 Full-Bleed Split:** Left 50% crisp `#FFFFFF` vs. right 50% deep
  brand color. Keep headings on a single line (`Standard Plan` | `Enterprise
  Tier`) when horizontal space allows, with identical `top` offsets so every
  comparison row shares an exact horizontal baseline across the seam.
- **Horizontal Stacked Tier / Package Bars:** Full-width horizontal color bands
  stacked cleanly with subtle gaps—each row holds Tier/Stage left, Scope
  middle, and Price/Target right. Great for pricing, roadmaps, or deliverables
  without boxy vertical cards.
- **Dedicated System / Anatomical Diagram Slide:** Give complex multi-part
  architecture, anatomy, or workflows their own spacious slide. Center a large
  vector diagram with external hairline leader lines and anchor dots pointing
  directly to each real component—never cram labels inside a small shape.
- **Asymmetric Quadrant Statement:** Giant display headline anchored in one
  quadrant, generous open negative space across half the slide, and a compact
  2×2 or structured insight block nestled cleanly in the opposite diagonal
  quadrant.
- **Dark Architectural Multi-Column Grid:** Dark or saturated rhythm-breaker
  slide with top-left headline and 3 equal bottom columns topped by thin
  hairline rules and normal human numbering (`1.`, `2.`, `3.`).

### Product, Visual Evidence & Process
- **Authentic Product Frame Spread:** Real high-resolution product/app UI
  inside a clean device or browser frame paired with concise benefit copy—never
  fake drawn UI chrome.
- **Editorial Photography Split:** Full-bleed edge-to-edge photograph on one
  side (`~45%` width, `object-fit: cover`) paired with pure `#FFFFFF` on the
  other side for headline, concise story copy, and optional 2-stat proof strip.
- **Curated Visual Wall ("Receipts"):** Crisp mosaic of real screenshots,
  campaigns, or photography filling the canvas (or right 60%) to showcase range
  and execution proof at a glance—zero placeholder boxes.
- **Top-Anchored Stepped Hairline Path (3–4 Steps):** Full-width single-line
  headline at top, followed underneath by a clean `<svg>` stepped polyline with
  accent nodes and normal `1.`–`4.` step titles (never `01 · STEP` middots).
- **Open Partner / Logo Matrix:** Clean `#FFFFFF` canvas with crisp logos and
  1–2 line plain descriptions on a generous 2-row or 3-column grid—zero boxed
  cards around logos.

## 4. Copy & Typography Red Flags (Reject on Sight)

- `Short fragment. Second short fragment.` → Rewrite as one natural sentence.
- `Word · Word · Word` middot lists → Rewrite as prose or drop entirely.
- `01 · LABEL` zero-padded middot headers → Use `1. Label` or plain `Label`.
- `PRACTICAL TAKEAWAY` / `KEY INSIGHTS` / `STRATEGIC OVERVIEW` all-caps kickers
  → Delete unless the label genuinely disambiguates a section.
- Unnecessary 2-line title breaks when the line fits cleanly across open width →
  Widen container or tighten size slightly so it sits on one crisp line.
- Warm beige/cream default canvas on every deck → Default to `#FFFFFF` unless
  warm paper is specifically justified.
