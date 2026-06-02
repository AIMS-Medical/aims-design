"""Build a static PPTX (no video, no GIF) from the phase snapshots.

Run after export/snapshot.mjs:  python export/build_static.py
Output: export/AIMS-OD-Architecture-static.pptx — 16:9, one full-bleed slide per phase.
"""
from __future__ import annotations
import glob, os
from pptx import Presentation
from pptx.util import Emu, Pt
from pptx.dml.color import RGBColor

HERE = os.path.dirname(os.path.abspath(__file__))
SNAPS = sorted(glob.glob(os.path.join(HERE, "snap-*.png")))
assert SNAPS, "no snapshots found - run export/snapshot.mjs first"
OUT = os.path.join(HERE, "AIMS-OD-Architecture-static.pptx")

prs = Presentation()
prs.slide_width = Emu(12192000)   # 13.333"
prs.slide_height = Emu(6858000)   # 7.5"
W, H = prs.slide_width, prs.slide_height
blank = prs.slide_layouts[6]
PAPER = RGBColor(0xFA, 0xFA, 0xFF)
INK = RGBColor(0x14, 0x11, 0x2B)
PURPLE = RGBColor(0xA2, 0x4F, 0xD6)
STONE = RGBColor(0x6E, 0x69, 0x82)

def fill(slide, color):
    slide.background.fill.solid(); slide.background.fill.fore_color.rgb = color

# Slide 1 — title
s = prs.slides.add_slide(blank); fill(s, PAPER)
tb = s.shapes.add_textbox(Emu(900000), Emu(2500000), W - Emu(1800000), Emu(2000000))
tf = tb.text_frame; tf.word_wrap = True
p = tf.paragraphs[0]
r = p.add_run(); r.text = "AIMS-OD";          r.font.size = Pt(60); r.font.bold = True; r.font.color.rgb = INK; r.font.name = "Georgia"
r2 = p.add_run(); r2.text = "  ·  Architecture"; r2.font.size = Pt(60); r2.font.color.rgb = PURPLE; r2.font.name = "Georgia"
p2 = tf.add_paragraph(); r3 = p2.add_run()
r3.text = "A prediction's journey — from the health centre to the Consortium"
r3.font.size = Pt(22); r3.font.color.rgb = STONE

# One full-bleed slide per phase snapshot
for snap in SNAPS:
    s = prs.slides.add_slide(blank); fill(s, PAPER)
    s.shapes.add_picture(snap, 0, 0, W, H)

prs.save(OUT)
print(f"PPTX : {os.path.basename(OUT)}")
print(f"       {len(prs.slides)} slides ({len(SNAPS)} phases + title)")
print(f"       {os.path.getsize(OUT) / 1e6:.2f} MB")
