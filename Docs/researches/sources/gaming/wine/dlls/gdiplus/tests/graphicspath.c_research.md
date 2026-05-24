# Research: sources/gaming/wine/dlls/gdiplus/tests/graphicspath.c

Source group: `group-018858-4e3c92acb9c9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/gdiplus/tests/graphicspath.c`

**Purpose**  
Comprehensive Wine unit-test suite for GDI+ `GpPath` behavior. It validates geometry construction, path mutation, bounds computation, flattening, widening, visibility checks, and compatibility with native Windows semantics, including known Wine divergences (`todo_wine`, `broken`).

**Important symbols / configuration**  
- `expect`, `expectf`: assertion helpers for exact status/int and fuzzy float checks.  
- `path_test_t`: expected point/type model, including Wine-vs-native discrepancy metadata (`wine_only_entries_preceding`, `todo`).  
- `_ok_path_fudge` / `ok_path`: core path comparator; checks point count, point coordinates, and `PathPointType` flags with configurable tolerance.  
- `stringify_point_type`: debug formatter for `PathPointType*` flags.  
- Large static expected fixtures (`*_path[]`) encode canonical outputs for each API scenario.  
- `START_TEST(graphicspath)`: enables FP exceptions via `_controlfp_s`, initializes/shuts down GDI+, and runs all test cases.

**Dependencies**  
- Headers: `objbase.h`, `gdiplus.h`, `wine/test.h`, `math.h`.  
- Runtime APIs: GDI+ path/pen/matrix/graphics/image calls (`Gdip*`), Win32 handles (`HDC`, `GetDC`, `ReleaseDC`, `LoadLibraryA`).  
- Wine test framework features: `ok`, `skip`, `todo_wine_if`, `todo_wine`, `broken`, `ARRAY_SIZE`.

**Integration role**  
Acts as a regression/compatibility contract for Wine’s `gdiplus` path implementation. It covers:
- Constructor/destructor and invalid-parameter handling.
- Primitive builders (`Line`, `Line2`, `Bezier`, `Arc`, `Ellipse`, `Rect`, `Polygon`, `Pie`).
- Complex transforms/ops (`ReversePath`, `FlattenPath`, `WarpPath`, `WidenPath`, `AddPathPath`).
- Measurement/hit-testing (`GetPathWorldBounds`, `IsVisiblePathPoint`, `IsOutlineVisiblePathPoint`).
- Edge behavior (degenerate sizes, zero-width pens, empty/single-point paths, cap styles, dashed lines, custom arrow caps).

**Risks / sensitive areas**  
- Floating-point sensitivity and platform differences; many checks rely on fuzz factors and exact expected geometry ordering.  
- Behavior differences between native and Wine are explicitly tracked; some cases are still TODO/broken.  
- Complex widening/cap/warp cases are brittle and likely to regress with geometry algorithm changes.  
- Historical crash-protection scenario in `test_flatten` indicates recursion/stack-overflow risk in flattening pathological Beziers.

**Study notes**  
- Read `_ok_path_fudge` first; it explains how expected-vs-actual matching tolerates Wine/native drift.  
- Treat fixture arrays as executable specifications for GDI+ output topology, not just values.  
- `test_widen` and `test_widen_cap` are the highest-value sections for stroke geometry semantics.  
- `test_worldbounds` and visibility tests clarify transform/page-unit interactions and what should be affected vs ignored.

