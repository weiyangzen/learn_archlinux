# Research: sources/base-system/zstd/doc/images/zstd_cdict_v1_3_5.png

Source group: `group-009584-fd39b13c5024`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/zstd/doc/images/dict-ds.png`

- **Purpose**
  - Decompression-speed chart image used in zstd’s dictionary-performance comparison table.

- **Important symbols/configuration**
  - PNG, `408x702`, `8-bit RGBA` (`IHDR color_type=6`), non-interlaced.
  - PNG chunks present: `IHDR`, `sRGB`, `pHYs`, multiple `IDAT`, `IEND`.
  - No embedded textual/XMP metadata found.

- **Dependencies**
  - Markdown renderer / browser image support.
  - Color handling relies on `sRGB` chunk.
  - File path stability under `doc/images/`.

- **Integration role**
  - Referenced in `sources/base-system/zstd/README.md` as `doc/images/dict-ds.png` in the 3-column dictionary metrics table.

- **Risks**
  - If moved/renamed, README table breaks visually.
  - RGBA + chart screenshot can be heavier than vector alternatives and may render blurry on high-DPI scaling.
  - No inline provenance metadata, so regeneration source is not self-describing.

- **Study notes**
  - Treated as a static documentation artifact, not code-coupled.
  - Related siblings in same table are `dict-cr.png` and `dict-cs.png`; keep visual style consistent if updated.

---

## FILE: `sources/base-system/zstd/doc/images/zstd_cdict_v1_3_5.png`

- **Purpose**
  - Historical/performance chart image for CDict behavior/version comparison (implied by filename).

- **Important symbols/configuration**
  - PNG, `759x753`, `16-bit RGB` (`IHDR color_type=2`), non-interlaced.
  - Chunks: `IHDR`, `iCCP` (embedded ICC profile, decompressed length `2576`), `cHRM`, `bKGD`, `pHYs`, `tIME`, `IDAT`, `IEND`.
  - High bit-depth (16-bit) is unusual for doc charts and increases size.

- **Dependencies**
  - ICC-aware PNG rendering path in browser/viewer.
  - Any doc/reference expecting this exact filename (none found in current repo scan).

- **Integration role**
  - No direct filename reference found in current `sources/base-system/zstd` docs/README via text search.
  - Likely retained as an archival/support image in `doc/images/`.

- **Risks**
  - Potential dead asset (maintenance drift risk).
  - 16-bit + ICC profile can add storage and diff noise without visible benefit in markdown contexts.
  - If intended for docs, missing explicit link/reference reduces discoverability.

- **Study notes**
  - Candidate for asset inventory cleanup or explicit linking from docs if still relevant.
  - Before deletion/compression, verify external links (website/docs mirrors) aren’t depending on this path.

---

## FILE: `sources/base-system/zstd/doc/images/zstd_logo86.png`

- **Purpose**
  - Small zstd logo used as branding image in README header.

- **Important symbols/configuration**
  - PNG, `83x79`, `8-bit indexed color` (`IHDR color_type=3`), non-interlaced.
  - Chunks: `PLTE`, `tRNS` (palette transparency), `iCCP`, `pHYs`, `tIME`, `zTXt`, `iTXt`, `IDAT`, `IEND`.
  - Embedded metadata includes:
    - `zTXt` key: `Raw profile type exif`
    - `iTXt` key: `XML:com.adobe.xmp`
    - XMP indicates GIMP authoring history/tooling.

- **Dependencies**
  - README embeds this via GitHub raw URL path (`https://raw.githubusercontent.com/facebook/zstd/dev/doc/images/zstd_logo86.png`).
  - Any branch/path rename in upstream URL would break header logo rendering.

- **Integration role**
  - Directly referenced in `sources/base-system/zstd/README.md` line 1 as centered header logo.

- **Risks**
  - Externalized URL dependency (network/path/branch coupling) instead of local relative path.
  - Embedded EXIF/XMP payload increases size for a tiny logo and may leak unnecessary authoring metadata.
  - Indexed palette + transparency is efficient but can show artifacts if re-encoded incorrectly.

- **Study notes**
  - Good candidate for metadata stripping if size/privacy hygiene matters.
  - If repo aims for reproducible docs packaging, consider local relative embedding instead of raw GitHub URL.

