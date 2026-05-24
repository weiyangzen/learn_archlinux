## CHUNK Notes — `sources/gaming/vkd3d-proton/docs/workgraphs/donut-rx7600-wg.PNG` (bytes 786432–1048576)

- **Purpose**
  - This chunk is part of a PNG image asset used in `docs/workgraphs/`.
  - From filename, it is likely a documentation figure for RX 7600 workgraph profiling/visualization (“donut” chart).

- **What is observable in this chunk**
  - The fragment contains PNG compressed image payload (`IDAT` stream is visible).
  - Data is binary/deflate content; no reliable human-readable semantic content is extractable from this slice alone.
  - Core structural chunks like `IHDR` and file signature are not present here (expected in earlier bytes), so image dimensions/color mode cannot be confirmed from this fragment.

- **Important symbols/configuration**
  - `IDAT`: confirms this is image pixel-compressed data region.
  - No trustworthy metadata/config chunks (`tEXt`, `iTXt`, `pHYs`, etc.) are identifiable in this partial segment.

- **Dependencies**
  - Standard PNG decoders (browser/image libraries) are required; no code-level dependency is implied by this chunk itself.
  - Integration depends on whatever doc file references this PNG path.

- **Integration role**
  - Serves as a static doc artifact (likely embedded in markdown/html under `docs/workgraphs`).
  - Not executable logic; impacts documentation clarity, not runtime behavior.

- **Risks**
  - Binary asset corruption anywhere in PNG stream (including this region) can make the image fail to decode.
  - Large binary files can increase repo size and make diffs/reviews noisy.
  - If referenced path changes without updating docs, broken image links occur.

- **Study notes / next verification steps**
  - Confirm full PNG integrity with `pngcheck`/`file` on the complete asset.
  - Find all references with `rg "donut-rx7600-wg.PNG"`.
  - If needed, inspect metadata via `exiftool` and dimensions via `identify`/`python PIL` on the full file.
