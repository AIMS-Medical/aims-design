# aims-design

Design artifacts for the **AIMS-OD** systematic-screening platform (dysphagia
risk prediction) — presentation slides, architecture diagrams and other visual
collateral, kept separate from the application code repositories.

These are self-contained HTML/CSS/JS pages built to AIMS brand guidelines
(blue `#0080f0`, purple `#a24fd6`/`#b060e0`, navy `#27345a`; Source Serif 4 /
Source Sans 3 / JetBrains Mono). No build step or dependencies — open the
`index.html` of any design directly in a browser.

## Designs

| Design | Path | Description |
|--------|------|-------------|
| AIMS-OD Architecture | [`aims-od-architecture/`](aims-od-architecture/index.html) | Animated 16:9 slide of a prediction's journey — from the health centre, over HTTPS, to the CSdM prediction service and back to the risk visualization. |
| AIMS-OD Development workflow | [`aims-od-workflow/`](aims-od-workflow/index.html) | Click-driven 16:9 slide stepping through the development workflow (feature selection &amp; model training). Back / Next controls let a presenter walk through phase by phase. |

## Product concepts

| Concept | Path | Description |
|---------|------|-------------|
| ReDecora (home decoration app) | [`home-decor-app/PLAN.md`](home-decor-app/PLAN.md) | MVP plan and full roadmap for a home-decoration assistant: upload photos/video of a room, virtual reconstruction, and AI suggestions built around the user's existing furniture and personal taste. |

## Provenance

The AIMS-OD architecture slide was mocked up in [Claude Design](https://claude.ai/design)
and exported as a handoff bundle (`aims-pipeline`). This repo holds the
implemented, browser-ready version with the design-tool scaffolding removed.
