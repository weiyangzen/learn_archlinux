# Research: sources/gaming/wine/dlls/d2d1/geometry.c

Source group: `group-018598-18352626cb09`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/d2d1/geometry.c`

**Purpose**
- Core Direct2D geometry implementation for Wine: path ingestion, curve/arc handling, hit-testing, simplification, tessellation, area computation, and COM interface plumbing.
- Builds GPU-friendly internal buffers (`fill.*`, `outline.*`) from high-level geometry commands (`ID2D1GeometrySink`).
- Implements multiple geometry object types in one unit: path, ellipse, rectangle, rounded rectangle, transformed geometry, geometry group, and geometry realization.

**Important symbols and configuration**
- Figure/segment state:
- `D2D_FIGURE_FLAG_CLOSED`, `D2D_FIGURE_FLAG_HOLLOW`
- `enum d2d_vertex_type` (`LINE`, `BEZIER`, `SPLIT_BEZIER`, `END`)
- `enum d2d_segment_type` (lines, quadratic/cubic beziers, arcs)
- Robust predicates and numeric controls:
- `D2D_FP_EPS`, Shewchuk-style expansion arithmetic helpers (`d2d_fp_*`)
- `d2d_point_ccw()` and `d2d_cdt_incircle()` for robust orientation/incircle tests
- Triangulation and topology:
- `struct d2d_cdt`, `struct d2d_cdt_edge`, quad-edge style navigation helpers
- Divide-and-conquer Delaunay triangulation (`d2d_cdt_triangulate`) + constrained edge insertion
- Path lifecycle/state machine via sink callbacks:
- `BeginFigure`/`Add*`/`EndFigure`/`Close`
- On `Close`: self-intersection split -> bezier conflict resolution -> triangulation
- Notable constants/behavior:
- Identity transform fallback (`identity`)
- i386-specific FPU precision tweak around triangulation (`_controlfp(_PC_24, ...)`)
- Fill rule handling (`ALTERNATE` vs winding score behavior)

**Dependencies**
- Internal Wine D2D helpers from `d2d1_private.h` (`d2d_array_reserve`, point/matrix utils, logging).
- COM-style Direct2D interfaces (`ID2D1*` vtables and method contracts).
- C runtime/math (`qsort`, `bsearch`, `memmove`, `sqrtf`, `atan2f`, etc.).

**Integration role**
- Acts as the geometry engine behind Direct2D objects exposed by Wine.
- Converts streamed path commands into:
- Topology for fill tessellation (`fill.vertices`, `fill.faces`, curve-specific fill vertices)
- Stroke/outline meshes (`outline.vertices/faces`, curve-outline variants)
- Supplies shared behavior for higher-level APIs: `Simplify`, `Tessellate`, `ComputeArea`, `FillContainsPoint`, `StrokeContainsPoint`, `Stream`.
- Composite objects (`TransformedGeometry`, `GeometryGroup`) delegate/forward to underlying path geometry behavior.

**Risks and limitations**
- Several API methods are stubs (`E_NOTIMPL`) across geometry types (`Widen`, `CompareWithGeometry`, `Outline`, length/point-at-length variants, some bounds helpers).
- Known approximation debt:
- Explicit `FIXME` paths approximating cubic behavior via quadratic representation in some flows.
- Complexity/perf risks:
- Self-intersection is mostly all-pairs (`O(n^2)`) with recursive bezier-bezier subdivision.
- Recursive routines (`d2d_point_on_bezier_segment`, flattening, intersection subdivision) may be deep on pathological inputs.
- Numerical sensitivity:
- Robust predicates are present, but mixed with heuristic/approximate steps; edge cases can still be fragile.
- Ownership/aliasing complexity:
- `TransformedGeometry` and `GeometryGroup` share internal fill/outline buffers from source/path objects and rely on careful release logic to avoid double-free.

**Study notes**
- Best reading path:
- Sink ingestion (`d2d_geometry_sink_*`) -> figure materialization (`d2d_figure_produce_vertices`) -> `Close()` pipeline.
- Then triangulation path (`d2d_path_geometry_triangulate`, constrained insertion, face generation).
- Then query APIs (`GetBounds`, `FillContainsPoint`, `StrokeContainsPoint`, `Simplify`, `Tessellate`, `ComputeArea`).
- Pay attention to `vertex_types` and `bezier_controls` indexing rules; many algorithms depend on synchronized vertex/control offsets.
- Verify behavior under:
- Degenerate segments, duplicate vertices, hollow figures, near-collinear inputs, non-uniform transforms.

