# Research: sources/security/gnupg/artwork/icons/lock-wing-256.png

Source group: `group-026425-2d53ad1a9ab8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnupg/artwork/icons/index.css`
- Purpose: Styling for the icon QA/demo page (`index.html`) that compares icon variants and sizes with sample fingerprint text.
- Important symbols/configuration: `.fpr` enables truncation (`ellipsis`, `nowrap`, `hidden`); `.fpr12..256` set font sizes; `.text` uses `column-count: 3`; comment `Factor 0.72` documents sizing heuristic.
- Dependencies: Consumed by `index.html`; assumes icon and text are inline in `<span class="fpr ...">`.
- Integration role: Provides visual alignment/legibility checks for lock/wing icon families at multiple resolutions.
- Risks: Hard-coded size classes and fixed 3-column layout are brittle for responsive/mobile; no semantic relation to actual image pixel sizes.

### `sources/security/gnupg/artwork/icons/index.html`
- Purpose: Static visual test sheet for three icon families: `lock-*`, `lock-wing-*`, `wing-*`.
- Important symbols/configuration: Repeats rows for `12,16,24,32,48,64,128,256`; uses a fixed sample fingerprint string; no JS.
- Dependencies: `index.css` plus all referenced PNG assets in same directory.
- Integration role: Manual regression check for icon rendering and perceived size against nearby text.
- Risks: Fully hand-maintained duplication can drift (missing/mismatched files); no `alt` attributes; `<br/>`-driven layout is non-semantic.
- Study notes: File names imply nominal size, but raster dimensions are not always square and can differ from the numeric suffix.

### `sources/security/gnupg/artwork/icons/lock-12.png`
- Purpose: Small raster export of the lock mark for the 12 tier.
- Important symbols/configuration: PNG indexed-color (`PLTE` + `tRNS`), IHDR indicates `9x12` (not `12x12`), low bit depth.
- Dependencies: Referenced by `index.html`.
- Integration role: Baseline tiny-size lock glyph quality check.
- Risks: Very small indexed asset can lose detail under non-integer scaling.
- Study notes: Width/height ratio follows lock family’s portrait aspect, not square naming.

### `sources/security/gnupg/artwork/icons/lock-128.png`
- Purpose: Mid-large lock raster export.
- Important symbols/configuration: Indexed PNG with palette/transparency; IHDR `96x128`.
- Dependencies: `index.html`; likely derived from `lock.svg`.
- Integration role: QA point for high-DPI/large icon use.
- Risks: Palette quantization can introduce banding on gradients/edges (if any).

### `sources/security/gnupg/artwork/icons/lock-16.png`
- Purpose: Lock icon at 16 tier.
- Important symbols/configuration: Indexed PNG, IHDR `12x16`.
- Dependencies: Demo page `<img src="lock-16.png">`.
- Integration role: Common UI-small size validation.
- Risks: Name suggests 16, but width is 12; downstream assumptions of square assets may fail.

### `sources/security/gnupg/artwork/icons/lock-24.png`
- Purpose: Lock icon at 24 tier.
- Important symbols/configuration: Indexed PNG, IHDR `18x24`.
- Dependencies: `index.html`.
- Integration role: Medium-small icon reference in visual tests.
- Risks: Potential misalignment if consumers center based on expected square box.

### `sources/security/gnupg/artwork/icons/lock-256.png`
- Purpose: Largest lock raster export in this set.
- Important symbols/configuration: Indexed PNG, IHDR `192x256`, large `IDAT`.
- Dependencies: Demo page and any docs/UI that need a large bitmap.
- Integration role: Source for downscaling tests and print-like previews.
- Risks: Large binary blobs increase repo weight; likely redundant if SVG pipeline exists.

### `sources/security/gnupg/artwork/icons/lock-32.png`
- Purpose: Lock icon at 32 tier.
- Important symbols/configuration: Indexed PNG, IHDR `24x32`.
- Dependencies: `index.html`.
- Integration role: Typical toolbar/asset size checkpoint.
- Risks: Manual family-wide consistency depends on external generation discipline.

### `sources/security/gnupg/artwork/icons/lock-48.png`
- Purpose: Lock icon at 48 tier.
- Important symbols/configuration: Indexed PNG, IHDR `36x48`.
- Dependencies: Demo page.
- Integration role: Larger UI/iconography contexts.
- Risks: If regenerated with different palette, visual style can drift across tiers.

### `sources/security/gnupg/artwork/icons/lock-64.png`
- Purpose: Lock icon at 64 tier.
- Important symbols/configuration: Indexed PNG, IHDR `48x64`.
- Dependencies: `index.html`.
- Integration role: Transition point between UI and document/marketing usage sizes.
- Risks: No embedded metadata on source/version; provenance tracking is manual.

### `sources/security/gnupg/artwork/icons/lock-wing-12.png`
- Purpose: Small raster export of combined lock+wing mark.
- Important symbols/configuration: Indexed PNG, IHDR `9x12`.
- Dependencies: `index.html`.
- Integration role: Tiny-size legibility check for composite logo variant.
- Risks: Composite mark is detail-heavy; tiny size may lose recognizable wing shape.

### `sources/security/gnupg/artwork/icons/lock-wing-128.png`
- Purpose: Composite lock+wing raster at 128 tier.
- Important symbols/configuration: Indexed PNG, IHDR `96x128`.
- Dependencies: Demo page; likely derived from `lock-wing.svg`.
- Integration role: Main large QA target for the combined mark.
- Risks: Large binary, potential mismatch vs SVG canonical shape if regenerated inconsistently.

### `sources/security/gnupg/artwork/icons/lock-wing-16.png`
- Purpose: Composite mark at 16 tier.
- Important symbols/configuration: Indexed PNG, IHDR `12x16`.
- Dependencies: `index.html`.
- Integration role: Small UI use test.
- Risks: Non-square dimensions may break fixed-square sprite assumptions.

### `sources/security/gnupg/artwork/icons/lock-wing-24.png`
- Purpose: Composite mark at 24 tier.
- Important symbols/configuration: Indexed PNG, IHDR `18x24`.
- Dependencies: Demo page.
- Integration role: Mid-small composite rendering checkpoint.
- Risks: More intricate silhouette than plain lock/wing; aliasing risk is higher.

### `sources/security/gnupg/artwork/icons/lock-wing-256.png`
- Purpose: Largest composite lock+wing bitmap.
- Important symbols/configuration: Indexed PNG, IHDR `192x256`.
- Dependencies: Demo page and any bitmap consumers.
- Integration role: High-res reference/export target.
- Risks: File size and maintenance overhead vs vector-first usage.

### `sources/security/gnupg/artwork/icons/lock-wing-32.png`
- Purpose: Composite mark at 32 tier.
- Important symbols/configuration: Indexed PNG, IHDR `24x32`.
- Dependencies: `index.html`.
- Integration role: Standard UI composite icon test.
- Risks: Manual per-size raster set can drift from canonical SVG contours.

### `sources/security/gnupg/artwork/icons/lock-wing-48.png`
- Purpose: Composite mark at 48 tier.
- Important symbols/configuration: Indexed PNG, IHDR `36x48`.
- Dependencies: Demo page.
- Integration role: Medium-large composite visual QA.
- Risks: Palette/transparency artifacts may appear against non-light backgrounds (test page uses very light background only).

### `sources/security/gnupg/artwork/icons/lock-wing-64.png`
- Purpose: Composite mark at 64 tier.
- Important symbols/configuration: Indexed PNG, IHDR `48x64`.
- Dependencies: `index.html`.
- Integration role: Large UI icon validation.
- Risks: Lack of dark/background variant testing in current harness.

### `sources/security/gnupg/artwork/icons/lock-wing.svg`
- Purpose: Vector master for composite lock+wing mark.
- Important symbols/configuration: Single complex `<path>` with inline `fill:#0093dd`; viewBox `0 0 243 256`.
- Dependencies: Conceptual source for raster exports; independent SVG asset for scalable rendering.
- Integration role: Canonical geometry for combined branding mark.
- Risks: Large flattened path is hard to edit/review; mixed class/style usage (`class="fil0"` but inline fill) can confuse stylesheet overrides.
- Study notes: Contains many absolute path coordinates, likely exported from vector tooling.

### `sources/security/gnupg/artwork/icons/lock.svg`
- Purpose: Vector master for lock-only mark.
- Important symbols/configuration: Rect + shackle path; outer transform scales internal coordinate system (`matrix(6.98915...)`); fill `#0093dd`.
- Dependencies: Upstream for `lock-*.png` generation; direct SVG usage possible.
- Integration role: Simpler canonical mark for lock family.
- Risks: Transform-heavy structure reduces manual editability and can complicate downstream optimization.
- Study notes: Geometry indicates body rectangle plus rounded shackle silhouette.

### `sources/security/gnupg/artwork/icons/wing-12.png`
- Purpose: Small raster export of wing-only mark.
- Important symbols/configuration: Indexed PNG, IHDR `9x12`.
- Dependencies: `index.html`.
- Integration role: Tiny wing legibility baseline.
- Risks: Wing is asymmetrical and detailed; tiny size can collapse visual identity.

### `sources/security/gnupg/artwork/icons/wing-128.png`
- Purpose: Wing-only raster at 128 tier.
- Important symbols/configuration: Indexed PNG, IHDR `97x128` (not `96x128`).
- Dependencies: Demo page; likely from `wing.svg`.
- Integration role: Large-tier wing reference.
- Risks: Off-by-one width across wing family may cause subtle alignment inconsistencies in fixed grids.
- Study notes: Width differs from lock family due different vector transform/aspect.

### `sources/security/gnupg/artwork/icons/wing-16.png`
- Purpose: Wing-only icon at 16 tier.
- Important symbols/configuration: Indexed PNG, IHDR `12x16`.
- Dependencies: `index.html`.
- Integration role: Small UI wing variant test.
- Risks: Nominal-size naming may mislead automated layout tooling expecting square icons.

### `sources/security/gnupg/artwork/icons/wing-24.png`
- Purpose: Wing-only icon at 24 tier.
- Important symbols/configuration: Indexed PNG, IHDR `18x24`.
- Dependencies: Demo page.
- Integration role: Medium-small wing rendering checkpoint.
- Risks: Manual export pipeline quality consistency is not encoded in repo.

### `sources/security/gnupg/artwork/icons/wing-256.png`
- Purpose: Largest wing-only bitmap export.
- Important symbols/configuration: Indexed PNG, IHDR `193x256` (odd width).
- Dependencies: Demo page and any raster consumers.
- Integration role: High-res wing asset and downscaling source.
- Risks: Very large binary plus odd width can cause pixel-center mismatch in some pipelines.

### `sources/security/gnupg/artwork/icons/wing-32.png`
- Purpose: Wing-only icon at 32 tier.
- Important symbols/configuration: Indexed PNG, IHDR `24x32`.
- Dependencies: `index.html`.
- Integration role: Standard UI size for wing variant.
- Risks: As with other rasters, no embedded version/provenance metadata.

### `sources/security/gnupg/artwork/icons/wing-48.png`
- Purpose: Wing-only icon at 48 tier.
- Important symbols/configuration: Indexed PNG, IHDR `36x48`.
- Dependencies: Demo page.
- Integration role: Medium-large wing visual QA.
- Risks: Test harness does not exercise contrast on dark backgrounds.

### `sources/security/gnupg/artwork/icons/wing-64.png`
- Purpose: Wing-only icon at 64 tier.
- Important symbols/configuration: Indexed PNG, IHDR `48x64`.
- Dependencies: `index.html`.
- Integration role: Large UI wing variant checkpoint.
- Risks: Possible anti-aliasing differences vs neighboring sizes if exports were not batch-generated with identical settings.

### `sources/security/gnupg/artwork/icons/wing.svg`
- Purpose: Vector master for wing-only mark.
- Important symbols/configuration: One filled path, viewBox `0 0 243 256`, x-scale transform `matrix(0.80225518,0,0,1,...)`, fill `#0093dd`.
- Dependencies: Source for wing raster exports.
- Integration role: Canonical scalable wing geometry used by brand/icon set.
- Risks: Non-uniform transform can produce non-intuitive final dimensions (explains odd raster widths like 97/193).
- Study notes: Path appears to encode stylized motion/feather trails; geometry intentionally asymmetric.

