# Stage-Safe Hybrid PPTX (OOXML) & QA Reference

Venue computers routinely lack brand fonts, break line-heights, flash black
boxes behind partial-slide videos, and draw faint 1px borders around slide
images. This architecture eliminates all four failures.

## 1. Hybrid Architecture (Zero Venue Drift)

- Every slide is locked as a crisp `1920×1080` PNG (`12192000 × 6858000 EMU`,
  standard 16:9 widescreen).
- Only embed video when the user explicitly opts into motion. Encode embedded
  videos strictly as **H.264 `yuv420p` BT.709 `.mp4`** with `-movflags +faststart`
  (never rely on VP9/ProRes alpha inside PowerPoint).
- Wire embedded video using both standard `a:videoFile r:link` and PowerPoint
  `p14:media r:embed` + `<p:timing>` (`playFrom(0.0)` with optional
  `repeatCount="indefinite"` for loops).

## 2. Eliminate Dark Sidebar Flash on Partial-Slide Motion

PowerPoint and LibreOffice flash a dark letterbox/bounding box before frame 0
paints whenever a non-16:9 video (e.g. `960×1080` phone walkthrough) is placed
over a static slide image.
- **Fix:** Always composite partial-slide motion onto its exact `1920×1080`
  slide background first and embed a **full-bleed 16:9 MP4** whose poster PNG
  matches Frame 0 (or resting frame) pixel-for-pixel.

## 3. Four-Layer 1px Edge-Borderline Elimination

Every layer below is required to guarantee zero grey/white hairlines along slide
edges in PowerPoint, Keynote, and LibreOffice Impress:

1. **Disable strokes on every `<p:pic>`:** Include `<a:ln><a:noFill/></a:ln>`
   inside `<p:spPr>` on both slide background pictures and video posters.
2. **Zero `ppt/theme/theme1.xml` line defaults:** Set all three entries of
   `<a:lnStyleLst>` to `<a:ln w="0"><a:noFill/></a:ln>`.
3. **Match per-slide `<p:bg>` fallback hex:** Explicitly set `<p:bg>` to each
   slide's outer edge color (never leave default `#FFFFFF` behind dark or
   gradient slides).
4. **Apply 4px clean overscan bleed:** Extend every full-bleed `<p:pic>` by
   `50800 EMU` (`~4px`) beyond all four edges:
   `x="-50800" y="-50800" cx="12293600" cy="6959600"`.

## 4. Post-Export Edge Verification (Optional Headless QA)

`build_safe_pptx.py` builds the `.pptx` in pure Python with zero Office
dependencies. On macOS or Windows, you can open the deck directly in PowerPoint
or Keynote to verify presentation mode.

When running headlessly (e.g. Linux or CI) with `soffice` and `pdftoppm`
available, `build_safe_pptx.py` automatically converts and rasterizes every
slide at exact `1920×1080`:

```bash
soffice --headless --convert-to pdf Deck.pptx --outdir /tmp/pptx_qa
pdftoppm -png -scale-to-x 1920 -scale-to-y 1080 /tmp/pptx_qa/Deck.pdf /tmp/pptx_qa/slide
```

- **Why `-scale-to-x 1920 -scale-to-y 1080`?** Headless Impress converts
  `12192000 EMU` to `33866.666` 1/100mm and rounds the PDF MediaBox up to
  `33867`, which causes DPI-based `pdftoppm -r 150` to emit a false `2001st`
  white pixel column. Scaling to exact `1920×1080` tests the true slide viewport
  cleanly.
- Measure mean absolute RGB delta between the outermost 1px border (`row 0`,
  `row -1`, `col 0`, `col -1`) and 6px interior across all four edges of every
  slide. Solid-edge slides must read `0.00` delta.
- If headless conversion tools are not installed, the check is skipped cleanly
  without blocking `.pptx` output.

## 5. Optional Shareable Walkthrough Video (Only on Request)

If the user asks for a shareable video walkthrough of the finished deck:
- Hold static slides `3.0–4.5s` scaled to reading density, insert embedded
  motion clips at native duration, apply gentle `0.35s` crossfades, encode
  `1920×1080 @ 60fps` BT.709 H.264 `+faststart`, and verify with `ffprobe`.
