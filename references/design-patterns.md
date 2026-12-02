# Presentation Design Patterns & Visual Vocabulary

Distilled from high-craft pitch decks, sales decks, cultural conference
keynotes, and brand presentations.

## 1. Two Primary Modes

Choose the mode that matches the room—never blend corporate clutter into a stage
talk or meme chaos into an investor deck:

- **Editorial / Pitch Mode** (investor decks, sales briefs, product overviews,
  educational briefings):
  - Crisp `#FFFFFF` light slides alternated with deep saturated or dark anchor
    slides (`#0B1220`, `#111C16`, or brand primary).
  - Strict **2-font ceiling** (e.g., high-contrast display serif + clean
    grotesque sans, or single geometric sans family across SemiBold/Regular).
  - Tight display tracking (`-0.025em` to `-0.03em`), generous line-height on
    body copy (`1.50–1.58`), tabular numerals (`font-feature-settings: 'tnum' 1`).
  - Margins: `112px` left/right on `1920×1080`, `96–128px` top/bottom.
- **Keynote / Stage Talk Mode** (conference talks, brand manifestos, creative
  reviews):
  - Poster-scale display type filling 60–75% of the frame, bold high-contrast
    brand palettes, one unmistakable punchline per slide.
  - Real cultural artifacts, collages, sculptural cutouts, or product
    screenshots—zero generic stock icons.

## 2. Proven Slide Archetypes (Zero Boxed-Card Clutter)

Rotate across these layouts so consecutive slides feel fresh and intentional:

1. **Seamless Hero Cover:**
   - Full-bleed dark or saturated brand canvas + art-directed editorial photo or
     clean graphic anchored on one side.
   - Sample the exact edge pixel RGB of any dark/light studio photo and match the
     slide canvas + gradient fade to that exact hex so zero tonal seam appears.
   - Only headline + optional single-sentence subtitle. No kickers, no topic
     footers, no slide numbers.
2. **Full-Bleed Edge-to-Edge Stat Columns:**
   - Upper band (`~42%` height) on `#FFFFFF`: flowing headline left + concise
     companion sentence right.
   - Lower band (`~58%` height): 3–5 borderless edge-to-edge solid color columns
     touching left, right, and bottom edges. One short plain label, one huge
     stat (`100–120px`), one crisp description per column. Enforce dark ink on
     any high-LRV yellow/gold/pastel column.
3. **Asymmetric Editorial + Clean Vector Chart:**
   - Left half: clear headline + 3 hairline-separated rows (2-column label +
     body grid, zero boxed borders).
   - Right half: single calm neutral panel (`#F4F5F3`) holding one bespoke `<svg>`
     chart (donut ring, proportional circles, or stepped bars—zero chartjunk,
     zero gridlines) and a balanced 3- or 4-column stat footer flush with the
     left rows' bottom baseline.
4. **Dedicated Anatomical / System Diagram Slide:**
   - When explaining a multi-part structure, process, or system, give the visual
     its own open slide.
   - Center a large, clean vector diagram and use external hairline leader lines
     with tiny anchor dots pointing directly to each exact part—never cram
     orphan labels inside a small decorative shape.
5. **Clean 50/50 Full-Bleed Comparison Split:**
   - Left 50% crisp `#FFFFFF` vs. right 50% deep brand color.
   - Single-line headings (`Standard Plan` | `Enterprise Tier`) when horizontal
     space allows, identical `top` offset on both comparison lists so every row
     shares an exact horizontal baseline across the seam.
6. **Dark Architectural 3-Column Grid:**
   - Dark rhythm-breaker slide with top-left headline and 3 equal bottom columns
     topped by hairline rules and normal human numbering (`1.`, `2.`, `3.`).
7. **Editorial Photography Split:**
   - Left 45% full-bleed edge-to-edge high-craft photo (`object-fit: cover`),
     right 55% pure `#FFFFFF` with bold headline, concise paragraph, optional
     2-stat proof strip, and a natural flowing closing note.
8. **Top-Anchored Stepped Hairline Path (3–4 Steps):**
   - Full-width single-line headline at top.
   - Clean descending/ascending `<svg>` stepped polyline underneath with subtle
     colored dots and normal `1.`–`4.` step titles (never `01 · STEP` middots).
9. **Quiet Single-Statement Closer:**
   - Full-bleed rich brand color or dark radial gradient, optional minimal brand
     seal/logo, and ONE natural flowing closing sentence (or contact address).
     No secondary tagline, no footer strip, no slide counter.

## 3. Copy & Typography Red Flags (Reject on Sight)

- `Short fragment. Second short fragment.` → Rewrite as one natural sentence.
- `Word · Word · Word` middot lists → Rewrite as prose or drop entirely.
- `01 · LABEL` zero-padded middot headers → Use `1. Label` or plain `Label`.
- `PRACTICAL TAKEAWAY` / `KEY INSIGHTS` / `STRATEGIC OVERVIEW` all-caps kickers
  → Delete unless the label genuinely disambiguates a section.
- Unnecessary 2-line title breaks when the line fits cleanly across open width →
  Widen container or tighten size slightly so it sits on one crisp line.
- Warm beige/cream default canvas on every deck → Default to `#FFFFFF` unless
  warm paper is specifically justified.
