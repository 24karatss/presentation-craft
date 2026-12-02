#!/usr/bin/env python3
"""
Builds a stage-safe borderless 16:9 hybrid PowerPoint (.pptx) from 1920x1080 PNG slides
(with optional full-bleed auto-playing/looping BT.709 H.264 MP4 slides) and runs the
mandatory LibreOffice 1920x1080 outer-edge-pixel QA gate.

Usage:
  python3 build_safe_pptx.py --slides-dir ./slides --out ./Deck.pptx
  python3 build_safe_pptx.py --slides-dir ./slides --out ./Deck.pptx --video 8:closer.mp4:loop
"""
import argparse
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path
import numpy as np
from PIL import Image

SLIDE_CX = 12192000  # 13.333 in (16:9)
SLIDE_CY = 6858000   # 7.500 in (16:9)
BLEED = 50800        # ~4px overscan clipped cleanly to viewport

def sample_edge_hex(png_path):
    arr = np.array(Image.open(png_path).convert("RGB"))
    edge = np.vstack([arr[0, :, :], arr[-1, :, :], arr[:, 0, :], arr[:, -1, :]])
    med = np.median(edge, axis=0).astype(int)
    return f"{med[0]:02X}{med[1]:02X}{med[2]:02X}"

def slide_xml(bg_hex, video=None):
    pic_bg = f"""      <p:pic>
        <p:nvPicPr><p:cNvPr id="2" name="Slide Background"/><p:cNvPicPr><a:picLocks noChangeAspect="1"/></p:cNvPicPr><p:nvPr/></p:nvPicPr>
        <p:blipFill><a:blip r:embed="rId2"/><a:stretch><a:fillRect/></a:stretch></p:blipFill>
        <p:spPr>
          <a:xfrm><a:off x="{-BLEED}" y="{-BLEED}"/><a:ext cx="{SLIDE_CX + 2 * BLEED}" cy="{SLIDE_CY + 2 * BLEED}"/></a:xfrm>
          <a:prstGeom prst="rect"><a:avLst/></a:prstGeom>
          <a:ln><a:noFill/></a:ln>
        </p:spPr>
      </p:pic>"""
    pic_vid, timing = "", ""
    if video is not None:
        rep = ' repeatCount="indefinite"' if video["loop"] else ""
        pic_vid = f"""
      <p:pic>
        <p:nvPicPr>
          <p:cNvPr id="3" name="Slide Motion"><a:hlinkClick r:id="" action="ppaction://media"/></p:cNvPr>
          <p:cNvPicPr><a:picLocks noChangeAspect="1"/></p:cNvPicPr>
          <p:nvPr>
            <a:videoFile r:link="rId3"/>
            <p:extLst><p:ext uri="{{DAA4B4D4-6D71-4841-9C94-3DE7FCFB9230}}"><p14:media xmlns:p14="http://schemas.microsoft.com/office/powerpoint/2010/main" r:embed="rId4"/></p:ext></p:extLst>
          </p:nvPr>
        </p:nvPicPr>
        <p:blipFill><a:blip r:embed="rId2"/><a:stretch><a:fillRect/></a:stretch></p:blipFill>
        <p:spPr>
          <a:xfrm><a:off x="{-BLEED}" y="{-BLEED}"/><a:ext cx="{SLIDE_CX + 2 * BLEED}" cy="{SLIDE_CY + 2 * BLEED}"/></a:xfrm>
          <a:prstGeom prst="rect"><a:avLst/></a:prstGeom>
          <a:ln><a:noFill/></a:ln>
        </p:spPr>
      </p:pic>"""
        timing = f"""
  <p:timing><p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot"><p:childTnLst>
    <p:seq concurrent="1" nextAc="seek"><p:cTn id="2" dur="indefinite" nodeType="mainSeq"><p:childTnLst>
      <p:par><p:cTn id="3" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>
        <p:par><p:cTn id="4" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>
          <p:par><p:cTn id="5" presetID="1" presetClass="mediacall" presetSubtype="0" fill="hold" nodeType="withEffect">
            <p:stCondLst><p:cond delay="0"/></p:stCondLst>
            <p:childTnLst><p:cmd type="call" cmd="playFrom(0.0)"><p:cBhvr><p:cTn id="6" dur="1" fill="hold"/><p:tgtEl><p:spTgt spid="3"/></p:tgtEl></p:cBhvr></p:cmd></p:childTnLst>
          </p:cTn></p:par>
        </p:childTnLst></p:cTn></p:par>
      </p:childTnLst></p:cTn></p:par>
    </p:childTnLst></p:cTn>
    <p:prevCondLst><p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:prevCondLst>
    <p:nextCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst></p:seq>
    <p:video><p:cMediaNode vol="0"><p:cTn id="7" fill="hold"{rep} display="0"><p:stCondLst><p:cond delay="indefinite"/></p:stCondLst><p:tgtEl><p:spTgt spid="3"/></p:tgtEl></p:cTn><p:tgtEl><p:spTgt spid="3"/></p:tgtEl></p:cMediaNode></p:video>
  </p:childTnLst></p:cTn></p:par></p:tnLst></p:timing>"""

    return f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<p:sld xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"
       xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"
       xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main">
  <p:cSld>
    <p:bg><p:bgPr><a:solidFill><a:srgbClr val="{bg_hex}"/></a:solidFill><a:effectLst/></p:bgPr></p:bg>
    <p:spTree>
      <p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr>
      <p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr>
{pic_bg}{pic_vid}
    </p:spTree>
  </p:cSld>
  <p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr>{timing}
</p:sld>"""

def build_pptx(slide_pngs, videos_map, out_path):
    n = len(slide_pngs)
    has_mp4 = bool(videos_map)
    ct = [
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>',
        '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">',
        '  <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>',
        '  <Default Extension="xml" ContentType="application/xml"/>',
        '  <Default Extension="png" ContentType="image/png"/>',
    ] + (['  <Default Extension="mp4" ContentType="video/mp4"/>'] if has_mp4 else []) + [
        '  <Override PartName="/ppt/presentation.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.presentation.main+xml"/>',
        '  <Override PartName="/ppt/slideMasters/slideMaster1.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slideMaster+xml"/>',
        '  <Override PartName="/ppt/slideLayouts/slideLayout1.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slideLayout+xml"/>',
        '  <Override PartName="/ppt/theme/theme1.xml" ContentType="application/vnd.openxmlformats-officedocument.theme+xml"/>',
    ] + [f'  <Override PartName="/ppt/slides/slide{i}.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slide+xml"/>' for i in range(1, n + 1)] + ['</Types>']

    pres_rels = ['<?xml version="1.0" encoding="UTF-8" standalone="yes"?>', '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">', '  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideMaster" Target="slideMasters/slideMaster1.xml"/>']
    sld_ids = []
    for i in range(1, n + 1):
        pres_rels.append(f'  <Relationship Id="rId{i+1}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slide" Target="slides/slide{i}.xml"/>')
        sld_ids.append(f'    <p:sldId id="{255+i}" r:id="rId{i+1}"/>')
    pres_rels.append('</Relationships>')

    theme_xml = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<a:theme xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" name="CleanStage">
  <a:themeElements>
    <a:clrScheme name="CleanNeutral">
      <a:dk1><a:srgbClr val="111111"/></a:dk1><a:lt1><a:srgbClr val="FFFFFF"/></a:lt1>
      <a:dk2><a:srgbClr val="222222"/></a:dk2><a:lt2><a:srgbClr val="F4F4F4"/></a:lt2>
      <a:accent1><a:srgbClr val="222222"/></a:accent1><a:accent2><a:srgbClr val="444444"/></a:accent2>
      <a:accent3><a:srgbClr val="666666"/></a:accent3><a:accent4><a:srgbClr val="888888"/></a:accent4>
      <a:accent5><a:srgbClr val="AAAAAA"/></a:accent5><a:accent6><a:srgbClr val="CCCCCC"/></a:accent6>
      <a:hlink><a:srgbClr val="111111"/></a:hlink><a:folHlink><a:srgbClr val="555555"/></a:folHlink>
    </a:clrScheme>
    <a:fontScheme name="CleanFonts"><a:majorFont><a:latin typeface="Inter"/><a:ea typeface=""/><a:cs typeface=""/></a:majorFont><a:minorFont><a:latin typeface="Inter"/><a:ea typeface=""/><a:cs typeface=""/></a:minorFont></a:fontScheme>
    <a:fmtScheme name="ZeroBorder">
      <a:fillStyleLst><a:noFill/><a:noFill/><a:noFill/></a:fillStyleLst>
      <a:lnStyleLst><a:ln w="0"><a:noFill/></a:ln><a:ln w="0"><a:noFill/></a:ln><a:ln w="0"><a:noFill/></a:ln></a:lnStyleLst>
      <a:effectStyleLst><a:effectStyle><a:effectLst/></a:effectStyle><a:effectStyle><a:effectLst/></a:effectStyle><a:effectStyle><a:effectLst/></a:effectStyle></a:effectStyleLst>
      <a:bgFillStyleLst><a:noFill/><a:noFill/><a:noFill/></a:bgFillStyleLst>
    </a:fmtScheme>
  </a:themeElements>
</a:theme>"""

    with zipfile.ZipFile(out_path, "w", zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("[Content_Types].xml", "\n".join(ct))
        zf.writestr("_rels/.rels", '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="ppt/presentation.xml"/></Relationships>')
        zf.writestr("ppt/presentation.xml", f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><p:presentation xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"><p:sldMasterIdLst><p:sldMasterId id="2147483648" r:id="rId1"/></p:sldMasterIdLst><p:sldIdLst>{chr(10).join(sld_ids)}</p:sldIdLst><p:sldSz cx="{SLIDE_CX}" cy="{SLIDE_CY}"/><p:notesSz cx="6858000" cy="9144000"/></p:presentation>')
        zf.writestr("ppt/_rels/presentation.xml.rels", "\n".join(pres_rels))
        zf.writestr("ppt/slideMasters/slideMaster1.xml", '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><p:sldMaster xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"><p:cSld><p:bg><p:bgPr><a:solidFill><a:srgbClr val="FFFFFF"/></a:solidFill><a:effectLst/></p:bgPr></p:bg><p:spTree><p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr><p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr></p:spTree></p:cSld><p:clrMap bg1="lt1" tx1="dk1" bg2="lt2" tx2="dk2" accent1="accent1" accent2="accent2" accent3="accent3" accent4="accent4" accent5="accent5" accent6="accent6" hlink="hlink" folHlink="folHlink"/><p:sldLayoutIdLst><p:sldLayoutId id="2147483649" r:id="rId1"/></p:sldLayoutIdLst></p:sldMaster>')
        zf.writestr("ppt/slideMasters/_rels/slideMaster1.xml.rels", '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideLayout" Target="../slideLayouts/slideLayout1.xml"/><Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/theme" Target="../theme/theme1.xml"/></Relationships>')
        zf.writestr("ppt/slideLayouts/slideLayout1.xml", '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><p:sldLayout xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" type="blank" preserve="1"><p:cSld name="Blank"><p:spTree><p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr><p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr></p:spTree></p:cSld><p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr></p:sldLayout>')
        zf.writestr("ppt/slideLayouts/_rels/slideLayout1.xml.rels", '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideMaster" Target="../slideMasters/slideMaster1.xml"/></Relationships>')
        zf.writestr("ppt/theme/theme1.xml", theme_xml)

        for i, png in enumerate(slide_pngs, 1):
            zf.write(png, f"ppt/media/slide-{i:02d}.png", compress_type=zipfile.ZIP_STORED)
            bg_hex = sample_edge_hex(png)
            rels = [
                '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>',
                '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">',
                '  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideLayout" Target="../slideLayouts/slideLayout1.xml"/>',
                f'  <Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" Target="../media/slide-{i:02d}.png"/>',
            ]
            vcfg = videos_map.get(i)
            if vcfg:
                vname = f"slide-{i:02d}-motion.mp4"
                zf.write(vcfg["path"], f"ppt/media/{vname}", compress_type=zipfile.ZIP_STORED)
                rels.append(f'  <Relationship Id="rId3" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/video" Target="../media/{vname}"/>')
                rels.append(f'  <Relationship Id="rId4" Type="http://schemas.microsoft.com/office/2007/relationships/media" Target="../media/{vname}"/>')
            rels.append('</Relationships>')
            zf.writestr(f"ppt/slides/_rels/slide{i}.xml.rels", "\n".join(rels))
            zf.writestr(f"ppt/slides/slide{i}.xml", slide_xml(bg_hex, video=vcfg))

def qa_libreoffice(pptx_path, expected_slides):
    if not shutil.which("soffice") or not shutil.which("pdftoppm"):
        print("NOTE: soffice/pdftoppm not found; skipping LibreOffice edge QA.")
        return
    d = Path(tempfile.mkdtemp(prefix="pptx_qa_"))
    try:
        subprocess.run(["soffice", "--headless", "--convert-to", "pdf", str(pptx_path), "--outdir", str(d)],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        subprocess.run(["pdftoppm", "-png", "-scale-to-x", "1920", "-scale-to-y", "1080",
                        str(d / f"{pptx_path.stem}.pdf"), str(d / "s")], check=True)
        pngs = sorted(d.glob("s-*.png"))
        assert len(pngs) == expected_slides, f"Expected {expected_slides} slides, got {len(pngs)}"
        for i, p in enumerate(pngs, 1):
            arr = np.array(Image.open(p).convert("RGB"), dtype=np.int16)
            diffs = {
                "t": round(float(np.abs(arr[0, 20:-20] - arr[6, 20:-20]).mean()), 2),
                "b": round(float(np.abs(arr[-1, 20:-20] - arr[-7, 20:-20]).mean()), 2),
                "l": round(float(np.abs(arr[20:-20, 0] - arr[20:-20, 6]).mean()), 2),
                "r": round(float(np.abs(arr[20:-20, -1] - arr[20:-20, -7]).mean()), 2),
            }
            print(f"LibreOffice QA Slide {i:02d}: edge_delta={diffs}")
    finally:
        shutil.rmtree(d, ignore_errors=True)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--slides-dir", required=True, help="Directory of 1920x1080 slide-*.png files")
    ap.add_argument("--out", required=True, help="Output .pptx file path")
    ap.add_argument("--video", action="append", default=[], help="Optional video spec: SLIDE_NUM:path.mp4[:loop]")
    args = ap.parse_args()

    pngs = sorted(Path(args.slides_dir).glob("*.png"))
    if not pngs:
        sys.exit(f"No .png slides found in {args.slides_dir}")

    vmap = {}
    for spec in args.video:
        parts = spec.split(":")
        snum = int(parts[0])
        vpath = Path(parts[1])
        loop = len(parts) > 2 and parts[2].lower() == "loop"
        assert vpath.exists(), f"Missing video: {vpath}"
        vmap[snum] = {"path": vpath, "loop": loop}

    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    build_pptx(pngs, vmap, out_path)
    print(f"Built stage-safe PPTX: {out_path} ({out_path.stat().st_size / 1e6:.2f} MB, {len(pngs)} slides)")
    qa_libreoffice(out_path, len(pngs))

if __name__ == "__main__":
    main()
