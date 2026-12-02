#!/usr/bin/env python3
"""
Renders 1920x1080 HTML slides via headless Chromium, runs an automated DOM
bounding-box overlap & viewport-clipping audit on every slide, generates a
contact sheet, and optionally exports an exact 16:9 (960x540 pt) review PDF.

Usage:
  nice -n 15 python3 audit_slides.py --html-dir ./html --out-dir ./out --pdf Deck.pdf
"""
import argparse
import math
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from PIL import Image, ImageDraw

AUDIT_SNIPPET = """
<script>
window.addEventListener('load', () => {
  const issues = [];
  const els = Array.from(document.querySelectorAll('h1,h2,h3,h4,p,div,span,li')).filter(el => {
    if (el.closest('svg')) return false;
    return Array.from(el.childNodes).some(n => n.nodeType === 3 && n.textContent.trim().length > 0);
  });
  const boxes = [];
  for (const el of els) {
    const r = el.getBoundingClientRect();
    if (r.width === 0 || r.height === 0) continue;
    if (r.left < -1 || r.top < -1 || r.right > 1921 || r.bottom > 1081) {
      issues.push('CLIP:' + el.textContent.trim().slice(0, 28) + '@' + Math.round(r.right) + 'x' + Math.round(r.bottom));
    }
    boxes.push({ el, r, txt: el.textContent.trim().slice(0, 24) });
  }
  for (let i = 0; i < boxes.length; i++) {
    for (let j = i + 1; j < boxes.length; j++) {
      const a = boxes[i], b = boxes[j];
      if (a.el.contains(b.el) || b.el.contains(a.el)) continue;
      const ox = Math.min(a.r.right, b.r.right) - Math.max(a.r.left, b.r.left);
      const oy = Math.min(a.r.bottom, b.r.bottom) - Math.max(a.r.top, b.r.top);
      if (ox > 4 && oy > 4) issues.push('OVERLAP:' + a.txt + '<->' + b.txt);
    }
  }
  document.documentElement.setAttribute('data-audit', issues.length ? issues.join(' | ') : 'PASS');
});
</script>
"""

def find_chrome():
    for name in (
        "chromium-browser", "chromium", "google-chrome", "google-chrome-stable",
        "microsoft-edge", "msedge", "chrome",
    ):
        found = shutil.which(name)
        if found:
            return found
    # Standard macOS & Windows install locations
    candidates = [
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        "/Applications/Chromium.app/Contents/MacOS/Chromium",
        "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    ]
    for path in candidates:
        if Path(path).exists():
            return path
    raise RuntimeError("No Chrome, Chromium, or Edge binary found.")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--html-dir", required=True, help="Directory with slide-*.html files")
    ap.add_argument("--out-dir", required=True, help="Output directory for slides/, contact-sheet.jpg, PDF")
    ap.add_argument("--pdf", default="", help="Optional review PDF filename inside out-dir")
    ap.add_argument("--cols", type=int, default=3, help="Contact sheet column count")
    args = ap.parse_args()

    chrome = find_chrome()
    html_files = sorted(Path(args.html_dir).glob("*.html"))
    if not html_files:
        sys.exit(f"No .html files found in {args.html_dir}")

    out_dir = Path(args.out_dir)
    slides_dir = out_dir / "slides"
    slides_dir.mkdir(parents=True, exist_ok=True)
    tmp_dir = Path(tempfile.mkdtemp(prefix="slide_audit_"))

    rendered = []
    failures = []
    try:
        for idx, hf in enumerate(html_files, 1):
            raw = hf.read_text(encoding="utf-8")
            # Inject audit script if not already present, preserving relative base href
            base_tag = f'<base href="{hf.parent.resolve().as_uri()}/">'
            injected = raw
            if "<base " not in injected.lower():
                injected = re.sub(r"(<head[^>]*>)", r"\1" + base_tag, injected, count=1, flags=re.I)
            if "data-audit" not in injected:
                injected = injected.replace("</body>", AUDIT_SNIPPET + "</body>")
            tmp_html = tmp_dir / hf.name
            tmp_html.write_text(injected, encoding="utf-8")

            dom = subprocess.check_output(
                [chrome, "--headless=new", "--disable-gpu", "--no-sandbox",
                 "--window-size=1920,1080", "--dump-dom", tmp_html.resolve().as_uri()],
                stderr=subprocess.DEVNULL, text=True
            )
            m = re.search(r'data-audit="([^"]*)"', dom)
            status = m.group(1) if m else "UNKNOWN"
            if status != "PASS":
                failures.append((hf.name, status))

            png_path = slides_dir / f"slide-{idx:02d}.png"
            subprocess.run(
                [chrome, "--headless=new", "--disable-gpu", "--no-sandbox",
                 "--hide-scrollbars", "--force-device-scale-factor=1",
                 "--window-size=1920,1080", f"--screenshot={png_path}", hf.resolve().as_uri()],
                check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL
            )
            im = Image.open(png_path)
            if im.size != (1920, 1080):
                failures.append((hf.name, f"BAD_SIZE:{im.size}"))
            rendered.append(png_path)
            print(f"Slide {idx:02d} ({hf.name}) -> {im.size[0]}x{im.size[1]} | DOM Audit: {status}")
    finally:
        shutil.rmtree(tmp_dir, ignore_errors=True)

    # Build contact sheet
    cols = max(1, min(args.cols, len(rendered)))
    rows = math.ceil(len(rendered) / cols)
    cw, ch, pad, lh = 640, 360, 20, 28
    sheet = Image.new("RGB", (cols * (cw + pad) + pad, rows * (ch + lh + pad) + pad), (18, 18, 20))
    draw = ImageDraw.Draw(sheet)
    for i, p in enumerate(rendered):
        im = Image.open(p).convert("RGB").resize((cw, ch), Image.Resampling.LANCZOS)
        r, c = divmod(i, cols)
        x, y = pad + c * (cw + pad), pad + r * (ch + lh + pad)
        sheet.paste(im, (x, y + lh))
        draw.text((x + 4, y + 6), f"Slide {i+1:02d}", fill=(220, 220, 224))
    sheet_path = out_dir / "contact-sheet.jpg"
    sheet.save(sheet_path, quality=92)
    print(f"Contact sheet: {sheet_path}")

    if args.pdf:
        imgs = [Image.open(p).convert("RGB") for p in rendered]
        pdf_path = out_dir / args.pdf
        imgs[0].save(pdf_path, "PDF", resolution=144.0, save_all=True, append_images=imgs[1:])
        print(f"Review PDF (16:9, {len(imgs)} pages): {pdf_path} ({pdf_path.stat().st_size / 1e6:.2f} MB)")

    if failures:
        print("AUDIT FAILURES:", failures)
        sys.exit(1)

if __name__ == "__main__":
    main()
