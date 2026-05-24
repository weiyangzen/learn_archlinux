## `sources/graphics/mesa/docs/drivers/freedreno/subsampled_final.jpg` (chunk `0-262144`)

**Purpose**
- Binary documentation image asset (JPEG) used in Freedreno driver docs, likely a final “subsampled” visual output/reference figure.

**Important symbols / configuration seen in this chunk**
- JPEG container markers present: `JFIF`, `Exif`, `ICC_PROFILE`, plus standard JPEG tables/scan segments.
- EXIF/XMP metadata indicates creation/editing in **GIMP 2.10.38** on Linux.
- Metadata timestamps include:
  - `2026:03:06 14:36:19` (modify/metadata date, `-05:00`)
  - Save history entry at `2026-03-06T14:36:42-05:00`
- ICC profile text shows **GIMP built-in sRGB** via `lcms` (color-managed sRGB output).
- SOF bytes in the excerpt indicate a square image dimension likely around `0x070c x 0x070c` (about 1804×1804), but full-file parsing should confirm.

**Dependencies**
- No code dependency in this chunk itself.
- Consumed by doc/rendering stacks that can decode JPEG + sRGB ICC (browser, Sphinx/HTML generators, image viewers).

**Integration role**
- Acts as a static visual artifact in docs (not executable logic).
- Likely paired with other intermediate/final images in the same docs workflow to explain a rendering/subsampling concept.

**Risks / maintenance concerns**
- Binary asset is non-diff-friendly in reviews.
- Embedded metadata leaks tool/version/timezone details.
- Color/profile consistency depends on ICC-aware viewers; non-aware viewers may display slight shifts.
- Any recompression/edit can introduce visual drift that is hard to detect without image diffing.

**Study notes**
- Treat this as an output artifact; semantic meaning must be inferred from surrounding docs/pages that reference it.
- For deeper provenance/validation, run `exiftool`/`identify` on the full file and compare with sibling images in this docs directory.
