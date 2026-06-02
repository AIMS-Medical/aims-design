"""Build PPT-ready exports from the recorded frames.

Produces, under export/:
  - aims-od-architecture.mp4   (full animation, H.264)
  - aims-od-architecture.gif   (lighter, looping)
  - poster.png                 (still frame, used as the video poster)
  - AIMS-OD-Architecture.pptx  (16:9 deck: title, autoplay+loop video, GIF slide)

Run after export/record.mjs:  python export/build.py
"""
from __future__ import annotations
import glob, os
import imageio.v2 as imageio
from PIL import Image
from pptx import Presentation
from pptx.util import Emu, Pt
from pptx.dml.color import RGBColor
from pptx.oxml.ns import qn
from pptx.oxml import parse_xml

HERE = os.path.dirname(os.path.abspath(__file__))
FRAMES = sorted(glob.glob(os.path.join(HERE, "frames", "f*.jpg")))
assert FRAMES, "no frames found - run export/record.mjs first"
FPS = 20

MP4 = os.path.join(HERE, "aims-od-architecture.mp4")
GIF = os.path.join(HERE, "aims-od-architecture.gif")
POSTER = os.path.join(HERE, "poster.png")
PPTX = os.path.join(HERE, "AIMS-OD-Architecture.pptx")

# ── 1. MP4 (full animation) ────────────────────────────────────────────────
with imageio.get_writer(MP4, fps=FPS, codec="libx264", quality=8,
                        macro_block_size=8, ffmpeg_params=["-pix_fmt", "yuv420p"]) as w:
    for f in FRAMES:
        w.append_data(imageio.imread(f))
print(f"MP4  : {len(FRAMES)} frames -> {os.path.basename(MP4)}")

# ── 2. GIF (lighter; first ~18s, 10fps, downscaled) ─────────────────────────
gif_frames = FRAMES[: FPS * 18 : 2]            # 10 fps
imgs = [Image.open(f).convert("RGB").resize((854, 480), Image.LANCZOS) for f in gif_frames]
pal = [im.convert("P", palette=Image.ADAPTIVE, colors=128) for im in imgs]
pal[0].save(GIF, save_all=True, append_images=pal[1:], loop=0,
            duration=int(1000 / (FPS / 2)), optimize=True, disposal=2)
print(f"GIF  : {len(pal)} frames -> {os.path.basename(GIF)}")

# ── 3. Poster (a frame mid-prediction) ──────────────────────────────────────
Image.open(FRAMES[len(FRAMES) // 4]).convert("RGB").save(POSTER)

# ── 4. PPTX (16:9) ──────────────────────────────────────────────────────────
prs = Presentation()
prs.slide_width = Emu(12192000)   # 13.333 in
prs.slide_height = Emu(6858000)   # 7.5 in
W, H = prs.slide_width, prs.slide_height
blank = prs.slide_layouts[6]
PAPER = RGBColor(0xFA, 0xFA, 0xFF)
INK = RGBColor(0x14, 0x11, 0x2B)
PURPLE = RGBColor(0xA2, 0x4F, 0xD6)

def fill(slide, color):
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = color

# Slide 1 — title
s1 = prs.slides.add_slide(blank); fill(s1, PAPER)
tb = s1.shapes.add_textbox(Emu(900000), Emu(2500000), W - Emu(1800000), Emu(2000000))
tf = tb.text_frame; tf.word_wrap = True
p = tf.paragraphs[0]; r = p.add_run(); r.text = "AIMS-OD"
r.font.size = Pt(60); r.font.bold = True; r.font.color.rgb = INK; r.font.name = "Georgia"
r2 = p.add_run(); r2.text = "  ·  Arquitectura"; r2.font.size = Pt(60); r2.font.color.rgb = PURPLE; r2.font.name = "Georgia"
p2 = tf.add_paragraph(); r3 = p2.add_run()
r3.text = "El recorregut d'una predicció — del centre de salut al Consorci"
r3.font.size = Pt(22); r3.font.color.rgb = RGBColor(0x6E, 0x69, 0x82)

# Slide 2 — autoplay + loop video, full bleed
s2 = prs.slides.add_slide(blank); fill(s2, RGBColor(0x0C, 0x0B, 0x14))
movie = s2.shapes.add_movie(MP4, 0, 0, W, H, poster_frame_image=POSTER, mime_type="video/mp4")

def set_autoplay_loop(slide, movie_shape):
    """Inject a timing tree so the video auto-starts and loops on the slide."""
    spid = movie_shape.shape_id
    timing_xml = (
        '<p:timing xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main">'
        '<p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot">'
        '<p:childTnLst><p:seq concurrent="1" nextAc="seek">'
        '<p:cTn id="2" dur="indefinite" nodeType="mainSeq"><p:childTnLst>'
        '<p:par><p:cTn id="3" fill="hold"><p:stCondLst><p:cond delay="indefinite"/></p:stCondLst>'
        '<p:childTnLst><p:par><p:cTn id="4" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst>'
        '<p:childTnLst>'
        f'<p:cMediaNode vol="80000" loop="1"><p:cTn id="5" fill="hold" display="0" nodeType="withEffect">'
        '<p:stCondLst><p:cond delay="0"/></p:stCondLst></p:cTn>'
        f'<p:tgtEl><p:spTgt spid="{spid}"/></p:tgtEl></p:cMediaNode>'
        '</p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par>'
        '</p:childTnLst></p:cTn>'
        '<p:prevCondLst><p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:prevCondLst>'
        '<p:nextCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst>'
        '</p:seq></p:childTnLst></p:cTn></p:par></p:tnLst></p:timing>'
    )
    slide.element.append(parse_xml(timing_xml))

set_autoplay_loop(s2, movie)

# Slide 3 — GIF fallback (animates in PowerPoint 2019/365 during slideshow)
s3 = prs.slides.add_slide(blank); fill(s3, PAPER)
gw = W; gh = Emu(int(W * 480 / 854))
s3.shapes.add_picture(GIF, 0, Emu(int((H - gh) / 2)), gw, gh)

prs.save(PPTX)
print(f"PPTX : {os.path.basename(PPTX)}  (slides: title / video autoplay+loop / GIF)")
for p in (MP4, GIF, PPTX):
    print(f"       {os.path.basename(p):32} {os.path.getsize(p)/1e6:6.2f} MB")
