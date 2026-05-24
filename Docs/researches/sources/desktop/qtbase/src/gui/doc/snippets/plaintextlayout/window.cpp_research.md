# Research: sources/desktop/qtbase/src/gui/doc/snippets/plaintextlayout/window.cpp

Source group: `group-014309-d44b4175aedb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/gui/doc/snippets/plaintextlayout/window.cpp`

**Purpose**
- Documentation snippet showing how to use `QTextLayout` for manual line layout with non-rectangular constraints.
- Demonstrates wrapping text to fit around a circular shape by computing per-line left offset and width.

**Important symbols / configuration**
- `plaintextlayout::Window : QWidget`
  - Overrides `paintEvent(QPaintEvent *event)`.
  - Holds `QFont font; QString text;`.
- Core layout objects:
  - `QTextLayout textLayout(text, font);`
  - `QFontMetrics fm(font);`
  - `QTextLine line = textLayout.createLine();`
- Geometry controls:
  - `margin = 10`
  - `radius = min(width/2, height/2) - margin`
  - Per-line x-offset via circle equation:
    - `sqrt(radius^2 - (radius - y)^2)` at top and bottom of line band.
- Rendering:
  - `textLayout.draw(...)` for text.
  - `drawEllipse(...)` to visualize the circle region.

**Dependencies**
- Qt GUI classes: `QWidget`, `QPainter`, `QTextLayout`, `QTextLine`, `QFontMetrics`, `QBrush`, `QPen`, `QRectF`, `QPointF`.
- Math functions/macros: `pow`, `qMin`, `qMax`.
- Event is intentionally ignored via `Q_UNUSED(event)`.

**Integration role**
- Lives under `doc/snippets`, so this is example/reference code rather than production widget logic.
- Useful as a pattern for custom text flow in Qt painting pipelines.

**Risks / caveats**
- `font` and `text` are member fields but not initialized in this snippet; behavior depends on external setup.
- `radius` can become small/negative on tiny widgets; clamping avoids some issues but layout quality may degrade.
- Uses `pow(..., 0.5)` instead of `sqrt`, and does repeated power calls per line (fine for docs, suboptimal for heavy rendering).
- Manual `painter.begin(this)/end()` is error-prone compared with stack-constructed `QPainter painter(this)`.
- `QPaintEvent *event` unused; acceptable for sample but not always ideal in optimized painting code.

**Study notes**
- Key learning pattern: call `beginLayout()`, iteratively `createLine()`, set each line’s width/position, then `endLayout()`.
- The example effectively creates a text exclusion zone by shrinking line widths based on intersection with a circle.
- Good reference for understanding low-level text layout control beyond `QTextEdit`/`QLabel` defaults.

