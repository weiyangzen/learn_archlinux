### Chunk Research Notes — `sources/gaming/vkd3d-proton/docs/workgraphs/donut-nv-win-compute.PNG` (bytes `0-262144`)

- **Purpose**
  - This chunk is a binary PNG asset, not source code.
  - Based on path/name, it is likely a documentation image for a workgraphs scenario (`donut-nv-win-compute`) in `vkd3d-proton`.

- **Important symbols / configuration (from PNG structure visible in chunk)**
  - PNG signature present (`\x89PNG...`).
  - `IHDR` present with likely geometry around `1920x1112` (from `0x0780 x 0x0458`), `bit depth = 8`, `color type = 6` (RGBA truecolor + alpha).
  - Ancillary chunks visible: `sRGB`, `gAMA`, `pHYs`.
  - `pHYs` appears to use equal X/Y density with unit `1` (meters), likely `3779 px/m` (~96 DPI).
  - Large `IDAT` payload dominates chunk (compressed image data).

- **Dependencies**
  - Depends on any renderer/viewer that supports standard PNG decoding.
  - No runtime code dependency implied; this is a docs/media artifact.

- **Integration role**
  - Acts as a static documentation/supporting visual.
  - Expected to be referenced by nearby docs (likely markdown/rst in `docs/workgraphs`).

- **Risks / maintenance concerns**
  - Binary asset: poor diffability in code review.
  - Potential repo bloat if many similar high-resolution PNGs accumulate.
  - Any accidental recompression/edit can create large noisy diffs.

- **Study notes / follow-up**
  - To understand semantic content, open the image directly; compressed `IDAT` bytes are not human-interpretable in chunk form.
  - Confirm exact dimensions/metadata with `file` or `identify` if needed.
  - Trace inbound references with `rg "donut-nv-win-compute.PNG" docs/` to map where this visual is used.
