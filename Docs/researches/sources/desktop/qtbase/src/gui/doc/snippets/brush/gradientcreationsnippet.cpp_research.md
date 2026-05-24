# Research: sources/desktop/qtbase/src/gui/doc/snippets/brush/gradientcreationsnippet.cpp

Source group: `group-014297-4bb4ac41c641`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/gui/doc/snippets/brush/brush.cpp`

### Purpose
Demonstration snippet for Qt documentation showing how to create and configure two gradient types (`QLinearGradient`, `QRadialGradient`) with color stops.

### Important symbols / configuration
- `QLinearGradient linearGrad(QPointF(100, 100), QPointF(200, 200))`
  - Defines gradient vector from start to end point.
  - `setColorAt(0, Qt::black)`, `setColorAt(1, Qt::white)` creates a black-to-white ramp.
- `QRadialGradient radialGrad(QPointF(100, 100), 100)`
  - Center at `(100,100)`, radius `100`.
  - Stops at `0` (red), `0.5` (blue), `1` (green).
- Snippet tags `//! [0]` and `//! [1]`
  - Documentation extraction anchors; structure matters for doc tooling.

### Dependencies
- Includes `<QLinearGradient>`.
- Uses `QPointF`, `Qt::GlobalColor`, and `QRadialGradient` (likely available transitively in this doc/snippet context).

### Integration role
- Lives under `doc/snippets`; intended for docs/examples, not runtime feature logic.
- Likely consumed by Qt doc generation pipeline that extracts tagged regions.

### Risks / caveats
- Transitive include reliance (`QRadialGradient` not directly included) can be fragile if header relationships change.
- Hardcoded coordinates/radius are pedagogical, not device-/DPI-aware.
- No rendering usage shown; readers must infer how to apply gradients (e.g., via `QBrush`/`QPainter`).

### Study notes
- Good minimal reference for gradient stop API shape.
- Compare with snippets that actually paint, to understand visual output and coordinate spaces.

---

## FILE: `sources/desktop/qtbase/src/gui/doc/snippets/brush/gradientcreationsnippet.cpp`

### Purpose
Shows creation of a radial gradient and immediate wrapping into `QBrush`, emphasizing gradient-as-brush workflow.

### Important symbols / configuration
- `QRadialGradient gradient(50, 50, 50, 50, 50)`
  - Center/focal/radius form in scalar coordinates.
- `setColorAt(0, QColor::fromRgbF(0, 1, 0, 1))`
  - Opaque green at center.
- `setColorAt(1, QColor::fromRgbF(0, 0, 0, 0))`
  - Fully transparent black at edge.
- `QBrush brush(gradient)`
  - Converts gradient definition into paintable brush object.
- Snippet tag `//! [0]` for doc extraction.

### Dependencies
- Includes `<QBrush>`.
- Uses `QRadialGradient` and `QColor` (again likely available via transitive includes in snippet builds).

### Integration role
- Documentation snippet for Qt GUI painting docs, specifically gradient brush setup.
- Supports teaching of alpha-enabled gradients and brush construction.

### Risks / caveats
- Same transitive-include fragility risk for directly used types not explicitly included.
- Transparent edge behavior depends on composition/render context; snippet omits that context.
- Numeric literals are fixed demo values, not parameterized for reusable drawing code.

### Study notes
- Useful example for soft/fade effects via alpha at outer stop.
- Follow-up study: how `QBrush` with radial gradient behaves under transforms and different spread modes.

