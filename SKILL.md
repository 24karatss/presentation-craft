---
name: presentation-craft
description: >-
  Design, visually audit, and package studio-grade 16:9 presentations into
  stage-safe borderless PowerPoint (.pptx) files and crisp review PDFs without
  AI-template cliches, text overlaps, or venue font drift. Use whenever the user
  asks to create, redesign, polish, or export a keynote, pitch deck, sales deck,
  or talk presentation.
---

# Presentation Craft & Stage-Safe Delivery

End-to-end workflow for designing restrained, human-grade 16:9 presentations
(`1920×1080`) and packaging them into bulletproof stage-safe `.pptx` files and
exact 16:9 review PDFs.

## 1. Upfront Intake (Ask Before Designing)

Before building slide layouts, confirm only what is not already specified:
1. **Motion (opt-in only):** Ask whether the user wants any animated/motion
   slides. Default is **static slides**—only build motion when explicitly
   requested (load [references/motion-optional.md](./references/motion-optional.md)
   only if the user opts in).
2. **Audience & mode:** Choose between **Editorial / Pitch** (clean Swiss
   hierarchy, full-bleed color splits, crisp data/diagrams) or **Keynote / Talk
   Poster** (bold display scale, cultural punchlines, visual artifacts)—see
   [references/design-patterns.md](./references/design-patterns.md).
3. **Deliverable defaults (token-lean):**
   - Always ship a **stage-safe hybrid `.pptx`** (and an exact 16:9 `.pdf` when
     the user wants to review/comment).
   - **Never** build an offline HTML Keynote backup unless explicitly asked.
4. **Logos, brand & source assets (always ask upfront):**
   - Ask whether the deck is for a specific brand, organization, or event—and
     request **official logo files (SVG or transparent PNG)**, brand
     colors/fonts, real product screenshots, photography, `.glb` 3D models, or
     Figma frames before designing. Never draw fake/approximate brand logos from
     memory or substitute procedural 3D proxies or fake UI chrome.
5. **Photography & visual sourcing (stock vs. image generation):**
   - **Prefer curated real stock photography** (royalty-free sources such as
     **Unsplash**, **Pexels**, or **Wikimedia Commons** for documentary,
     cultural, geographic, or historical subjects) whenever the slide needs
     real people, places, architecture, or editorial documentary scenes—even if
     your environment has an image-generation tool.
   - **If no image generator is available:** Source high-resolution (`≥ 1600px`
     wide) royalty-free stock photos locally into `./assets/`, or pair clean
     photography with bespoke inline `<svg>` diagrams and bold typographic
     slides.
   - **Use image generation (when available)** mainly for bespoke studio
     still-lifes, seamless color-matched hero backdrops, or conceptual visuals
     you cannot find in stock libraries.
   - **Visual hygiene:** Download all sourced images locally (never rely on
     fragile remote URLs), inspect every downloaded image visually, and reject
     any watermarked preview, blurry low-res crop, or cheesy corporate stock
     cliche (e.g., stiff handshake/pointing-at-whiteboard photos).

## 2. Core Design & Anti-AI-Slop Rules

Every slide must read like a seasoned human art director built it—never like an
automated deck template:

1. **Derive a fresh visual system for every topic or brand:**
   - Choose a bespoke color palette and font pairing from the user's brand
     guidelines or the subject's own character (e.g. crisp monochrome + one
     vivid brand accent, deep navy/cobalt for fintech, bold poster primaries for
     a creative talk, or organic tones only when the topic genuinely calls for
     them). Never reuse a canned palette or copy a fixed slide-by-slide
     sequence—treat [references/design-patterns.md](./references/design-patterns.md)
     as a mix-and-match vocabulary, not a template.
2. **Don't shy away from pure white (`#FFFFFF`):**
   - Defaulting reflexively to warm beige/cream parchment + muted earth tones is
     a loud AI tell. Use crisp pure `#FFFFFF` confidently on light slides so
     typography, photography, and bold color blocks pop cleanly. Use warm
     off-white only when the brand or subject genuinely calls for paper warmth.
3. **Zero boilerplate chrome or filler labels:**
   - Do **not** add running top headers (`TOPIC · SUBTITLE`), slide numbers
     (`01 / 08`), bottom keyword footers, or decorative all-caps eyebrow kickers
     (`PRACTICAL TAKEAWAY`, `KEY METRICS`, `OVERVIEW BRIEF`) unless the user
     explicitly asks for them. Let every slide breathe purely on its content.
4. **Eliminate boxed SaaS card grids:**
   - Avoid rows of rounded white drop-shadow cards with tiny icons. Instead use
     **full-bleed edge-to-edge color columns**, **50/50 full-bleed splits**,
     **hairline-divided architectural columns**, and generous negative space.
5. **Write natural, flowing human copy:**
   - **No staccato two-fragment headlines:** Avoid `Short phrase. Second short
     phrase.` (e.g. `"Fast speed. Zero friction."`). Write natural, flowing
     sentences (`"Built to move teams faster without adding extra friction."`).
   - **No middle-dot buzzword chains:** Never format taglines or footers as
     `Concept A · Concept B · Concept C`.
   - **Normal human numbering:** Write `1.`, `2.`, `3.`, `4.` with the period
     directly after the number—never zero-padded middot labels like `01 · PREP`.
   - **Quiet closers:** Let the closing slide stand on ONE clear statement (or
     brand/contact lockup). Do not dilute it with a second explanatory sub-line
     or footer chrome.
6. **Respect natural line breaks:**
   - Never artificially force short or medium headlines onto two lines when open
     horizontal space exists (e.g. `Standard Plan`, `Enterprise Tier`, or a top
     title with full canvas width). Break lines only deliberately for balance.
7. **Give complex diagrams their own slide:**
   - Never cram multi-part schematics, anatomical illustrations, or layered
     diagrams into a small floating pill or narrow sidebar badge. Give a rich
     visual its own spacious slide with external hairline leader lines pointing
     directly to each real part.
8. **Vary layout rhythm slide to slide:**
   - Alternate dark/color hero slides, crisp `#FFFFFF` editorial spreads,
     full-bleed splits, photography spreads, and clean diagrams so no two
     consecutive slides repeat the exact same template.
9. **Enforce contrast and alignment mathematically:**
   - High-LRV fills (yellow, warm gold, pale tints) always take dark ink—never
     white on light yellow/gold.
   - Lock exact horizontal row baseline parity across comparison columns and
     verify exact left/right container margins.

## 3. Build, Audit & Packaging Workflow

1. **Author clean `1920×1080` slides** (HTML/CSS + true inline `<svg>` vector
   graphics with locally installed `@font-face` fonts, or exported Figma
   `1920×1080` PNGs).
2. **Render & run the automated DOM collision audit:**
   ```bash
   python3 scripts/audit_slides.py --html-dir ./html --out-dir ./out --pdf Deck.pdf
   ```
   - Renders every slide via headless Chrome/Chromium/Edge (macOS, Windows, Linux)
     at exact `1920×1080`.
   - Checks every leaf text bounding box for **zero overlaps** and **zero
     viewport clipping** (catches broken wraps/collisions before anyone sees
     them).
   - Generates `contact-sheet.jpg` and an exact `960×540 pt` (16:9) review PDF.
3. **Mandatory visual inspection:**
   - Open `contact-sheet.jpg` plus full-resolution hero and diagram slides via
     your image reader. Audit line breaks, orphan words, photo seams (sample
     exact edge RGB when blending dark photos into slide backgrounds), contrast,
     and whitespace balance. Fix any issue before packaging `.pptx`.
4. **Package stage-safe hybrid `.pptx`:**
   ```bash
   python3 scripts/build_safe_pptx.py --slides-dir ./out/slides --out ./out/Deck.pptx
   ```
   - Pure Python OOXML—no Office suite required to build. Automatically applies
     all 4 edge-borderline fixes (`<a:ln><a:noFill/></a:ln>`, zeroed
     `theme1.xml`, edge-sampled `<p:bg>`, `50800 EMU` 4px overscan), supports
     optional full-bleed 16:9 auto-playing MP4 embedding, and runs automated
     post-export edge-pixel checks whenever a headless slide converter is
     installed—see [references/pptx-ooxml-spec.md](./references/pptx-ooxml-spec.md).
5. **Deliver cleanly:** Hand the user the verified `.pptx` (and review `.pdf` if
   iterating). Report exact slide count, DOM audit result, and verification status.
