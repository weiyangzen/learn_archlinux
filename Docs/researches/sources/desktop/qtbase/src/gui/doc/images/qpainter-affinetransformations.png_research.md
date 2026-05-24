# Research: sources/desktop/qtbase/src/gui/doc/images/qpainter-affinetransformations.png

Source group: `group-014290-dc1334c104b8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/gui/doc/images/qconicalgradient.png`
- **Purpose**: Screenshot used in `QConicalGradient` API docs to illustrate conical gradient appearance.
- **Important symbols/config**: Referenced from `qbrush.cpp` in `\class QConicalGradient` block via `\image qconicalgradient.png`.
- **Dependencies**: QDoc image resolution from `src/gui/doc/images`; ties to `QConicalGradient` + gradient stop docs.
- **Integration role**: Visual anchor for semantics like center/angle and “spread has no effect”.
- **Risks**: If renamed/missing, `QConicalGradient` docs lose key visual explanation.
- **Study notes**: PNG metadata: `501x296`, RGB.

### `sources/desktop/qtbase/src/gui/doc/images/qgradient-conical.png`
- **Purpose**: Small inline comparative image for conical gradient type.
- **Important symbols/config**: Referenced in `qbrush.cpp` `QGradient` overview table (`\inlineimage qgradient-conical.png`).
- **Dependencies**: QDoc + neighboring linear/radial images for 3-type comparison.
- **Integration role**: Supports quick visual differentiation of gradient families.
- **Risks**: Inconsistent or stale image weakens type comparison docs.
- **Study notes**: PNG `140x128`, RGB.

### `sources/desktop/qtbase/src/gui/doc/images/qgradient-linear.png`
- **Purpose**: Inline linear-gradient example image.
- **Important symbols/config**: `qbrush.cpp` `QGradient` table (`\inlineimage qgradient-linear.png`).
- **Dependencies**: Paired with conical/radial examples; QDoc image lookup.
- **Integration role**: Documents linear interpolation concept in API reference.
- **Risks**: Mismatch with described start/end behavior could mislead users.
- **Study notes**: PNG `140x128`, RGB.

### `sources/desktop/qtbase/src/gui/doc/images/qgradient-radial.png`
- **Purpose**: Inline radial-gradient example image.
- **Important symbols/config**: `qbrush.cpp` `QGradient` table (`\inlineimage qgradient-radial.png`).
- **Dependencies**: QDoc; linked conceptual set with other gradient types.
- **Integration role**: Visual explanation of radial center-to-edge interpolation.
- **Risks**: Low-level palette image (`colormap`) could render differently across conversions.
- **Study notes**: PNG `140x127`, 8-bit colormap.

### `sources/desktop/qtbase/src/gui/doc/images/qimage-32bit_scaled.png`
- **Purpose**: Pixel-manipulation illustration for 32-bit ARGB docs.
- **Important symbols/config**: Referenced in `qimage.cpp` under Pixel Manipulation (`\inlineimage qimage-32bit_scaled.png`).
- **Dependencies**: QImage docs discussing `setPixel()`, `qRgb()`, `qRgba()`.
- **Integration role**: Explains direct pixel value editing vs indexed mode.
- **Risks**: Wrong labels/colors could contradict API semantics.
- **Study notes**: PNG `284x284`, RGBA.

### `sources/desktop/qtbase/src/gui/doc/images/qimage-8bit_scaled.png`
- **Purpose**: Pixel-manipulation illustration for 8-bit indexed-color docs.
- **Important symbols/config**: Referenced in `qimage.cpp` (`\inlineimage qimage-8bit_scaled.png`).
- **Dependencies**: QImage indexed format + color table narrative.
- **Integration role**: Helps distinguish index-based pixels from 32-bit direct ARGB.
- **Risks**: If image and text diverge, users may misuse `setPixel()`/`setColor()`.
- **Study notes**: PNG `414x284`, RGB.

### `sources/desktop/qtbase/src/gui/doc/images/qimage-scaling.png`
- **Purpose**: Aspect-ratio scaling mode comparison image.
- **Important symbols/config**: Referenced by both `QImage::scaled()` docs (`qimage.cpp`) and `QPixmap::scaled()` docs (`qpixmap.cpp`).
- **Dependencies**: `Qt::IgnoreAspectRatio`, `Qt::KeepAspectRatio`, `Qt::KeepAspectRatioByExpanding`.
- **Integration role**: Shared canonical visual for scaling behavior across APIs.
- **Risks**: High coupling; one broken asset impacts two major docs.
- **Study notes**: PNG `560x122`, RGB.

### `sources/desktop/qtbase/src/gui/doc/images/qlineargradient-pad.png`
- **Purpose**: Shows `PadSpread` behavior for linear gradients.
- **Important symbols/config**: Referenced in `qbrush.cpp` `QLinearGradient` docs table.
- **Dependencies**: `QGradient::Spread` enum docs.
- **Integration role**: Visual mapping from enum values to rendered spread behavior.
- **Risks**: Incorrect edge behavior depiction can cause rendering expectation bugs.
- **Study notes**: PNG `200x294`, RGBA.

### `sources/desktop/qtbase/src/gui/doc/images/qlineargradient-reflect.png`
- **Purpose**: Shows `ReflectSpread` behavior.
- **Important symbols/config**: `qbrush.cpp` `QLinearGradient` docs table.
- **Dependencies**: Same spread-doc set as pad/repeat.
- **Integration role**: Completes spread-method comparison triad.
- **Risks**: If one of three spread images is inconsistent, comparative understanding drops.
- **Study notes**: PNG `200x295`, RGBA.

### `sources/desktop/qtbase/src/gui/doc/images/qlineargradient-repeat.png`
- **Purpose**: Shows `RepeatSpread` behavior.
- **Important symbols/config**: `qbrush.cpp` `QLinearGradient` docs table.
- **Dependencies**: `QGradient::RepeatSpread`.
- **Integration role**: Final member of spread-mode visual docs.
- **Risks**: Filename drift breaks table completeness in generated docs.
- **Study notes**: PNG `199x295`, RGBA.

### `sources/desktop/qtbase/src/gui/doc/images/qmatrix-combinedtransformation.png`
- **Purpose**: Transformation illustration asset by name.
- **Important symbols/config**: No direct basename reference found in current source/doc scans.
- **Dependencies**: Likely conceptual overlap with `QTransform` docs.
- **Integration role**: Appears to be legacy/alternate copy; active docs use `qtransform-combinedtransformation.png`.
- **Risks**: Dead asset bloat or confusion during maintenance.
- **Study notes**: PNG `113x113`, 8-bit colormap; verify whether external docs/tools still reference it.

### `sources/desktop/qtbase/src/gui/doc/images/qmatrix-representation.png`
- **Purpose**: Matrix representation illustration by name.
- **Important symbols/config**: No direct `qmatrix-representation` reference located.
- **Dependencies**: Current `QTransform` docs use `qtransform-representation.png`.
- **Integration role**: Probably stale alias/copy.
- **Risks**: Documentation drift (qmatrix vs qtransform naming) can hide unused files.
- **Study notes**: PNG `210x209`, RGB; candidate for cleanup audit.

### `sources/desktop/qtbase/src/gui/doc/images/qmatrix-simpletransformation.png`
- **Purpose**: Simple transformation illustration by name.
- **Important symbols/config**: No direct match in current source; active docs reference `qtransform-simpletransformation.png`.
- **Dependencies**: Potential historical docs.
- **Integration role**: Likely redundant with `qtransform-*` naming set.
- **Risks**: Orphaned asset risk.
- **Study notes**: PNG `115x114`, 8-bit colormap.

### `sources/desktop/qtbase/src/gui/doc/images/qpainter-affinetransformations.png`
- **Purpose**: Screenshot for affine transform example.
- **Important symbols/config**: Referenced in `qpainter.cpp` Coordinate Transformations section (`\inlineimage qpainter-affinetransformations.png`).
- **Dependencies**: Affine example docs and `QPainter` transform APIs (`rotate/scale/translate/shear`).
- **Integration role**: Demonstrates combined transform effects in practical sample.
- **Risks**: If stale relative to sample output, docs credibility drops.
- **Study notes**: PNG `308x256`, RGB.

### `sources/desktop/qtbase/src/gui/doc/images/qpainter-arc.png`
- **Purpose**: Arc-shape visual for `drawArc()` docs.
- **Important symbols/config**: Referenced in `qpainter.cpp` `drawArc` doc table.
- **Dependencies**: `drawArc(rect, startAngle, spanAngle)` semantics (1/16 degree units).
- **Integration role**: Clarifies arc result vs pie/chord APIs.
- **Risks**: Wrong geometry depiction can cause angle-direction confusion.
- **Study notes**: PNG `83x84`, 8-bit colormap.

### `sources/desktop/qtbase/src/gui/doc/images/qpainter-basicdrawing.png`
- **Purpose**: Screenshot for Basic Drawing example.
- **Important symbols/config**: Referenced in `qpainter.cpp` Drawing section (`\inlineimage qpainter-basicdrawing.png`).
- **Dependencies**: Example app output, QPainter primitive APIs.
- **Integration role**: Entry-point visual for drawing primitives documentation.
- **Risks**: UI drift between example and screenshot.
- **Study notes**: PNG `215x227`, RGB.

### `sources/desktop/qtbase/src/gui/doc/images/qpainter-chord.png`
- **Purpose**: Chord-shape visual for `drawChord()` docs.
- **Important symbols/config**: Referenced in `qpainter.cpp` `drawChord` doc table.
- **Dependencies**: Chord API semantics and relation to arc/pie.
- **Integration role**: Avoids ambiguity in path closure/fill behavior.
- **Risks**: If mislabeled, users may pick wrong primitive.
- **Study notes**: PNG `85x85`, 8-bit colormap.

### `sources/desktop/qtbase/src/gui/doc/images/qpainter-clock.png`
- **Purpose**: Baseline “no transformation” clock image for transform docs.
- **Important symbols/config**: Referenced in both `qpainter.cpp` and `coordsys.qdoc`.
- **Dependencies**: Paired with rotation/scale/translation images and transform narrative.
- **Integration role**: Shared visual baseline for explaining coordinate transforms.
- **Risks**: Cross-file dependency means breakage impacts multiple doc pages.
- **Study notes**: PNG `116x115`, RGB.

