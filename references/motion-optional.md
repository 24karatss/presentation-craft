# Optional Slide Motion & 3D Rendering Reference

Load this reference **only** when the user explicitly opts into animated slides.

## 1. Core Rendering & Precision Guardrails

- **Polite local execution:** Always run render/encode commands with `nice -n 15`
  and capped worker threads (e.g. `--workers 4`) so the host machine stays
  responsive.
- **Linear-light compositing + anti-banding dithering:** Convert sRGB inputs to
  linear light before alpha compositing, blur, or temporal supersampling; apply
  triangular-PDF dithering (`±0.55 LSB`) on 8-bit outputs to prevent banding on
  gradients.
- **Multi-subpath SVG glyph unioning (zero winding cutouts):**
  Brand SVGs frequently export letters like `r`, `n`, `t`, or `b` as overlapping
  opposite-winding subpaths that punch notches under a single `ctx.fill()`.
  Union overlapping strokes at `alpha = 1.0` inside an isolated
  `cairo.CONTENT_ALPHA` group (painting bowl+hole before overlapping stems on
  `b`), then paint once with `ctx.paint_with_alpha(op)` so fades never expose
  double-alpha overlap seams. Zoom-diff every individual letter `2×–4×` against
  the source vector before full render.
- **Synchronized subpixel translation (zero 1px wrap stagger):**
  Never mix `floor(y0 + dy)` with `dy % 1.0` when resting `y0` is non-integer.
  Always derive both from one coordinate:
  ```python
  y_exact = y0 + dy
  iy_base = int(math.floor(y_exact))
  frac_y = y_exact - iy_base  # strictly in [0.0, 1.0)
  ```
  Pad sprites before `ndimage.shift`/blur and run a programmatic per-frame
  Center-of-Mass monotonicity assertion across all frames of rising/gliding text.

## 2. Motion Choreography & Product Demo Hygiene

- **No blank Frame 0:** Frame 0 should immediately establish visual presence.
- **Logo + tagline multi-beat pacing:** Overlap mark arrival into its horizontal
  slide-left (no dead middle stall), keep wordmark per-letter bounce restrained
  (`~10px` calm ease-out) when a tagline follows, pause `~0.20s` for poise, give
  the tagline an unhurried `~1.0s` settle, and hold the finished lockup
  generously (`~2.0s`).
- **Product UI walkthrough hygiene:** Keep demo devices rock-steady and upright
  (`0°` tilt, zero floating bob), pin OS status bars across modal transitions so
  timestamps never double up, composite real third-party UI screenshots (never
  fake drawn icons), and erase old button geometry cleanly before stamping
  state-swap overlays (e.g. `Copy code → ✓ Copied`) so no prior border peeks out.

## 3. Lightweight Local Three.js `.glb` + Clean-Plate Compositing

- Never ship approximate procedural 3D meshes when real `.glb` files exist, and
  avoid heavy local Blender CPU/GPU hogging when lightweight local Three.js
  (`GLTFLoader`) + headless Chromium CDP frame capture suffices.
- Composite transparent 3D renders directly over a clean-plated export of the
  exact slide PNG rather than rebuilding typography or gradients in HTML/CSS.
- **ACESFilmic dark-chrome calibration:**
  - Use a smooth continuous `skySphere` PMREM studio dome (avoid sparse cards in
    a black void).
  - Preserve deep dark lacquer with dielectric clearcoat (`metalness ~0.06`,
    `roughness ~0.015`, `clearcoat: 1.0`) rather than washed-out high-metalness
    silver.
  - Keep warm gold/amber reflectors saturated at moderate intensity (`~4.5`) so
    `ACESFilmicToneMapping` doesn't blow them out to pure white.
  - Give neutral white/matte meshes their own neutral monochrome PMREM `envMap`
    so warm hero rim lights don't tint neutral shadows brown.
  - Always verify 1:1 parity via a side-by-side zoomed crop before full capture.

## 4. Video Encoding & `ffprobe` Gate (BT.709 Tagged)

- **PowerPoint / stage `.mp4` (mandatory whenever embedding in `.pptx`):**
  ```bash
  nice -n 15 ffmpeg -y -loglevel error -framerate 60 -i frames/f_%04d.png \
    -vf "scale=out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int,format=yuv420p,setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709" \
    -c:v libx264 -preset slow -crf 13 -profile:v high \
    -x264-params "aq-mode=3:aq-strength=0.9:deblock=-1,-1" \
    -color_primaries bt709 -color_trc bt709 -colorspace bt709 \
    -movflags +faststart out.mp4
  ```
- **Transparent NLE/web masters (only if requested):** Pair `prores_ks -profile:v 4 -pix_fmt yuva444p12le` + `libvpx-vp9 -pix_fmt yuva420p -metadata:s:v:0 alpha_mode=1` with a background-matched `.mp4` for PowerPoint.
- Run `ffprobe` on every final video to confirm exact dimensions, frame rate,
  `nb_frames`, and `bt709` primaries/transfer/space (never `unknown`).
