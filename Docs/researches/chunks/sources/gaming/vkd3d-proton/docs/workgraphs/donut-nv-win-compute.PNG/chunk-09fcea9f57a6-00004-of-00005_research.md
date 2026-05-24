### CHUNK Notes — `sources/gaming/vkd3d-proton/docs/workgraphs/donut-nv-win-compute.PNG` (bytes `786432-1048576`)

- **Purpose**
  - Binary payload from a PNG documentation asset.
  - From path/filename (inference): likely a screenshot or benchmark image for `vkd3d-proton` workgraphs, specifically a “donut” case on NVIDIA/Windows/compute.

- **Important symbols / configuration**
  - The chunk contains PNG compressed image stream data (`IDAT` region is visible).
  - No readable app-level symbols, constants, or config keys appear in this slice.
  - Header/metadata chunks (`IHDR`, textual metadata) are not visible in this byte window.

- **Dependencies**
  - Depends on PNG decoding support in documentation renderers/browsers.
  - Likely referenced by Markdown/docs files in the `docs/workgraphs/` tree.

- **Integration role**
  - Non-code artifact used to communicate results/visual state in docs.
  - Helps validate or explain a workflow externally; not part of runtime logic.

- **Risks**
  - Binary corruption risk is hard to review manually in diffs.
  - Large binary assets can bloat repo history and complicate code review.
  - If the image link/path changes, docs can silently break.

- **Study notes**
  - This slice is not semantically interpretable as text; full-file tools are required (`pngcheck`, `file`, `identify`, OCR on decoded image).
  - To connect this asset to behavior, locate inbound references from docs and nearby benchmark/result narratives.
