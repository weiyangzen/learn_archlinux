## `sources/multimedia/gstreamer/subprojects/gst-docs/images/diagrams-general.svg` (chunk `00002/00003`)

### Purpose
This chunk is a mid-file slice of a large Inkscape-authored SVG that stores multiple GStreamer documentation diagrams in one canvas, including:
- A basic “hello world” pipeline (`file-source -> ogg-demuxer -> vorbis-decoder -> converter -> audio-output`).
- A richer simple-player pipeline with split audio/video branches (`src_01`, `src_02`, `vorbis-decoder`, `theora-decoder`, `audio-sink`, `video-sink`).
- A higher-level “gstreamer overview” panel with app categories and tooling labels.

### Important symbols/configuration
- Structural groups: `g4840`, `g5800`, `g6012`, `g6162`, `g7625`, `g7012`, `g7032`, `g7053`, `g7082`, `g9665`, `g10276`, `g12033`.
- Pipeline block primitives: many `rect*` + `text*` pairs for element boxes and pad labels (`src`, `sink`, `src_01`, `src_02`).
- Dataflow arrows: `path*` with `marker-end:url(#Arrow2Mendq)`.
- Extensive gradient/stroke styling references: `url(#linearGradient...)`, `url(#radialGradient...)`.
- Reuse/composition: `<use xlink:href="#...">` in `g12033` to build a scaled composite overview from previously defined nodes.
- Inkscape/Sodipodi metadata present throughout (`inkscape:*`, `sodipodi:*`), including export targets like `simple-player.png`, `hello-world.png`, `gstreamer-overview.png`.

### Dependencies
- Depends on SVG `<defs>` entries (gradients, markers) not shown in this chunk; IDs must remain valid.
- Depends on Inkscape/Sodipodi namespace semantics for round-tripping edits.
- Uses `xlink:href` references to existing IDs; ref integrity is required.
- Documentation toolchain dependency: this asset is intended for gst-docs/manual rendering/export, not runtime code execution.

### Integration role
- Acts as a source-of-truth artwork file for generated manual images.
- Encodes conceptual GStreamer architecture (elements, pads, branching) used in teaching docs.
- Provides reusable visual vocabulary (icons, block styles, arrows) shared across multiple exported diagrams.

### Risks
- High fragility of ID-based references; deleting/renaming upstream IDs or defs can silently break rendering.
- Very dense manual XML with absolute coordinates and repeated style literals increases maintenance cost and merge conflict risk.
- Legacy export-path metadata points to historical local paths (`/home/luc/...`), which can confuse maintainers.
- Possible terminology drift across labels (`audio-output` vs `audio-sink`) if docs and diagrams evolve separately.

### Study notes
- Treat this as an authored design artifact, not hand-maintained code.
- For edits, prefer Inkscape and then review XML diff for unintended ID/style churn.
- When auditing flow semantics, follow `src/sink` labels and arrow `path` segments before trusting decorative grouping.
- Because this is chunked input, gradient/marker definitions and final closing structure may be outside this slice.
