# AIMS-OD Architecture

A single 16:9 (1920×1080) animated slide — *"El recorregut d'una predicció — del
centre de salut al Consorci"* — depicting how a prediction flows through the
AIMS-OD platform. Designed for screen and PPT export. Labels are in Catalan, as
in the source.

Open [`index.html`](index.html) in any modern browser; the slide auto-scales to
the viewport.

## What it shows

- **Left — Health center (Centre de salut):** originates the patient consultation
  and renders the risk to the clinician via the *Visualització del risc* monitor.
- **Center — Transit:** the `{ } JSON` **Prediction request** (blue) and
  **Prediction** response (purple) lanes, crossing a secure **HTTPS / TLS** channel.
- **Right — Prediction (CSdM cloud):** the Consorci Sanitari del Maresme prediction
  server running three steps — *Access control → Data processing → Risk prediction* —
  fed by a model trained on the **CSdM database** (CEIm 40/17).

## Animation

On load the sequence runs and loops:

1. **Model deploy** — a navy *"Model ML"* token rises from the Training database,
   through the MODEL arrow, into the **prediction shield**.
2. **Consultation** — a blue packet leaves the centre, rides the full request lane
   into Prediction, and **parks on the (glowing) prediction shield** while the three
   steps light up in turn. The consultation never enters the Training area.
3. **Return** — once the risk is computed, the packet returns along the purple
   response lane to the centre and drops onto the visualization, revealing the
   result: **No** (sense risc), **Sí** (pacient en risc) or **Unknown** (dades
   insuficients). The loop cycles through all three.

### Visual aids

- **Drawn round-trip path** — faint dotted connectors fill the gaps between the
  bold request/response lines (centre→request, request→server, server→response,
  response→centre→monitor), so the packet's whole journey reads as one marked path.
- **Animated flow lines** — while the packet rides a lane, the line's dots flow in
  the direction of travel, so the line itself animates as the packet passes along its
  full length. The packet and the deployed model both target the **prediction shield**
  (the purple lock at the base of the server icon).
- **Result on the monitor** — the Sí / No / Unknown verdict is echoed directly on the
  visualization monitor screen, in addition to the side badge.
- **Phase stepper** — the top-right pill shows a 5-step indicator
  (Desplegament → Petició → Predicció → Resposta → Resultat) that lights the current
  phase, so a static export still tells the story.

The pill control (top-right) pauses/resumes (`⏸ / ▶`) and replays (`↺`).

## PowerPoint export (keeping the animation)

See [`../export/`](../export/README.md) for three ready routes: an embedded
**autoplay+loop MP4** in `AIMS-OD-Architecture.pptx` (recommended), a **live
Web Viewer** embed, or an **animated GIF**. The MP4/GIF/PPTX are generated from
a screen recording of this page via `export/record.mjs` + `export/build.py`
(no system installs — bundled ffmpeg + headless Chrome).
