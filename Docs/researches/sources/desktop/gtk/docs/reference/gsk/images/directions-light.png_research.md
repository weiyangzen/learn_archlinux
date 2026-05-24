# Research: sources/desktop/gtk/docs/reference/gsk/images/directions-light.png

Source group: `group-010417-5cd659ff556a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/docs/reference/gsk/images/arc-dark.png`
- **Purpose:** Dark-theme raster illustration for GSK arc/path behavior docs.
- **Key config/symbols:** PNG RGBA; IHDR indicates ~`284x173`; embedded ICC + XMP (GIMP 2.10, saved Aug 21, 2023).
- **Dependencies/integration:** Consumed as static doc image; paired with `arc-light.png`; concept source is `arc.svg`.
- **Risks/study notes:** Binary-only diff/review is poor; easy for dark/light drift from SVG geometry.

### `sources/desktop/gtk/docs/reference/gsk/images/arc-light.png`
- **Purpose:** Light-theme counterpart of arc illustration.
- **Key config/symbols:** PNG RGBA; ~`284x173`; `tEXtSoftware=www.inkscape.org`.
- **Dependencies/integration:** Used with dark variant in themed docs.
- **Risks/study notes:** If regenerated from SVG, export settings must stay consistent with dark image framing/stroke weight.

### `sources/desktop/gtk/docs/reference/gsk/images/arc.svg`
- **Purpose:** Vector source showing arc construction/reference geometry.
- **Key config/symbols:** Main curve `path3`; helper polyline `path1`; transformed ellipse `path2`; node markers (`circle` red/gray); helper lines `path4`, `path4-8` (solid/dashed).
- **Dependencies/integration:** Primary editable source for arc doc visuals; PNGs are derived outputs.
- **Risks/study notes:** `inkscape:export-filename` points to `cubic-light.png` (stale/mismatched metadata); keep export metadata clean to avoid confusion.

### `sources/desktop/gtk/docs/reference/gsk/images/caps-dark.png`
- **Purpose:** Dark-theme raster for line-cap behavior examples.
- **Key config/symbols:** PNG RGBA; ~`428x173`; ICC + XMP (GIMP 2.10, Aug 11, 2023).
- **Dependencies/integration:** Themed asset paired with `caps-light.png`; geometry source in `caps.svg`.
- **Risks/study notes:** Dark raster appears post-processed in GIMP; ensure re-exports preserve semantic distinctions (cap styles).

### `sources/desktop/gtk/docs/reference/gsk/images/caps-light.png`
- **Purpose:** Light-theme line-cap illustration.
- **Key config/symbols:** PNG RGBA; ~`428x173`; XMP indicates GIMP 2.10 save (Aug 11, 2023).
- **Dependencies/integration:** Served alongside dark variant.
- **Risks/study notes:** Keep parity with `caps-dark.png` and `caps.svg` when adjusting labels or stroke styles.

### `sources/desktop/gtk/docs/reference/gsk/images/caps.svg`
- **Purpose:** Vector source demonstrating cap modes.
- **Key config/symbols:** Three path groups show thick stroke + thin outline variants; explicit `stroke-linecap` differences (`round`, square-style, and default path treatment).
- **Dependencies/integration:** Canonical editable doc diagram for caps.
- **Risks/study notes:** Visual meaning depends on subtle stroke-end differences; avoid accidental global style normalization.

### `sources/desktop/gtk/docs/reference/gsk/images/conic-dark.png`
- **Purpose:** Dark-theme conic/path interpolation illustration.
- **Key config/symbols:** PNG RGBA; ~`313x173`; ICC + XMP (GIMP 2.10, Aug 24, 2023).
- **Dependencies/integration:** Pair with `conic-light.png`; concept source is `conic.svg`.
- **Risks/study notes:** Binary edits can desync control-point markers from curve intent.

### `sources/desktop/gtk/docs/reference/gsk/images/conic-light.png`
- **Purpose:** Light-theme conic illustration.
- **Key config/symbols:** PNG RGBA; ~`313x173`; XMP shows GIMP 2.10 save (Aug 24, 2023).
- **Dependencies/integration:** Themed counterpart in docs.
- **Risks/study notes:** Maintain identical geometry extents between theme variants.

### `sources/desktop/gtk/docs/reference/gsk/images/conic.svg`
- **Purpose:** Vector source for conic example with control geometry.
- **Key config/symbols:** Candidate/helper curves (`path5`, `path5-7-6`), main curve (`path5-7`), control polyline (`path6`), node circles (red/gray), helper magenta/dashed connectors.
- **Dependencies/integration:** Authoritative editable asset for conic docs.
- **Risks/study notes:** Multiple near-overlapping paths can be mistaken as duplicates; preserve intentional layering.

### `sources/desktop/gtk/docs/reference/gsk/images/cubic-dark.png`
- **Purpose:** Dark-theme cubic Bézier illustration.
- **Key config/symbols:** PNG RGBA; ~`317x173`; ICC + XMP (GIMP 2.10, Aug 18, 2023).
- **Dependencies/integration:** Paired with `cubic-light.png`; vector source is `cubic.svg`.
- **Risks/study notes:** Dark PNG likely hand-touched after export; verify control-point color semantics remain.

### `sources/desktop/gtk/docs/reference/gsk/images/cubic-light.png`
- **Purpose:** Light-theme cubic Bézier illustration.
- **Key config/symbols:** PNG RGBA; ~`317x173`; `tEXtSoftware=www.inkscape.org`.
- **Dependencies/integration:** Theme pair for docs.
- **Risks/study notes:** Keep identical point positions with dark version; only palette/theme should differ.

### `sources/desktop/gtk/docs/reference/gsk/images/cubic.svg`
- **Purpose:** Vector source for cubic curve + control polygon.
- **Key config/symbols:** Main cubic-like path `path5`; control polyline `path6`; red/gray control/anchor circles; helper connector lines.
- **Dependencies/integration:** Editable source used to produce themed PNGs.
- **Risks/study notes:** Coordinate edits can silently break explanatory correspondence between curve and markers.

### `sources/desktop/gtk/docs/reference/gsk/images/curvature-dark.png`
- **Purpose:** Dark-theme curvature/radius visualization.
- **Key config/symbols:** PNG RGBA; ~`282x281`; ICC + XMP (GIMP 2.10, Aug 24, 2023).
- **Dependencies/integration:** Paired with `curvature-light.png`; geometry source in `curvature.svg`.
- **Risks/study notes:** Circular reference marker and tangent context are concept-critical; avoid crop/scale drift.

### `sources/desktop/gtk/docs/reference/gsk/images/curvature-light.png`
- **Purpose:** Light-theme curvature visualization.
- **Key config/symbols:** PNG RGBA; ~`282x281`; `tEXtSoftware=www.inkscape.org`.
- **Dependencies/integration:** Themed pair for docs.
- **Risks/study notes:** Keep same framing as dark version; this image likely appears in side-by-side explanation.

### `sources/desktop/gtk/docs/reference/gsk/images/curvature.svg`
- **Purpose:** Vector source for curvature concept.
- **Key config/symbols:** Main path `path1`; curvature circle `ellipse path2`; center marker circle (`path2-8-9`); radius/reference segment `path3`.
- **Dependencies/integration:** Core editable doc diagram; PNGs are exports.
- **Risks/study notes:** Meaning depends on geometric relation of center/curve; numerical nudges can invalidate explanation.

### `sources/desktop/gtk/docs/reference/gsk/images/directions-dark.png`
- **Purpose:** Dark-theme path-direction API illustration.
- **Key config/symbols:** PNG RGBA; ~`684x567`; ICC + XMP (GIMP 2.10, Aug 15, 2023).
- **Dependencies/integration:** Paired with `directions-light.png`; source semantics in `directions.svg`.
- **Risks/study notes:** Many labels/arrows; raster-only edits are high-risk for semantic mistakes.

### `sources/desktop/gtk/docs/reference/gsk/images/directions-light.png`
- **Purpose:** Light-theme path-direction illustration.
- **Key config/symbols:** PNG RGBA; ~`684x567`; `tEXtSoftware=www.inkscape.org`.
- **Dependencies/integration:** Theme pair for the same direction API concept.
- **Risks/study notes:** Preserve text readability/placement; this asset is annotation-heavy.

### `sources/desktop/gtk/docs/reference/gsk/images/directions.svg`
- **Purpose:** Vector source explaining directional path queries.
- **Key config/symbols:** Arrow markers (`marker3`, `marker5`, `Triangle`, variants), paths (`path1`, `path1-8`, helper direction lines), explicit labels: `GSK_PATH_FROM_START`, `GSK_PATH_TO_START`, `GSK_PATH_TO_END`, `GSK_PATH_FROM_END`.
- **Dependencies/integration:** Primary doc figure for direction semantics.
- **Risks/study notes:** Marker IDs are numerous/duplicated variants; cleanup can accidentally break marker references.

### `sources/desktop/gtk/docs/reference/gsk/images/discrete-dark.png`
- **Purpose:** Dark-theme raster illustration for a “discrete” behavior example (likely interpolation/step behavior by naming).
- **Key config/symbols:** PNG RGBA; ~`415x378`; no paired SVG shown in this work item.
- **Dependencies/integration:** Static docs asset, paired with `discrete-light.png`.
- **Risks/study notes:** Without visible vector source here, maintenance is harder; prefer locating canonical source before redesign.

### `sources/desktop/gtk/docs/reference/gsk/images/discrete-light.png`
- **Purpose:** Light-theme “discrete” example.
- **Key config/symbols:** PNG RGBA; ~`415x378`; `tEXtSoftware=www.inkscape.org`.
- **Dependencies/integration:** Themed counterpart of `discrete-dark.png`.
- **Risks/study notes:** Verify visual parity with dark variant; if no SVG exists, track export provenance explicitly.

### `sources/desktop/gtk/docs/reference/gsk/images/fill-even-odd.png`
- **Purpose:** Raster figure for even-odd fill rule behavior.
- **Key config/symbols:** PNG RGBA; ~`349x343`; ICC + XMP (GIMP 2.10, Aug 21, 2023).
- **Dependencies/integration:** Docs example image, likely paired conceptually with winding-rule figure.
- **Risks/study notes:** Fill-rule demos are semantic; ensure shape winding/orientation is unchanged when re-exporting.

### `sources/desktop/gtk/docs/reference/gsk/images/fill-winding.png`
- **Purpose:** Raster figure for winding fill rule behavior.
- **Key config/symbols:** PNG RGBA; ~`349x343`; ICC + XMP (GIMP 2.10, Aug 21, 2023).
- **Dependencies/integration:** Companion to `fill-even-odd.png` for comparative explanation.
- **Risks/study notes:** Must stay directly comparable to even-odd figure (same geometry, only fill-rule interpretation difference).

