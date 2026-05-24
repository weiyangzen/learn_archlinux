# Research: sources/gaming/vkd3d-proton/docs/workgraphs/donut-rx7600-compute-rgp.PNG

Source group: `group-018307-732e18e7e2c7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/vkd3d-proton/docs/workgraphs/donut-rx7600-compute-rgp.PNG`

- **Purpose**: Static RGP capture image for the RX 7600 “donut” benchmark on the **plain compute** path; used as visual evidence in the workgraphs performance discussion.
- **Important symbols/configuration**:
  - Filename tokens encode context: `donut` + `rx7600` + `compute` + `rgp`.
  - PNG metadata from `file`: `1891x963`, `8-bit RGBA`, non-interlaced.
  - Current repo size: `86677` bytes.
- **Dependencies**:
  - Referenced by Markdown embed in `docs/workgraphs.md` line `1307`.
  - Relies on docs renderer supporting local relative image paths (`workgraphs/...`).
- **Integration role**:
  - Paired directly with `donut-rx7600-wg-rgp.PNG` under section `#### RX 7600 (native, 24.9.1)` (`workgraphs.md` lines `1296-1307`).
  - Serves as comparison artifact supporting nearby claims:
    - “plain compute path is still significantly faster” (line `1298`)
    - “GPU is kept occupied with workgraphs … but still not enough” (lines `1303-1304`).
- **Risks**:
  - Binary artifact: hard to diff/review in PRs.
  - Performance evidence can become stale across driver/runtime updates.
  - Minimal alt label (`![donut]`) reduces discoverability/accessibility context.
- **Study notes**:
  - Analyze together with:
    - `donut-rx7600-compute.PNG` (line `1301`)
    - `donut-rx7600-wg-rgp.PNG` (line `1306`)
    - surrounding narrative in lines `1298-1304`.
  - The provided dump is compressed binary; visual timeline/counter details are not recoverable from text alone.

---

### FILE: `sources/gaming/vkd3d-proton/docs/workgraphs/donut-rx7600-wg-rgp.PNG`

- **Purpose**: Static RGP capture image for the RX 7600 “donut” benchmark on the **native workgraphs** path; intended for side-by-side profiler comparison vs compute.
- **Important symbols/configuration**:
  - Filename tokens encode context: `donut` + `rx7600` + `wg` + `rgp`.
  - PNG metadata from `file`: `1891x963`, `8-bit RGBA`, non-interlaced.
  - Current repo size: `117536` bytes.
- **Dependencies**:
  - Referenced by Markdown embed in `docs/workgraphs.md` line `1306`.
  - Coupled with the compute RGP image in the same section.
- **Integration role**:
  - First image in the RX7600 RGP pair (line `1306`), immediately followed by compute RGP (line `1307`).
  - Functions as profiler evidence for occupancy/throughput behavior discussed in lines `1303-1304`.
- **Risks**:
  - Same binary-review limitations as above.
  - Pair consistency risk (capture settings, zoom level, counters) is not machine-validated.
  - Naming is clear but mixed extension casing in folder (`.PNG` and `.png` elsewhere) can be maintenance-fragile across tooling pipelines.
- **Study notes**:
  - Compare this image against:
    - `donut-rx7600-wg.PNG` (line `1300`) for high-level timing
    - `donut-rx7600-compute-rgp.PNG` (line `1307`) for low-level profiler behavior.
  - For broader interpretation, cross-check adjacent sections:
    - NVIDIA pair (lines `1288-1294`)
    - RADV section starting line `1309`.

