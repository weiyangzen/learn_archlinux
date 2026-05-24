# Research: sources/desktop/qtbase/src/gui/doc/images/qpainter-vectordeformation.png

Source group: `group-014292-5173dcfc6dbc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/gui/doc/images/qpainter-text.png`
- **Purpose:** Screenshot for QPainter text rendering docs (`\inlineimage` in `src/gui/painting/qpainter.cpp:5788`).
- **Important config:** PNG, 78×78, RGB, non-interlaced.
- **Dependencies:** Consumed by qdoc doc generation; semantically tied to QPainter text APIs around that section.
- **Integration role:** Visual example for “Text showing Qt Project”.
- **Risks / study notes:** Small resolution can reduce readability in modern docs; verify screenshot still matches current text antialiasing/hinting behavior.

### `sources/desktop/qtbase/src/gui/doc/images/qpainter-translation.png`
- **Purpose:** Translation transform visual (“Clock with translation applied”).
- **Important config:** PNG, 116×115, RGB.
- **Dependencies:** Referenced in both `src/gui/painting/qpainter.cpp:1176` and `src/gui/doc/src/coordsys.qdoc:180`.
- **Integration role:** Shared asset between API doc and coordinate-system guide.
- **Risks / study notes:** Dual references mean rename/removal breaks two doc paths; keep transform direction/origin consistent with textual explanation.

### `sources/desktop/qtbase/src/gui/doc/images/qpainter-vectordeformation.png`
- **Purpose:** Vector deformation example image for QPainter docs.
- **Important config:** PNG, 175×118, RGB.
- **Dependencies:** Referenced at `src/gui/painting/qpainter.cpp:1083`.
- **Integration role:** Demonstrates geometric transform/deformation outcomes.
- **Risks / study notes:** High visual complexity; check it still corresponds to current rendering pipeline and any antialias defaults.

### `sources/desktop/qtbase/src/gui/doc/images/qpainterpath-addellipse.png`
- **Purpose:** Visual for `QPainterPath::addEllipse` docs.
- **Important config:** PNG, 175×141, RGB.
- **Dependencies:** `src/gui/painting/qpainterpath.cpp:1109`.
- **Integration role:** Method-specific reference image in path API docs.
- **Risks / study notes:** Keep shape placement/scale aligned with method parameter semantics shown in nearby text.

### `sources/desktop/qtbase/src/gui/doc/images/qpainterpath-addpolygon.png`
- **Purpose:** Visual for `QPainterPath::addPolygon`.
- **Important config:** PNG, 259×240, RGB.
- **Dependencies:** `src/gui/painting/qpainterpath.cpp:1074`.
- **Integration role:** Method-specific polygon behavior illustration.
- **Risks / study notes:** Larger canvas than neighboring assets; verify consistent style/background with other `qpainterpath-*` figures.

### `sources/desktop/qtbase/src/gui/doc/images/qpainterpath-addrectangle.png`
- **Purpose:** Visual for `QPainterPath::addRect`/rectangle addition.
- **Important config:** PNG, 179×144, RGB.
- **Dependencies:** `src/gui/painting/qpainterpath.cpp:1027`.
- **Integration role:** Primitive path-construction image.
- **Risks / study notes:** Ensure corner/axis alignment reflects actual API output (especially pen join/cap side effects if shown).

### `sources/desktop/qtbase/src/gui/doc/images/qpainterpath-addtext.png`
- **Purpose:** Visual for `QPainterPath::addText` (“Qt text with baseline position”).
- **Important config:** PNG, 201×173, RGB.
- **Dependencies:** `src/gui/painting/qpainterpath.cpp:1162`.
- **Integration role:** Clarifies text baseline behavior in path creation.
- **Risks / study notes:** Baseline visuals are easy to drift from code examples; revalidate if font metrics/rendering changed.

### `sources/desktop/qtbase/src/gui/doc/images/qpainterpath-arcto.png`
- **Purpose:** Visual for arc insertion (`arcTo`) behavior.
- **Important config:** PNG, 225×177, RGB.
- **Dependencies:** `src/gui/painting/qpainterpath.cpp:908`.
- **Integration role:** Method-level geometric interpretation aid.
- **Risks / study notes:** Arc direction/angle interpretation is error-prone; confirm clockwise/counterclockwise depiction matches docs.

### `sources/desktop/qtbase/src/gui/doc/images/qpainterpath-construction.png`
- **Purpose:** Overview figure for painter-path construction flow.
- **Important config:** PNG, 100×100, RGB.
- **Dependencies:** `src/gui/painting/qpainterpath.cpp:201`.
- **Integration role:** Early conceptual anchor before per-method details.
- **Risks / study notes:** Very small asset; readability and label clarity are likely the main maintenance concern.

### `sources/desktop/qtbase/src/gui/doc/images/qpainterpath-cubicto.png`
- **Purpose:** Visual for cubic Bézier path segment (`cubicTo`).
- **Important config:** PNG, 186×162, RGB.
- **Dependencies:** `src/gui/painting/qpainterpath.cpp:781`.
- **Integration role:** Explains control-point-based curve shape.
- **Risks / study notes:** Control-point meaning must match prose/math; verify if nearby formulas/examples changed.

### `sources/desktop/qtbase/src/gui/doc/images/qpainterpath-demo.png`
- **Purpose:** Screenshot for “Vector Deformation application” in painter-path docs.
- **Important config:** PNG, 231×304, RGBA.
- **Dependencies:** `src/gui/painting/qpainterpath.cpp:295`.
- **Integration role:** Full-application example vs primitive method image.
- **Risks / study notes:** App screenshots age quickly (UI/theme drift); refresh if example app visuals changed.

### `sources/desktop/qtbase/src/gui/doc/images/qpainterpath-example.png`
- **Purpose:** Screenshot for “Painter Paths application”.
- **Important config:** PNG, 229×303, RGBA.
- **Dependencies:** `src/gui/painting/qpainterpath.cpp:294`.
- **Integration role:** Companion to `qpainterpath-demo.png` for higher-level usage context.
- **Risks / study notes:** Keep pairing coherent with demo screenshot so users can map narrative to UI.

### `sources/desktop/qtbase/src/gui/doc/images/qpen-bevel.png`
- **Purpose:** Bevel join style visual.
- **Important config:** PNG, 157×295, RGB.
- **Dependencies:** `src/gui/painting/qpen.cpp:146`; also mirrored in `src/corelib/global/qnamespace.qdoc:508`.
- **Integration role:** Shared reference for pen join enumeration docs.
- **Risks / study notes:** Cross-file doc reuse means inconsistencies propagate; verify terminology (“Bevel join” vs “Beveled corner join”) stays aligned.

### `sources/desktop/qtbase/src/gui/doc/images/qpen-custom.png`
- **Purpose:** Custom dash pattern visual.
- **Important config:** PNG, 196×118, RGB.
- **Dependencies:** `src/gui/painting/qpen.cpp:77,482`; `src/corelib/global/qnamespace.qdoc:449`.
- **Integration role:** Demonstrates non-built-in pen dash style.
- **Risks / study notes:** Must stay consistent with documented dash pattern units/scaling behavior.

### `sources/desktop/qtbase/src/gui/doc/images/qpen-dash.png`
- **Purpose:** Dashed line style visual.
- **Important config:** PNG, 195×118, RGB.
- **Dependencies:** `src/gui/painting/qpen.cpp:68`; `src/corelib/global/qnamespace.qdoc:440`.
- **Integration role:** Core enum-style illustration for `Qt::PenStyle`.
- **Risks / study notes:** Baseline style sample should remain visually distinct from dash-dot variants.

### `sources/desktop/qtbase/src/gui/doc/images/qpen-dashdot.png`
- **Purpose:** Dash-dot style visual.
- **Important config:** PNG, 195×118, RGB.
- **Dependencies:** `src/gui/painting/qpen.cpp:75`; `src/corelib/global/qnamespace.qdoc:447`.
- **Integration role:** Pen style differentiation figure.
- **Risks / study notes:** Ensure visual cadence clearly differs from dash and dash-dot-dot.

### `sources/desktop/qtbase/src/gui/doc/images/qpen-dashdotdot.png`
- **Purpose:** Dash-dot-dot style visual.
- **Important config:** PNG, 196×118, RGB.
- **Dependencies:** `src/gui/painting/qpen.cpp:76`; `src/corelib/global/qnamespace.qdoc:448`.
- **Integration role:** Completes standard dash family examples.
- **Risks / study notes:** Keep spacing/segment proportions synchronized with actual style constants.

### `sources/desktop/qtbase/src/gui/doc/images/qpen-dashpattern.png`
- **Purpose:** Table/row visual for dash pattern documentation.
- **Important config:** PNG, 192×144, RGBA.
- **Dependencies:** `src/gui/painting/qpen.cpp:533` (`\row \li \inlineimage ...`).
- **Integration role:** Supports pattern explanation in tabular docs.
- **Risks / study notes:** Since used in table context, mismatched dimensions can hurt layout; verify qdoc rendering in HTML/PDF outputs.

### `sources/desktop/qtbase/src/gui/doc/images/qpen-demo.png`
- **Purpose:** Screenshot for “Path Stroking application with pen options”.
- **Important config:** PNG, 358×350, RGBA.
- **Dependencies:** `src/gui/painting/qpen.cpp:177`.
- **Integration role:** End-to-end usage demo beyond static line-style swatches.
- **Risks / study notes:** Highest drift risk (UI controls/options evolve); prioritize refresh when example app changes.

### `sources/desktop/qtbase/src/gui/doc/images/qpen-dot.png`
- **Purpose:** Dotted line style visual.
- **Important config:** PNG, 194×118, RGB.
- **Dependencies:** `src/gui/painting/qpen.cpp:69`; `src/corelib/global/qnamespace.qdoc:441`.
- **Integration role:** Basic `Qt::DotLine` style example.
- **Risks / study notes:** Dot spacing should remain representative across device pixel ratios and default pen widths.

### `sources/desktop/qtbase/src/gui/doc/images/qpen-flat.png`
- **Purpose:** Flat cap style visual.
- **Important config:** PNG, 151×123, **8-bit colormap** (palette), non-interlaced.
- **Dependencies:** `src/gui/painting/qpen.cpp:117`; `src/corelib/global/qnamespace.qdoc:481`.
- **Integration role:** Cap-style comparison asset.
- **Risks / study notes:** Palette-based PNG differs from the mostly RGB/RGBA set; if tooling expects uniform color type, this can be a subtle pipeline edge case.

