# Research: sources/gaming/vkd3d-proton/docs/workgraphs/donut-radv-compute.png

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/vkd3d-proton/docs/workgraphs/donut-radv-compute.png`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/vkd3d-proton/docs/workgraphs/donut-radv-compute.png/chunk-001866ab7718-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/gaming/vkd3d-proton/docs/workgraphs/donut-radv-compute.png/chunk-001866ab7718-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/gaming/vkd3d-proton/docs/workgraphs/donut-radv-compute.png/chunk-001866ab7718-00003-of-00004_research.md` |
| 4 | 786432-800491 | `Docs/researches/chunks/sources/gaming/vkd3d-proton/docs/workgraphs/donut-radv-compute.png/chunk-001866ab7718-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-001866ab7718-00001-of-00004`

## CHUNK Research Notes — `sources/gaming/vkd3d-proton/docs/workgraphs/donut-radv-compute.png` (partial binary view)

### Purpose
- Binary documentation asset under `docs/workgraphs`.
- From filename (`donut-radv-compute.png`), likely an illustrative chart/screenshot for RADV compute workgraph behavior (inference from path/name, not decoded from IDAT content).

### Important symbols / configuration observed
- PNG signature present: `89 50 4E 47`.
- `IHDR`:
  - Width: `2042`
  - Height: `1239`
  - Bit depth: `8`
  - Color type: `6` (RGBA)
  - Interlace: `0` (non-interlaced)
- `sBIT` chunk present (`08 08 08 08`).
- `tEXt` metadata present:
  - Key: `Software`
  - Value: `gnome-screenshot`
- `IDAT` chunk starts in viewed range (compressed pixel stream; not human-readable in chunk text).

### Dependencies
- Runtime/docs consumers need standard PNG decoding (browser/image library support).
- No code/runtime linkage visible in chunk itself; integration depends on docs referencing this file path.

### Integration role
- Serves as static visual evidence/example in documentation.
- Likely referenced by Markdown or docs pages in the workgraphs section (needs repo-wide reference check).

### Risks / maintenance concerns
- Binary blob (~800 KB) is not diff-friendly and increases repo size/history weight.
- Visual semantics are opaque in code review without rendering.
- Accessibility risk if docs embedding lacks meaningful alt text.
- Provenance is manual screenshot-based (`gnome-screenshot`), so regeneration/reproducibility may be unclear.

### Study notes
- Verify where it is referenced: `rg "donut-radv-compute.png|workgraphs"`.
- Ensure docs alt text explains the chart insight, not just filename.
- Consider lossless optimization if size matters (`oxipng`/`pngcrush`) while preserving clarity.
- If this is performance evidence, pair image with source data or script to avoid “unverifiable screenshot” drift.

### Chunk 2: `chunk-001866ab7718-00002-of-00004`

## CHUNK Research Notes — `sources/gaming/vkd3d-proton/docs/workgraphs/donut-radv-compute.png` (bytes `262144-524288`)

- **Purpose (inferred from path/name):** Binary PNG image asset for `vkd3d-proton` docs, likely a “donut” visualization related to `radv` compute/workgraphs.  
- **What this chunk actually contains:** Mid-file compressed PNG payload (`IDAT` stream fragments and high-entropy binary). This is image data, not source code or human-readable config.
- **Important symbols/configuration visible in chunk:**
  - Repeated `IDAT` markers indicate PNG image data blocks.
  - No clear readable metadata/config keys (e.g., no obvious `tEXt`/`iTXt` strings in this slice).
  - Chunk starts/ends in raw compressed bytes, so header-level facts (dimensions/color type) are not recoverable from this partial segment alone.
- **Dependencies:**
  - PNG decoder/renderer (browser, image library, docs site generator).
  - Any docs page that references this filename.
- **Integration role:**
  - Documentation/static asset consumed by markdown or site templates under `docs/workgraphs`.
  - Not executable; contributes visual explanation only.
- **Risks:**
  - Binary merge/conflict risk in VCS.
  - Silent corruption risk if edited with non-binary-safe tooling.
  - Large asset size can affect repo size/build artifact weight.
- **Study notes / next checks:**
  - Inspect full file with `pngcheck`/`file`/`identify` to capture dimensions, bit depth, color model.
  - Search repo references to this exact filename to map where it is rendered.
  - If optimization is needed, test lossless compression (`oxipng`/`pngcrush`) and verify visual fidelity.

### Chunk 3: `chunk-001866ab7718-00003-of-00004`

### Chunk Research Notes — `sources/gaming/vkd3d-proton/docs/workgraphs/donut-radv-compute.png` (chunk `524288-786432`)

**Purpose**
- This is a documentation image asset used in the Workgraphs performance write-up.
- Referenced from `sources/gaming/vkd3d-proton/docs/workgraphs.md` around the Donut benchmark comparison section (`![donut](workgraphs/donut-radv-compute.png)`).
- It likely visualizes the **RADV compute-path** performance/capture for side-by-side comparison against workgraph variants.

**What this chunk contains**
- File is a PNG, RGBA, non-interlaced, `2042 x 1239`, total size `800,491` bytes.
- This byte range (524,288–786,432) is **middle/late compressed image payload**, not readable text/metadata.
- PNG structure in this file:
  - `IHDR` at offset 12
  - `tEXt` at 53
  - many `IDAT` chunks starting at 90
  - `IEND` at 800,483
- There are **98 `IDAT` chunks**; this chunk lies among those trailing `IDAT`s (binary zlib stream data).

**Important symbols/configuration (asset-level)**
- Path/name convention encodes context:
  - `donut` = test scene/sample
  - `radv` = Vulkan RADV driver context
  - `compute` = non-workgraph compute baseline
- PNG config:
  - Color model: 8-bit RGBA
  - Non-interlaced
  - Chunked compression (`IDAT` sequence)

**Dependencies**
- Consumed by Markdown renderer/toolchain (GitHub/docs site/static viewer).
- Tied semantically to nearby images in `workgraphs.md` (wg/compute/rgp/distribute variants) for visual comparison.
- No code/runtime dependency; this is docs-only data.

**Integration role**
- Supports narrative evidence in the performance-analysis section of `workgraphs.md`.
- Acts as one panel in a comparative set; removing or renaming breaks the corresponding inline image link.
- Large-ish binary asset in repo history; affects clone size and diff ergonomics.

**Risks / maintenance concerns**
- **Binary opacity:** byte-level chunks are not reviewable semantically in diffs.
- **Link fragility:** filename/path changes require synchronized Markdown edits.
- **Repo bloat:** multiple high-res PNG captures accumulate quickly.
- **Reproducibility:** if capture provenance is undocumented, future readers cannot regenerate confidently.

**Study notes**
- For source research, treat this chunk as compressed raster payload only; no inferable algorithmic content here.
- Most value comes from contextual linkage in `workgraphs.md`, not from binary internals.
- If deeper study is needed, inspect:
  - neighboring markdown text around lines ~1316–1324 in `workgraphs.md`
  - adjacent assets (`donut-radv-wg.png`, `donut-radv-compute-rgp.png`) to understand comparison intent.

### Chunk 4: `chunk-001866ab7718-00004-of-00004`

## CHUNK Notes — `sources/gaming/vkd3d-proton/docs/workgraphs/donut-radv-compute.png` (chunk `00004/00004`)

- **Purpose (from available evidence):** This is a binary PNG asset under `docs/workgraphs/`, likely used as a documentation figure for a RADV compute/workgraphs example (`donut-radv-compute` by filename).
- **What this chunk contains:** The tail of the file (`786432-800491`), mostly compressed image payload plus PNG end markers. `IDAT` and final `IEND` signatures are visible, consistent with a valid PNG terminus.
- **Important symbols/configuration observed:**
  - PNG structural markers in this slice: `IDAT`, `IEND`.
  - No readable config/text metadata is recoverable from this chunk alone (no clear `tEXt`/`iTXt` strings visible here).
- **Dependencies:** Standard PNG decoding support in tooling/viewers (browser, image libraries, doc renderers). No code-level runtime dependency indicated by this chunk.
- **Integration role in repo:** Documentation-only artifact role is most likely, referenced by markdown/docs pages in `docs/workgraphs/` to illustrate behavior/results.
- **Risks / maintenance concerns:**
  - Large binary assets increase repo size and diff noise.
  - Binary format is not review-friendly; content changes are hard to audit in PRs without visual diff tooling.
  - If unreferenced, it may become dead weight.
- **Study notes / follow-up checks:**
  - Locate where this file is referenced (`rg "donut-radv-compute.png|workgraphs"`).
  - Validate image metadata (`file`, `identify`) for dimensions/color type/compression.
  - Consider optimization/lossless recompression (`oxipng`/`pngcrush`) if size matters.
  - If research requires semantic content, open the full image directly; this byte chunk is insufficient for visual interpretation.
