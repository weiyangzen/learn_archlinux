# Research: sources/gaming/wine/dlls/gdiplus/graphicspath.c

Source group: `group-018852-f9350fc2d241`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/gdiplus/graphicspath.c`

- **Purpose**
  - Implements Wine’s GDI+ `GpPath` behavior: path construction, mutation, query, flattening, widening (stroke-to-fill conversion), bounds calculation, hit testing, serialization helper, and text-to-outline conversion.
  - Acts as a compatibility layer for many `Gdip*Path*` APIs expected by Windows/GDI+ callers.

- **Important symbols / configuration**
  - Core helpers: `extend_current_figure`, `add_closed_figure`, `path_list_to_path`, `remove_repeated_points`.
  - Temporary linked-list geometry model: `path_list_node_t` and helpers (`init_path_list`, `add_path_list_node`, `free_path_list`) used heavily by flatten/widen flows.
  - Curve processing:
    - `flatten_bezier` (iterative job-list subdivision with flatness test).
    - `GdipFlattenPath` (converts beziers to line segments, optional matrix transform first).
  - Widening/stroking:
    - `GdipWidenPath`, with subroutines `widen_open_figure`, `widen_closed_figure`, `widen_dashed_figure`, `widen_joint`, `widen_cap`, `add_anchor`.
    - Uses pen attributes (`join`, `dash`, `caps`, `miterlimit`, `unit`, custom caps).
  - Text outlines: `GdipAddPathString` + `format_string_callback` using `GetGlyphOutlineW(..., GGO_BEZIER, ...)`.
  - Serialization helper: `write_path_data` with `struct path_header`, `FLAGS_INTPATH`, integer-path compaction via `is_integer_path`.
  - Constants/macros: `SQRT3`, `FLAGS_INTPATH`, and many `PathPointType*` flags.

- **Dependencies**
  - Internal Wine/GDI+ internals from `gdiplus_private.h` (e.g., `lengthen_path`, `arc2polybezier`, `calc_curve_bezier`, `gdip_format_string`, matrix/graphics helpers, custom cap structures).
  - Win32/GDI APIs: `GetGlyphOutlineW`, `CreateCompatibleDC`, `CreateFontIndirectW`, `GetTextMetricsW`, `PtInRegion`, etc.
  - Wine list/debug infra: `struct list`, `LIST_FOR_EACH_ENTRY`, `WINE_DEFAULT_DEBUG_CHANNEL(gdiplus)`.

- **Integration role**
  - Central geometry engine for path operations used by rendering, hit testing, region creation, and pen stroking across gdiplus.
  - Bridges high-level GDI+ API calls (arcs, lines, curves, polygons, text) into normalized path point/type buffers used elsewhere.

- **Risks / correctness concerns**
  - Multiple `FIXME`/`NotImplemented` paths (`GdipWarpPath`, `GdipWindingModeOutline`, partial join/cap/dash/compound handling) indicate compatibility gaps.
  - Numerical robustness risks in geometric code (flatness heuristics, miter math, segment-length divisions).
  - Some behavior intentionally approximates Windows (“TODO quality criteria”, conservative world-bounds inflation), so fidelity edge cases likely.
  - Error handling is mostly careful, but some APIs have surprising returns (e.g., certain invalid rectangle counts returning `OutOfMemory` for negative count).

- **Study notes**
  - Path semantics hinge on `path->newfigure` and `PathPointTypeStart/Line/Bezier/CloseSubpath`; many API behaviors are defined by these flags.
  - Flatten-then-widen is the key pipeline for outline visibility and stroke expansion (`GdipIsOutlineVisiblePathPoint` clones, widens, then fill-hit-tests).
  - Text path generation is glyph-outline based (not raster), with post-adjustment for string vertical alignment (`StringAlignmentCenter/Far`).
  - `remove_repeated_points` is important pre-widen cleanup to avoid degenerate geometry.

