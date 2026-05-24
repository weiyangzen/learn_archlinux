# Research: sources/desktop/qtbase/tests/auto/widgets/effects/qgraphicseffect/tst_qgraphicseffect.cpp

Source group: `group-016713-70e5f8ddcb5d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/widgets/effects/qgraphicseffect/BLACKLIST`

**Purpose**
- Declares an expected test exclusion: test function `draw` is blacklisted on `wayland`.

**Important symbols/configuration**
- `[draw]` section maps to the `draw()` test slot in `tst_qgraphicseffect.cpp`.
- `wayland` marks platform/backend-specific instability or known failure.

**Dependencies**
- Qt test blacklist mechanism (parsed by Qt test runner infrastructure).

**Integration role**
- Keeps CI signal usable by suppressing a known backend-specific failure while retaining coverage elsewhere.

**Risks**
- Can hide real regressions on Wayland if left indefinitely.
- Scope is function-level, so only part of suite is skipped, but still reduces backend confidence.

**Study notes**
- Trace historical reason for Wayland skip before removing; likely render timing/compositor differences in repaint assertions.


## FILE: `sources/desktop/qtbase/tests/auto/widgets/effects/qgraphicseffect/CMakeLists.txt`

**Purpose**
- Builds and registers `tst_qgraphicseffect` as an internal Qt auto test.

**Important symbols/configuration**
- Standalone test bootstrap path when not building full Qt (`Qt6BuildInternals`, `STANDALONE_TEST`).
- `qt_internal_add_test(tst_qgraphicseffect ...)` with source `tst_qgraphicseffect.cpp`.
- Links both public and private Qt modules:
  - `Qt::CorePrivate`, `Qt::Gui`, `Qt::GuiPrivate`, `Qt::Widgets`, `Qt::WidgetsPrivate`.

**Dependencies**
- CMake >= 3.16 in standalone mode.
- Qt internal/private APIs (explicit private library linkage).

**Integration role**
- Places this test in QtBase widget/effects test matrix, including private-API behavior checks not suitable for external consumers.

**Risks**
- Private API linkage makes the test sensitive to internal refactors.
- Standalone/non-standalone branching can drift if build internals change.

**Study notes**
- Private link targets indicate tests intentionally validate internals (cache invalidation, source flags) beyond public API semantics.


## FILE: `sources/desktop/qtbase/tests/auto/widgets/effects/qgraphicseffect/tst_qgraphicseffect.cpp`

**Purpose**
- End-to-end behavioral suite for `QGraphicsEffect` and built-in effects (`QGraphicsColorizeEffect`, `QGraphicsDropShadowEffect`) across `QGraphicsItem`/`QGraphicsScene`/`QGraphicsView`.

**Important symbols/configuration**
- Test fixture: `tst_QGraphicsEffect` with slots covering enablement, source attachment, bounds, repaint/caching, opacity inheritance, clipping, and no-contents behavior.
- Helper classes:
  - `CustomItem` (`QGraphicsRectItem`): records repaint count, painter/style-option pointers.
  - `CustomEffect` (`QGraphicsEffect`): custom margin-based `boundingRectFor`, draw passthrough, `sourceChanged` flag aggregation.
  - `PixmapItemEffect`: validates `sourcePixmap()` behavior in logical vs device coordinates.
  - `DeviceEffect`: draws via device-coordinate pixmap and reset world transform.
  - `MyGraphicsItem` (`QGraphicsWidget`): paint counter for cache invalidation scenarios.
- Internal dependency: `#include <private/qgraphicseffect_p.h>`.
- Async/render synchronization patterns: `QTRY_*`, `qWaitForWindowExposed`, `processEvents`, `sendPostedEvents`.
- Pixel-exact validation in `grayscale()`, `colorize()`, `dropShadowClipping()`; color-depth guard (`primaryScreen()->depth() < 24` → `QSKIP`).

**Dependencies**
- Qt Test Widgets stack (`QtTest/QtTestWidgets`), Qt Widgets/Graphics View framework, Qt GUI painting primitives.
- Runtime GUI environment with window exposure support.

**Integration role**
- Regression net for graphics-effect lifecycle and caching contracts:
  - source attach/detach ownership (`QPointer` deletion checks),
  - repaint triggers on geometry/effect changes,
  - effect/source interaction and opacity propagation,
  - coordinate-space correctness for pixmap extraction,
  - cache invalidation on child visibility and geometry changes.

**Risks**
- Flakiness potential from timing/event-loop dependence (`QTRY_*`, waits, exposure).
- Backend/display variability:
  - explicit Wayland blacklist for `draw`,
  - pixel-value assertions can vary by rendering backend/precision.
- Uses private headers, so internal API changes can break tests even if public behavior is stable.
- Some checks assume deterministic paint counts (`== 1`) and may be brittle under platform differences.

**Study notes**
- `draw()` is central for repaint contract coverage and aligns with blacklist entry.
- `boundingRect2()` is key for clipped-children semantics and nested effect composition.
- `deviceCoordinateTranslateCaching()` and `inheritOpacity()` specifically probe cache invalidation boundaries (transform translation should not repaint source; parent opacity change should).
- `itemHasNoContents()` validates effect updates still render via children when parent has `ItemHasNoContents`.

