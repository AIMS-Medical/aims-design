"""Build a pre-configured Web Viewer PPTX for the AIMS-OD Workflow page.

Run after export/snapshot_workflow.mjs:  python export/build_webviewer_workflow.py
Output: export/AIMS-OD-Workflow-live.pptx

Deck structure:
  1. Title
  2. LIVE — Microsoft Web Viewer add-in (URL baked in) + fallback button
     that opens the page in the default browser if the add-in isn't approved.
  3..N. Static phase snapshots captured by clicking through Back / Next.
"""
from __future__ import annotations
import glob, os, uuid, shutil, zipfile, re
from pptx import Presentation
from pptx.util import Emu, Pt, Inches
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE

URL = "https://aims-medical.github.io/aims-design/aims-od-workflow/"
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "AIMS-OD-Workflow-live.pptx")
SNAPS = sorted(glob.glob(os.path.join(HERE, "wf-snap-*.png")))
assert SNAPS, "no workflow snapshots found - run export/snapshot_workflow.mjs first"

PAPER = RGBColor(0xFA, 0xFA, 0xFF)
INK   = RGBColor(0x14, 0x11, 0x2B)
BLUE  = RGBColor(0x00, 0x80, 0xF0)
PURPLE= RGBColor(0xA2, 0x4F, 0xD6)
STONE = RGBColor(0x6E, 0x69, 0x82)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)

prs = Presentation()
prs.slide_width  = Emu(12192000)
prs.slide_height = Emu(6858000)
W, H = prs.slide_width, prs.slide_height
blank = prs.slide_layouts[6]

def fill(slide, color):
    slide.background.fill.solid(); slide.background.fill.fore_color.rgb = color

# Slide 1 — title
s = prs.slides.add_slide(blank); fill(s, PAPER)
tb = s.shapes.add_textbox(Emu(900000), Emu(2400000), W - Emu(1800000), Emu(2200000))
tf = tb.text_frame; tf.word_wrap = True
p = tf.paragraphs[0]
r  = p.add_run(); r.text = "AIMS-OD";          r.font.size = Pt(60); r.font.bold = True; r.font.color.rgb = INK;    r.font.name = "Georgia"
r2 = p.add_run(); r2.text = "  ·  Development workflow"; r2.font.size = Pt(60);                    r2.font.color.rgb = PURPLE; r2.font.name = "Georgia"
p2 = tf.add_paragraph(); r3 = p2.add_run()
r3.text = "Feature selection & model training — step by step"
r3.font.size = Pt(22); r3.font.color.rgb = STONE

# Slide 2 — LIVE
s_live = prs.slides.add_slide(blank); fill(s_live, PAPER)
hd = s_live.shapes.add_textbox(Emu(600000), Emu(300000), W - Emu(1200000), Emu(500000))
hr = hd.text_frame.paragraphs[0].add_run()
hr.text = "Live walkthrough (use Back / Next inside the embed)"
hr.font.size = Pt(26); hr.font.bold = True; hr.font.color.rgb = INK; hr.font.name = "Georgia"

BTN_W, BTN_H = Inches(5.4), Inches(1.0)
btn_left = Emu(int((W - BTN_W) / 2))
btn_top  = Emu(int(H - Inches(1.6)))
btn = s_live.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, btn_left, btn_top, BTN_W, BTN_H)
btn.fill.solid(); btn.fill.fore_color.rgb = BLUE
btn.line.color.rgb = BLUE
btn.shadow.inherit = False
btn.text_frame.margin_top = Emu(0); btn.text_frame.margin_bottom = Emu(0)
btn_p = btn.text_frame.paragraphs[0]; btn_p.alignment = 2
btn_r = btn_p.add_run(); btn_r.text = "▶ Open live walkthrough in browser"
btn_r.font.size = Pt(20); btn_r.font.bold = True; btn_r.font.color.rgb = WHITE
btn.click_action.hyperlink.address = URL

note_top = Emu(int(H - Inches(0.5)))
nb = s_live.shapes.add_textbox(Emu(600000), note_top, W - Emu(1200000), Inches(0.4))
nr = nb.text_frame.paragraphs[0].add_run()
nr.text = URL
nr.font.size = Pt(11); nr.font.color.rgb = STONE; nr.font.name = "Consolas"
nb.text_frame.paragraphs[0].alignment = 2

# Slides 3..N — static phase snapshots
for snap in SNAPS:
    s = prs.slides.add_slide(blank); fill(s, PAPER)
    s.shapes.add_picture(snap, 0, 0, W, H)

prs.save(OUT)

# Inject Microsoft Web Viewer add-in into slide 2 ──────────────────────────
WE_GUID = "{" + str(uuid.uuid4()).upper() + "}"
WEBEXT_XML = f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<we:webextension xmlns:we="http://schemas.microsoft.com/office/webextensions/webextension/2010/11" id="{WE_GUID}">
  <we:reference id="WA104295828" version="1.2.0.0" store="en-US" storeType="OMEX"/>
  <we:alternateReferences>
    <we:reference id="WA104295828" version="1.2.0.0" store="en-US" storeType="OMEX"/>
  </we:alternateReferences>
  <we:properties>
    <we:property name="cdnURL" value="{URL}"/>
  </we:properties>
  <we:bindings/>
  <we:snapshot xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"/>
</we:webextension>
"""

FRAME_LEFT  = Emu(int((W - Inches(11)) / 2))
FRAME_TOP   = Emu(int(Inches(1.0)))
FRAME_W, FRAME_H = Inches(11), Inches(5.3)

with zipfile.ZipFile(OUT, 'r') as zin:
    items = {n: zin.read(n) for n in zin.namelist()}

ct = items['[Content_Types].xml'].decode('utf-8')
override = '<Override PartName="/ppt/webExtensions/webExtension1.xml" ContentType="application/vnd.ms-office.webextension+xml"/>'
if 'webextension+xml' not in ct:
    ct = ct.replace('</Types>', override + '</Types>')
    items['[Content_Types].xml'] = ct.encode('utf-8')

items['ppt/webExtensions/webExtension1.xml'] = WEBEXT_XML.encode('utf-8')

rels_path = 'ppt/slides/_rels/slide2.xml.rels'
rels = items[rels_path].decode('utf-8')
used = [int(m.group(1)) for m in re.finditer(r'Id="rId(\d+)"', rels)]
new_rid = f"rId{max(used) + 1 if used else 1}"
new_rel = (
    f'<Relationship Id="{new_rid}" '
    f'Type="http://schemas.microsoft.com/office/2014/relationships/webextension" '
    f'Target="../webExtensions/webExtension1.xml"/>'
)
rels = rels.replace('</Relationships>', new_rel + '</Relationships>')
items[rels_path] = rels.encode('utf-8')

slide2_path = 'ppt/slides/slide2.xml'
slide2 = items[slide2_path].decode('utf-8')

def ensure_ns(xml: str, prefix: str, uri: str) -> str:
    if f'xmlns:{prefix}=' in xml: return xml
    return re.sub(r'(<p:sld\b[^>]*)', lambda m: m.group(1) + f' xmlns:{prefix}="{uri}"', xml, count=1)

slide2 = ensure_ns(slide2, 'mc', 'http://schemas.openxmlformats.org/markup-compatibility/2006')
slide2 = ensure_ns(slide2, 'we', 'http://schemas.microsoft.com/office/webextensions/webextension/2010/11')
if 'mc:Ignorable=' in slide2:
    slide2 = re.sub(r'mc:Ignorable="([^"]*)"', lambda m: f'mc:Ignorable="{(m.group(1) + " we").strip()}"' if 'we' not in m.group(1) else m.group(0), slide2, count=1)
else:
    slide2 = re.sub(r'(<p:sld\b[^>]*)', lambda m: m.group(1) + ' mc:Ignorable="we"', slide2, count=1)

graphic_frame = f"""<p:graphicFrame>
  <p:nvGraphicFramePr>
    <p:cNvPr id="100" name="Live walkthrough"/>
    <p:cNvGraphicFramePr><a:graphicFrameLocks xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" noChangeAspect="1"/></p:cNvGraphicFramePr>
    <p:nvPr/>
  </p:nvGraphicFramePr>
  <p:xfrm>
    <a:off xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" x="{FRAME_LEFT.emu}" y="{FRAME_TOP.emu}"/>
    <a:ext xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" cx="{FRAME_W.emu}" cy="{FRAME_H.emu}"/>
  </p:xfrm>
  <a:graphic xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main">
    <a:graphicData uri="http://schemas.microsoft.com/office/webextensions/webextension/2010/11">
      <we:webextensionref xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" r:id="{new_rid}"/>
    </a:graphicData>
  </a:graphic>
</p:graphicFrame>"""

slide2 = slide2.replace('</p:spTree>', graphic_frame + '</p:spTree>', 1)
items[slide2_path] = slide2.encode('utf-8')

tmp = OUT + ".tmp"
with zipfile.ZipFile(tmp, 'w', zipfile.ZIP_DEFLATED) as zout:
    for n, data in items.items():
        zout.writestr(n, data)
shutil.move(tmp, OUT)

print(f"PPTX : {os.path.basename(OUT)}")
print(f"       {2 + len(SNAPS)} slides (title + LIVE + {len(SNAPS)} static)")
print(f"       Web Viewer URL baked in: {URL}")
print(f"       {os.path.getsize(OUT)/1e6:.2f} MB")
