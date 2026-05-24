## CHUNK Research Notes — `sources/gaming/vkd3d-proton/docs/workgraphs/donut-nv-compute.png` (partial binary view)

### Purpose (from chunk evidence)
- This file is a PNG image asset used under `docs/workgraphs/`, so it is likely documentation/diagram content for the “workgraphs” docs.
- The chunk is binary image data, not executable/source logic.

### Important symbols / configuration seen
- PNG signature present (`\x89PNG\r\n\x1a\n`).
- `IHDR` chunk present with:
  - 8-bit depth
  - color type `6` (RGBA)
  - large raster dimensions (exact width/height bytes are visible but not fully human-readable in this excerpt).
- `sBIT` chunk present (`08 08 08 08`) indicating significant bits per channel.
- `tEXt` metadata includes `Software=gnome-screenshot`, suggesting screenshot-originated asset.
- `IDAT` chunk contains compressed pixel payload (bulk of this chunk).

### Dependencies
- Any PNG-capable renderer/decoder (browsers, markdown viewers, doc pipelines).
- No code/runtime dependency beyond static asset loading.

### Integration role
- Acts as a static visual in documentation.
- Likely referenced by markdown/reStructuredText pages in the same docs tree to explain or illustrate a workgraph/NV-compute concept.

### Risks / maintenance concerns
- Binary diffs are opaque in code review; visual changes are hard to audit without opening the image.
- Screenshot-originated assets can be noisy/large and not easily editable compared to vector sources.
- If docs don’t provide alt text/caption context, accessibility and maintainability suffer.

### Study notes / next checks
- Confirm exact dimensions and compression/metadata with `pngcheck -v` or `file`.
- Locate where this image is referenced in docs (`rg "donut-nv-compute.png"`).
- If frequent updates are expected, consider keeping an editable source artifact (e.g., SVG/source project) alongside PNG export.
