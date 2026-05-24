# Research: sources/desktop/gtk/gsk/gskcopypasteutilsprivate.h

Source group: `group-010492-f28410ec5cf0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/gsk/gskcontour.c`
**Purpose**
- Internal contour geometry engine for GSK paths.
- Implements a vtable-style polymorphic `GskContour` API plus concrete contour types: standard, circle, rect, rounded-rect.

**Important symbols/config**
- Core abstraction: `struct _GskContourClass` with ops for bounds, winding, closest point, tangent/curvature, segment extraction, length parametrization, equality.
- Concrete classes:
  - `GSK_STANDARD_CONTOUR_CLASS` (`GskStandardContour`)
  - `GSK_CIRCLE_CONTOUR_CLASS` (`GskCircleContour`)
  - `GSK_RECT_CONTOUR_CLASS` (`GskRectContour`)
  - `GSK_ROUNDED_RECT_CONTOUR_CLASS` (`GskRoundedRectContour`)
- Key helpers:
  - `convert_to_standard_contour()`
  - `contour_get_closest_point()` fallback via `foreach`
  - `contour_add_segment()` partial-curve extraction
  - adaptive measure sampling in `add_measure()` / `GskStandardContourMeasure`
- Numeric/compile config:
  - `FLT_DECIMAL_DIG` fallback
  - optional `HAVE_SINCOSF`
  - Legibility/serialization helpers (`_g_string_append_*`)

**Dependencies**
- Heavy use of private geometry internals: `gskcurveprivate.h`, `gskpathprivate.h`, `gskpathop`, `gskstrokeprivate.h`, `gskroundedrectprivate.h`.
- Uses GLib (`GArray`, allocation/assert APIs), Graphene points/vectors, Cairo-independent geometry math.

**Integration role**
- Backend for `GskPath` contour operations: traversal, metrics, hit-testing, conversion to/from path ops, and directional differential geometry (tangent/curvature).
- Bridges specialized contours (circle/rect/rounded-rect) with generic path consumers through shared API.

**Risks / edge cases**
- Precision-sensitive logic uses direct float equality in several places (`== 0`, `== 1`, point equality, contour equality), potentially brittle with computed values.
- Complex memory layout/alignment in `gsk_standard_contour_compute_size()` + pointer offset encoding is error-prone on mixed architectures.
- Adaptive measure recursion capped (`depth > 10`), so distance↔parameter mapping accuracy depends on tolerance/shape complexity.
- Multiple special cases for `idx==0`, synthetic close segments, and closed/open semantics can cause off-by-one regressions if changed.

**Study notes**
- Understand `GskPathPoint` contract: `idx` indexes conceptual ops (not always raw emitted segments).
- Trace one full flow: `gsk_contour_init_measure()` -> `get_point()` -> `get_distance()` for each contour type.
- Compare specialized contours vs standard contour fallback paths to see where exact math is used vs conversion.

---

### `sources/desktop/gtk/gsk/gskcontourprivate.h`
**Purpose**
- Private declaration surface for contour creation/introspection and generic contour operations.

**Important symbols/config**
- Constructors/introspection for concrete contour types:
  - `gsk_standard_contour_new`, `gsk_circle_contour_new`, `gsk_rect_contour_new`, `gsk_rounded_rect_contour_new`
  - `gsk_contour_get_circle/rect/rounded_rect`
- Standard-contour extraction helpers:
  - `gsk_contour_get_standard_ops`
  - `gsk_contour_get_standard_points`
- Full virtualized contour API declarations (`bounds`, `foreach`, `measure`, `equal`, etc.).

**Dependencies**
- Private headers: `gskpathprivate.h`, `gskpathopprivate.h`, `gskboundingboxprivate.h`, `gskpathpoint.h`.

**Integration role**
- Internal contract used by GSK path/render internals; not public ABI.

**Risks / study notes**
- Private API stability is assumed only within GTK build; callers must respect contour-type checks before downcasting helpers.

---

### `sources/desktop/gtk/gsk/gskcopynode.c`
**Purpose**
- Implements `GskCopyNode`: captures current render canvas state so nested `GskPasteNode` can reuse it.

**Important symbols/config**
- `struct _GskCopyNode { child, paste_area }`.
- Class hooks:
  - draw delegates to child
  - diff pushes copy-region context (`data->copies`)
  - replay filters child and rebuilds node as needed
  - opacity traversal also pushes copy context
- `gsk_copy_node_analyze_child()`:
  - walks subtree
  - collects same-depth paste bounds into `paste_area`
  - marks `contains_paste_node` for deeper unmatched paste usage.
- `gsk_copy_node_new()` propagates metadata from child (`preferred_depth`, HDR, blending, subsurface, copy mode, etc.) and may force `copy_mode = GSK_COPY_ANY` if paste area exists.

**Dependencies**
- `gskpastenode`, `gskrendernodeprivate`, `gskrenderreplay`, rect helpers, Cairo region APIs.

**Integration role**
- Node-level mechanism that informs renderer/replay/diff pipelines how copy/paste semantics should be preserved.

**Risks / edge cases**
- Correctness depends on depth accounting between copy/paste nodes.
- Manual switch over all render node types must stay updated as node types evolve.
- `paste_area`/copy-mode inference can alter renderer strategy broadly if miscomputed.

**Study notes**
- Follow interaction with `gsk_render_node_replace_copy_paste()` in `gskcopypasteutils.c`; they are two halves of the feature.

---

### `sources/desktop/gtk/gsk/gskcopynode.h`
**Purpose**
- Public API declaration for `GskCopyNode` (since 4.22).

**Important symbols/config**
- `GSK_TYPE_COPY_NODE`
- `gsk_copy_node_new(child)`
- `gsk_copy_node_get_child(node)`

**Dependencies / integration**
- Public `<gsk/gsk.h>`-gated header; exposes copy node to scene graph builders.

**Risks / study notes**
- API is minimal by design; behavior details are encoded in renderer internals.

---

### `sources/desktop/gtk/gsk/gskcopypasteutils.c`
**Purpose**
- Replay-time transformation that replaces copy/paste nodes with explicit equivalent render nodes.

**Important symbols/config**
- Recording model:
  - `PartialNode`: records replayable background context (`GSK_TRANSFORM_NODE` or `GSK_CONTAINER_NODE`).
  - `Copy`: stack of captured copy snapshots.
  - `Recording`: active node/context + copy stack.
- `replace_copy_paste_node_record()`:
  - custom replay filter
  - records/clears context depending on node isolation semantics
  - on `GSK_COPY_NODE`: snapshots current partial context
  - on `GSK_PASTE_NODE`: resolves requested depth, reconstructs copied background via `replay_partial_node()`, clips to paste bounds.
- `replay_partial_node()` rebuilds node stack, applies inverse transform, wraps result in isolation node.
- Entry point: `gsk_render_node_replace_copy_paste(node)`; guarantees non-NULL result (transparent color node fallback) and consumes input node ref.

**Dependencies**
- Render replay framework, copy/paste nodes, clip/container/color/opacity/isolation/transform node constructors, transform math.

**Integration role**
- Canonical lowering pass from semantic copy/paste nodes into explicit graph suitable for render backends or further optimization.

**Risks / edge cases**
- Non-invertible transform during replay causes warning + behavior degradation (paste ignored for that transform path).
- Assumes only transform/container need explicit record state; unsupported encounter path asserts.
- Correct copy-depth behavior depends on consistent push/pop discipline of linked stack frames.

**Study notes**
- Key to understanding copy/paste execution without framebuffer side effects; good candidate for unit tests around nested transforms, isolation flags, and depth > 1 pastes.

---

### `sources/desktop/gtk/gsk/gskcopypasteutilsprivate.h`
**Purpose**
- Private declaration for copy/paste replacement pass.

**Important symbols**
- `gsk_render_node_replace_copy_paste(GskRenderNode *node)`

**Integration role**
- Internal utility for render pipeline preprocessing.

**Risks / study notes**
- Function transfers ownership semantics (input unref inside implementation) should be remembered by callers.

---

### `sources/desktop/gtk/gsk/gskcrossfadenode.c`
**Purpose**
- Implements `GskCrossFadeNode`: compositing between start/end child nodes by progress `[0,1]`.

**Important symbols/config**
- `struct _GskCrossFadeNode { start, end, progress }`
- Draw path:
  - two Cairo groups
  - paint end over start with `CAIRO_OPERATOR_SOURCE` and `progress` alpha.
- Diff:
  - if progress equal: diff children
  - else: diff impossible.
- Replay:
  - filters children
  - degrades to opacity node if one side disappears
  - preserves node if unchanged.
- Opacity analysis:
  - computes intersection of start/end opaque areas and merges into output opaque coverage.
- Constructor clamps progress and propagates combined metadata (bounds union, depth merge, HDR/subsurface/paste flags, `fully_opaque` check).

**Dependencies**
- `gskrendernodeprivate`, replay APIs, opacity node, rect helpers, GDK Cairo helper.

**Integration role**
- Scene graph primitive for transitions/animations with renderer-aware diff/replay/opacity behavior.

**Risks / edge cases**
- Direct float equality for `progress` in diff may cause frequent “diff impossible” under tiny numeric drift.
- Cairo group compositing has offscreen cost.
- Duplicate include of `gskrendernodeprivate.h` suggests minor cleanup opportunity.

**Study notes**
- Replay fallback behavior (`NULL` child -> opacity single node) is important for optimizer passes that prune children.

---

### `sources/desktop/gtk/gsk/gskcrossfadenode.h`
**Purpose**
- Public API for cross-fade render node.

**Important symbols**
- `GSK_TYPE_CROSS_FADE_NODE`
- `gsk_cross_fade_node_new(start,end,progress)`
- accessors: `get_start_child`, `get_end_child`, `get_progress`

**Integration role**
- Public scene graph construction API.

**Risks / study notes**
- Progress clamping happens in constructor; callers can pass out-of-range values safely.

---

### `sources/desktop/gtk/gsk/gskcurve-ct-values.c`
**Purpose**
- Static quadrature tables (Legendre-Gauss nodes/weights) for curve computations.

**Important symbols/config**
- Arrays `T[]` (abscissae) and `C[]` (weights).
- Compile-time selection:
  - `USE_64_SAMPLES`
  - `USE_32_SAMPLES`
  - default 24-sample table.
- Comment references Bezier integration background.

**Dependencies**
- Included/used by curve-length/integration code elsewhere (no functions in this unit).

**Integration role**
- Numeric data source for high-precision curve integration tradeoffs (accuracy vs cost).

**Risks / study notes**
- Changing sample set impacts performance and geometric metric accuracy globally.
- Values are large hardcoded constants; regression tests should guard accidental edits/precision loss.

