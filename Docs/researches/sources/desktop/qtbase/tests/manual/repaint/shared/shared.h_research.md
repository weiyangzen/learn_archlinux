# Research: sources/desktop/qtbase/tests/manual/repaint/shared/shared.h

Source group: `group-017273-75662479876a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/manual/repaint/shared/shared.h`

### Purpose
Defines `StaticWidget`, a small interactive `QWidget` used in manual repaint testing. It is designed to trigger and visualize partial repaints around mouse interaction points.

### Important symbols / configuration
- `class StaticWidget : public QWidget`
- State:
  - `int hue` (default `200`)
  - `bool pressed` (default `false`)
- Widget attributes set in constructor:
  - `Qt::WA_StaticContents`
  - `Qt::WA_OpaquePaintEvent`
- `updatePattern(QPoint pos)`:
  - Builds 4 checkerboard-offset `QRect`s around cursor.
  - Calls `update(rect)` for each rect (current path), with optional disabled `QRegion` path via `useRegion = false`.
- Mouse handlers:
  - `mousePressEvent`: sets `pressed=true`, triggers `updatePattern`.
  - `mouseMoveEvent`: while pressed, continuously triggers `updatePattern`.
  - `mouseReleaseEvent`: sets `pressed=false`.
- `paintEvent(QPaintEvent *e)`:
  - Logs repaint rect (`qDebug()`).
  - Fills only `e->rect()` with HSV color; hue changes based on `pressed`.
  - Draws white grid lines every 20 px within repaint rect.
  - Uses function-static `color` cycling each repaint.

### Dependencies
- Qt GUI/Core types:
  - `QWidget`, `QPainter`, `QMouseEvent`, `QDebug`
  - Also uses `QRect`, `QRegion`, `QColor`, `QPen`, `QPaintEvent`, `QResizeEvent` (indirectly via Qt headers).
- Requires Qt meta-object support (`Q_OBJECT`).

### Integration role
Likely shared helper widget for manual repaint test binaries under `tests/manual/repaint/...`. It provides deterministic, localized repaint behavior to observe update-region handling, paint clipping, and visual artifacts.

### Risks / caveats
- `qDebug()` in every `paintEvent` can heavily affect timing/perf and repaint behavior during manual diagnostics.
- `static int color` in `paintEvent` is global across all `StaticWidget` instances, coupling visual state between instances.
- `useRegion` is hardcoded `false`; region-based path is present but not exercised unless edited.
- `resizeEvent` ignores event details (commented debug only), so no resize-specific logic exists.

### Study notes
- This file is a good example of testing incremental repaint correctness:
  - `update(rect)` granularity
  - paint clipping to `QPaintEvent::rect()`
  - impact of `WA_StaticContents` + `WA_OpaquePaintEvent`
- Compare behavior by toggling `useRegion` to evaluate per-rect updates vs merged region updates.

