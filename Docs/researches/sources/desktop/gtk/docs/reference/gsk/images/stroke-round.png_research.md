# Research: sources/desktop/gtk/docs/reference/gsk/images/stroke-round.png

Source group: `group-010419-c4cacd0ee39d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/gtk/docs/reference/gsk/images/stroke-round.png`
- **Purpose:** Static documentation image for GTK/GSK reference docs; filename suggests it demonstrates a rounded stroke rendering case.
- **Important symbols/configuration:** PNG with `IHDR` width `349`, height `343`, bit depth `8`, color type `6` (RGBA). Contains `IDAT` image data and `IEND`.
- **Metadata observed:** Embedded EXIF raw profile, ICC profile (`iCCP`), and XMP block. XMP shows GIMP-origin metadata (`GIMP 2.10.34`, Linux, modify date `2023-08-21T23:38:50-04:00`).
- **Dependencies/integration role:** Consumed by the GTK docs asset pipeline/pages under `docs/reference/gsk`; no runtime code dependency beyond docs rendering.
- **Risks:** Binary asset is hard to diff/review; embedded metadata may create noisy churn; potential visual regressions if replaced/compressed without pixel checks.
- **Study notes:** Track where this file is referenced in docs text/templates to confirm the exact API concept it illustrates.

### FILE: `sources/desktop/gtk/docs/reference/gsk/images/table-dark.png`
- **Purpose:** Dark-theme variant of a table-related documentation figure for GTK/GSK reference content.
- **Important symbols/configuration:** PNG with `IHDR` width `432`, height `378`, bit depth `8`, color type `6` (RGBA). Standard chunk flow visible (`IHDR`/`IDAT`/`IEND`).
- **Metadata observed:** From provided chunk, no clear human-readable authoring/XMP block surfaced.
- **Dependencies/integration role:** Theme-specific doc image likely paired with `table-light.png`; used by documentation pages, not application logic.
- **Risks:** Dark/light pair can drift out of sync semantically; large binary diffs; accessibility risk if contrast in dark variant is poor.
- **Study notes:** Verify 1:1 semantic parity with `table-light.png` and confirm theme-switch selection mechanism in docs.

### FILE: `sources/desktop/gtk/docs/reference/gsk/images/table-light.png`
- **Purpose:** Light-theme counterpart of the table documentation figure.
- **Important symbols/configuration:** PNG with `IHDR` width `432`, height `378`, bit depth `8`, color type `6` (RGBA). Standard PNG structure with compressed `IDAT`.
- **Metadata observed:** Provided excerpt shows structural chunks and payload; no explicit XMP/authoring block was readable in the snippet.
- **Dependencies/integration role:** Documentation-only static asset, likely used alongside `table-dark.png` for light/dark presentation.
- **Risks:** Theme mismatch against dark variant; non-text docs content may become stale relative to API behavior; binary-only review limits.
- **Study notes:** Confirm references in doc sources and check whether both variants are loaded conditionally by theme or explicitly linked.

