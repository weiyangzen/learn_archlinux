# Research: sources/desktop/qtbase/doc/src/images/basicsortfiltermodel-example.png

Source group: `group-013408-0264f7614bef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/doc/src/images/affine-demo.png`
- **Purpose:** Screenshot/illustration for the Affine Transformations example docs (`\image affine-demo.png`) showing transform controls/behavior.
- **Important symbols/config:** PNG, 742×626, 8-bit RGBA (`IHDR+IDAT+IEND` only; no palette/profile/text chunks).
- **Dependencies:** Referenced by `sources/desktop/qtbase/examples/widgets/doc/src/affine.qdoc`.
- **Integration role:** Static doc asset consumed by QDoc when building example documentation.
- **Risks / study notes:** Minimal metadata makes it stable/portable; risk is screenshot drift if UI/example behavior changes without updating image.

### `sources/desktop/qtbase/doc/src/images/alphafill.png`
- **Purpose:** Visual output for `QColor` alpha-blending explanation in API docs.
- **Important symbols/config:** PNG, 100×100, 4-bit indexed color, 6-entry `PLTE`.
- **Dependencies:** Referenced by `sources/desktop/qtbase/src/gui/painting/qcolor.cpp` (`\image alphafill.png`).
- **Integration role:** Inline explanatory figure in generated `QColor` documentation.
- **Risks / study notes:** Very small palette image (good for doc size); if example rendering/colors change, this explanatory image can become misleading.

### `sources/desktop/qtbase/doc/src/images/analogclock-example.png`
- **Purpose:** Main screenshot for Analog Clock example docs.
- **Important symbols/config:** PNG, 683×674, 8-bit RGBA; includes `iCCP` (embedded ICC profile), `pHYs` (11811×11811 px/m), `tIME` (2023-11-09 14:42:18), `tEXt` comment (“Created with GIMP”).
- **Dependencies:** Referenced by `sources/desktop/qtbase/examples/widgets/doc/src/analogclock.qdoc`.
- **Integration role:** Example-gallery/documentation screenshot rendered by QDoc.
- **Risks / study notes:** Embedded color profile/metadata can improve fidelity but may introduce subtle cross-tool differences; timestamp/comment indicate external image-editing workflow.

### `sources/desktop/qtbase/doc/src/images/basicdrawing-example.png`
- **Purpose:** Screenshot for Basic Drawing example documentation.
- **Important symbols/config:** PNG, 496×457, 8-bit RGBA (`IHDR+IDAT+IEND` only).
- **Dependencies:** Referenced by `sources/desktop/qtbase/examples/widgets/doc/src/basicdrawing.qdoc`.
- **Integration role:** Supports explanation of shape/pen/brush/render-hint controls in example docs.
- **Risks / study notes:** No ancillary metadata; primary risk is UI/options mismatch if example UI evolves.

### `sources/desktop/qtbase/doc/src/images/basicsortfiltermodel-example.png`
- **Purpose:** Screenshot for Basic Sort/Filter Model example docs.
- **Important symbols/config:** PNG, 646×548, 8-bit RGBA (`IHDR+IDAT+IEND` only).
- **Dependencies:** Referenced by `sources/desktop/qtbase/examples/widgets/doc/src/basicsortfiltermodel.qdoc`.
- **Integration role:** Static example screenshot in itemviews documentation set.
- **Risks / study notes:** Larger binary than most screenshots here; same consistency risk if model/view UI or filtering behavior presentation changes.

### `sources/desktop/qtbase/doc/src/images/bearings.png`
- **Purpose:** Diagram explaining left/right bearings vs horizontal advance in font metrics docs.
- **Important symbols/config:** PNG, 287×136, 2-bit indexed color, 4-entry `PLTE`.
- **Dependencies:** Referenced twice in `sources/desktop/qtbase/src/gui/text/qfontmetrics.cpp` (for `QFontMetrics` and `QFontMetricsF` `horizontalAdvance(QChar)` overload docs).
- **Integration role:** Core conceptual figure in API documentation for text layout metrics.
- **Risks / study notes:** Shared across multiple doc sections, so replacement affects both; small indexed format is size-efficient and likely intentional for crisp schematic rendering.

