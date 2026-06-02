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

1. **Model deploy** — a navy *"Model ML"* token rises from the Training database
   into the Prediction server.
2. **Consultation** — a blue packet leaves the centre, rides the request lane into
   Prediction, and **parks on the (glowing) server** while the three steps light up
   in turn. The consultation never enters the Training area.
3. **Return** — once the risk is computed, the packet returns along the purple
   response lane to the centre and drops onto the visualization, revealing the
   result: **No** (sense risc), **Sí** (pacient en risc) or **Unknown** (dades
   insuficients). The loop cycles through all three.

The pill control (top-right) pauses/resumes (`⏸ / ▶`) and replays (`↺`).

> **PPT export note:** the animation captures as a single static frame. Freeze it
> on a finished state (e.g. result = *Sí*) before exporting.
