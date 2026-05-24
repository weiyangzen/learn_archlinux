# Research: sources/gaming/vkd3d-proton/docs/workgraphs/simple-classify-rgp-1.PNG

Source group: `group-018316-9d4e7f89b27d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/vkd3d-proton/docs/workgraphs/rx7600-raster-wg.png`
- **Purpose**: Likely a documentation screenshot/plot for RX7600 raster workgraph behavior/perf in `vkd3d-proton` docs.
- **Important symbols/configuration**: PNG signature present; `IHDR` indicates RGBA (`color type 6`, `bit depth 8`) with dimensions readable as about **1860×1147**; includes `tEXt Software=gnome-screenshot`, suggesting a desktop capture workflow.
- **Dependencies**: Consumed by markdown/doc tooling that embeds PNG assets; requires standard PNG-capable renderers in GitHub/docs site.
- **Integration role**: Serves as visual evidence in `docs/workgraphs` where textual analysis likely references this specific GPU/workload scenario.
- **Risks**: Binary-only diffs (hard to review), repo bloat from large image payloads, and no embedded semantic metadata about test conditions.
- **Study notes**: The raw dump does not expose visual semantics; to extract insight, open the image and add companion textual notes (driver version, capture tool, scene/workload, key chart callouts).

### FILE: `sources/gaming/vkd3d-proton/docs/workgraphs/simple-classify-rgp-1.PNG`
- **Purpose**: Likely an RGP capture screenshot for a “simple classify” workgraph case.
- **Important symbols/configuration**: PNG signature present; `IHDR` shows RGBA (`color type 6`, `bit depth 8`) and width readable as about **1891 px** (height is not reliably recoverable from this mojibake dump); includes `sRGB`, `gAMA`, and `pHYs` chunks, so color/profile and pixel density metadata are present.
- **Dependencies**: Same doc-image pipeline dependency as above; requires PNG rendering in markdown/doc host.
- **Integration role**: Visual artifact paired with workgraph performance/debug narrative in the same `docs/workgraphs` set.
- **Risks**: Uppercase `.PNG` naming can create case-sensitivity inconsistencies; binary blob reviewability and storage growth remain concerns.
- **Study notes**: Add a neighboring text summary for this capture (what timeline/queue/counters are shown, expected anomalies, and why this frame matters) to make future reviews possible without opening the image.

