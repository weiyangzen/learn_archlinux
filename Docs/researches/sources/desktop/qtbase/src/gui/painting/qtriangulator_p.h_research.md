# Research: sources/desktop/qtbase/src/gui/painting/qtriangulator_p.h

Source group: `group-014380-f54c4168e823`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/gui/painting/qtriangulator.cpp`

**Purpose**
Implements Qt’s internal polygon/path triangulation and polyline extraction pipeline, converting `QVectorPath`/`QPainterPath` into indexed vertex buffers for rasterization.

**Important symbols/configuration**
- `Q_FIXED_POINT_SCALE = 32`: all geometry is quantized to 1/32 grid, triangulated in integer space, then scaled back.
- `QTriangulator<T>` (`T = quint16/quint32`) with 3-stage decomposition:
  - `ComplexToSimple`: resolve self-intersections, split/cancel edges, rebuild simple loops.
  - `SimpleToMonotone`: decompose simple polygons into y-monotone pieces (sweep-line + helpers/diagonals).
  - `MonotoneToTriangles`: stack-based triangulation of monotone polygons.
- Geometry helpers:
  - `QPodPoint`, `qCross`, `qPointDistanceFromLine`
  - `QFraction`, `qCompareFractions`, `QIntersectionPoint` for exact-ish intersection ordering.
- Internal structures:
  - `QMaxHeap` (intersection queue), `QInt64Set` (processed edge-pair dedupe), `QRBTree<int>` (sweep status).
- Fill behavior controlled by `QVectorPath` hints (`OddEvenFill`, `WindingFill`, non-convex flags).

**Dependencies**
- Qt GUI/Core internals: `QVectorPath`, `QPainterPath`, `QBezier`, `QDataBuffer`, `QRBTree`, `QBitArray`, `QTransform`.
- Public outputs defined in `qtriangulator_p.h` (`QTriangleSet`, `QPolylineSet`).

**Integration role**
Core geometry backend used by exported helpers `qTriangulate(...)` and `qPolyline(...)`; bridges high-level painter paths to low-level indexed primitives for rendering backends.

**Risks**
- Precision/robustness: explicit assumptions around coordinate bit width (comments note ~21-bit paths; TODO for wider).
- Quantization can alter tiny features/topology near grid boundaries.
- Degenerate/inconsistent polygons trigger warning paths (`qWarning("Inconsistent polygon...")`), so malformed input may produce non-ideal output.
- Complex intersection handling is algorithmically dense and maintenance-sensitive.

**Study notes**
Trace call flow from `initialize(...)` → `triangulate()/polyline()` → stage classes. Focus on sweep-line invariants (`edgeList`, event ordering, helper vertices) and where fill rules prune/cancel edges.

---

## `sources/desktop/qtbase/src/gui/painting/qtriangulator_p.h`

**Purpose**
Internal interface for triangulation/polyline results and entry points; not stable public API.

**Important symbols/configuration**
- `QVertexIndexVector`: tagged storage for either `QList<quint32>` or `QList<quint16>`.
- `QTriangleSet`: flat vertex array + triangle index vector.
- `QPolylineSet`: flat vertex array + index vector with `-1` separators.
- Overloads:
  - `qTriangulate(const qreal* polygon, ...)`
  - `qTriangulate(const QVectorPath&, ...)`
  - `qTriangulate(const QPainterPath&, ...)`
  - `qPolyline(...)`
- Documented 1/32 quantization behavior and `lod` curve subdivision parameter.

**Dependencies**
- `QVectorPath` (hints and path abstraction), `QPainterPath`, `QTransform`, Qt containers.

**Integration role**
Defines the contract consumed/produced by `qtriangulator.cpp`; used by painting internals that need indexed geometry buffers.

**Risks**
- `QVertexIndexVector::t` must be set via `setData*()` before reads; misuse would be undefined.
- `QList`-based storage implies allocation/copy costs for large meshes.

**Study notes**
Read this first to understand expected output layout and index-type switching before diving into algorithmic implementation.

---

## `sources/desktop/qtbase/src/gui/painting/qvectorpath_p.h`

**Purpose**
Internal path abstraction (`QVectorPath`) used across Qt paint engine internals, including triangulation input.

**Important symbols/configuration**
- `QVectorPath::Hint` bitmask:
  - shape class flags (`AreaShapeMask`, `NonConvexShapeMask`, `CurvedShapeMask`, etc.)
  - fill rules (`OddEvenFill`, `WindingFill`)
  - closure semantics (`ImplicitClose`, `ExplicitOpen`)
  - cache hints (`ShouldUseCacheHint`, `IsCachedHint`).
- `polygonFlags(QPaintEngine::PolygonDrawMode)` maps draw modes to hint sets.
- Path cache support via `CacheEntry` linked list per `QPaintEngineEx`.
- Utility detection (`isRect`) and conversion hook `qtVectorPathForPath(const QPainterPath&)`.

**Dependencies**
- Paint engine internals (`qpaintengine_p.h`, `qstroker_p.h`, `qpainter_p.h`), `QPainterPath`.

**Integration role**
`qtriangulator.cpp` reads `hints()`, `points()`, `elements()` and may flatten curves based on this representation.

**Risks**
- Internal mutable state/caching (`mutable m_hints`, `m_cache`) requires lifecycle discipline.
- Hint correctness matters: wrong flags can select wrong triangulation/fill behavior.

**Study notes**
For triangulation behavior, the key part is hint semantics and element/point layout; cache machinery is secondary unless debugging engine-side reuse.

---

## `sources/desktop/qtbase/src/gui/painting/webgradients.cpp`

**Purpose**
Auto-generated lookup tables for preset gradients (`QGradient::Preset`): stop lists and associated gradient geometry data.

**Important symbols/configuration**
- `qt_preset_gradient_stops(QGradient::Preset)`:
  - giant `switch` returning `QList<QGradientStop>` via `Q_ARRAY_LITERAL`.
- `qt_preset_gradient_data[]`:
  - static constexpr per-preset coordinate tuples (`QGradient::QGradientData`).
- Guard assertions/unreachable handling:
  - `Q_ASSERT(preset < QGradient::NumPresets)`, `Q_UNREACHABLE()`.

**Dependencies**
- `QGradient`, `QGradientStop`, `QColor`, Qt container macros/types.
- Generated by external tool (`gradientgen`), not hand-maintained.

**Integration role**
Provides deterministic built-in gradient presets used by Qt gradient APIs/rendering components.

**Risks**
- Enum-order coupling: preset enum and table/switch must stay aligned.
- As generated data, manual edits are discouraged; regeneration pipeline must be trusted.
- File size impacts compile time/readability but not algorithmic complexity.

**Study notes**
Treat as data asset, not algorithmic code. If behavior is wrong, inspect generator inputs/tooling rather than patching this file directly.

