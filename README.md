# Presentation Craft

A portable agent skill for designing, auditing, and packaging studio-grade 16:9 presentations (`1920×1080`) into stage-safe borderless `.pptx` decks and exact 16:9 review PDFs—without AI-template cliches, overlapping text, or venue font drift.

## Install

```bash
npx skills add 24karatss/presentation-craft
```

Works with Antigravity, Claude Code, Codex, Cursor, and other Agent Skills–compatible tools.

### Manual install
Clone or download this repository into your agent's skills directory (e.g. `~/.gemini/config/skills/presentation-craft/` or `~/.claude/skills/presentation-craft/`).

## What's Included

- **`SKILL.md`** — Upfront intake (static by default, motion opt-in only, stage-safe `.pptx` always), anti-AI-slop design & copy rules, and QA gates.
- **`references/design-patterns.md`** — Proven slide archetypes (full-bleed color columns, 50/50 splits, dedicated anatomical/system diagrams, stepped hairline paths, quiet closers) and typography/copy red flags.
- **`references/pptx-ooxml-spec.md`** — Borderless hybrid OOXML `.pptx` spec (all 4 edge-borderline fixes, dark-sidebar-flash elimination for optional motion, LibreOffice `1920×1080` edge QA).
- **`references/motion-optional.md`** — Opt-in coded motion & Three.js `.glb` reference (loaded only when motion is explicitly requested).
- **`scripts/audit_slides.py`** — Headless Chromium `1920×1080` renderer + automated DOM bounding-box overlap & viewport-clipping auditor + contact sheet + exact 16:9 review PDF exporter.
- **`scripts/build_safe_pptx.py`** — Stage-safe borderless hybrid `.pptx` builder + automated LibreOffice edge-pixel QA check.

## Requirements (for bundled QA/PPTX scripts)

- Python 3 with `pillow` and `numpy`
- Chromium or Google Chrome (headless rendering & DOM overlap audit)
- Optional: LibreOffice (`soffice`) + `pdftoppm` (automated edge-borderline QA)
