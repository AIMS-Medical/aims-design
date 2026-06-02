# Exporting the AIMS-OD slide to PowerPoint

## Static PPTX (recommended — no video, no GIF)

Captures the slide at 5 key animation moments and assembles a 16:9 deck
with one full-bleed slide per phase plus a title slide. No embedded
media, fully editable, plays everywhere.

```bash
python -m http.server 8099 --bind 127.0.0.1 &
node   export/snapshot.mjs                    # writes snap-1..5-*.png
python export/build_static.py                 # writes AIMS-OD-Architecture-static.pptx
```

The 5 phases captured: **Model deploy → Prediction request → Risk
prediction → Response → Result**. The stepper in the top-right tells
the reader which moment each slide is showing.

---

## Animated PPTX (optional — video or GIF)

PowerPoint can't run HTML/JS, so "keeping the animation" means one of three
routes. All three are set up here; pick what fits.

The reproducible pipeline (no system installs — uses the bundled `imageio-ffmpeg`
and Chrome over CDP):

```bash
# from the repo root, with the slide served locally:
python -m http.server 8099 --bind 127.0.0.1 &        # 1. serve the slide
node   export/record.mjs http://127.0.0.1:8099/aims-od-architecture/index.html 40 20   # 2. record 40s @ 20fps
python export/build.py                                # 3. build mp4 + gif + pptx
```

Outputs (under `export/`, git-ignored — regenerate anytime):
`aims-od-architecture.mp4`, `aims-od-architecture.gif`, `poster.png`,
`AIMS-OD-Architecture.pptx`.

---

## Option 1 — MP4 embedded in the .pptx  *(recommended)*

`AIMS-OD-Architecture.pptx` already contains it: **slide 2** is the full
animation as an embedded H.264 video (1280×720, yuv420p — plays everywhere),
set to **autoplay + loop**. Fully portable: no internet, no add-ins.

If your PowerPoint build doesn't honour the embedded autoplay/loop, it's two
clicks: select the video → **Playback** tab → **Start: Automatically** and tick
**Loop until Stopped**.

To embed the MP4 in a different deck: *Insert → Video → This Device →*
`aims-od-architecture.mp4`, then set the same Playback options.

## Option 2 — Live page via the "Web Viewer" add-in

Real, **interactive** animation (pause/replay buttons work) running live inside
the slide. Needs internet at presentation time and a one-time add-in install.

1. Host the slide at an **https** URL — e.g. GitHub Pages for this repo, or any
   static host. (Plain `python -m http.server` is http/localhost only, so it
   works for *your* machine but not for sharing.)
2. In PowerPoint: *Insert → Get Add-ins →* search **"Web Viewer"** (Microsoft) →
   **Add**.
3. Insert the Web Viewer, paste the slide's https URL (omit the `https://`
   prefix if the add-in asks for the host+path), and **Preview**.
4. During *Slide Show* the page renders live, animation and all.

## Option 3 — Animated GIF

`aims-od-architecture.gif` (854×480, looping). Drag it onto any slide, or use
*Insert → Pictures*. It animates during *Slide Show* in PowerPoint 2019/365.
Simplest and most compatible, but no controls and larger/lower-colour than the
MP4. Slide 3 of the generated `.pptx` already includes it.

---

### Notes

- Recording pulls the Google Fonts over the network, so keep internet on while
  running `record.mjs`. The script waits for `document.fonts.ready` before
  capturing so the first frames are styled.
- One full story (model deploy → request → predicció → response → **No / Sí /
  Unknown**, all three) is ~38 s; 40 s captures it with margin. Adjust the last
  two args of `record.mjs` (`<seconds> <fps>`) to taste.
- The MP4 includes the one-time model-deploy at the start; on loop it simply
  replays from there.
