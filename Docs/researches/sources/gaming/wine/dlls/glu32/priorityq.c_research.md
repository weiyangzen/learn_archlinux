# Research: sources/gaming/wine/dlls/glu32/priorityq.c

Source group: `group-018865-d56288fc0c77`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/glu32/priorityq.c`
- **Purpose:** Implements GLU tessellator priority queue logic: a handle-aware binary heap plus a pre-sort layer (`PriorityQSort`) used before sweep starts.
- **Important symbols/config:**
  - `PriorityQHeap`, `PriorityQSort`, `PQhandle`, `PQkey`.
  - `INIT_SIZE` growth baseline, doubling via `HeapReAlloc`.
  - `LEQ` hardwired to `VertLeq((GLUvertex*)...)` for tessellation ordering.
  - Negative handles in `__gl_pqSortInsert` represent entries in pre-sorted array; non-negative handles belong to heap.
- **Dependencies:** `tess.h` types/macros (`VertLeq`, `PQ*`), Win32 heap APIs (`HeapAlloc/HeapReAlloc/HeapFree`), `LONG_MAX` OOM sentinel.
- **Integration role:** Core event ordering structure for sweep-line tessellation in `sweep.c` (`InitPriorityQ`, extract/merge of coincident vertices, insertion of intersection vertices).
- **Risks/edge cases:**
  - OOM returns `LONG_MAX` and requires callers to unwind correctly.
  - Mixed sorted-array + heap path is subtle; delete logic must correctly handle negative vs positive handles.
  - `Maximum`/extract correctness depends on strict comparator consistency.
- **Study notes:** Understand lifecycle: bulk inserts → `__gl_pqSortInit` quicksort path → runtime inserts go to heap; min comes from whichever (sorted tail or heap root) is smaller.

## `sources/gaming/wine/dlls/glu32/project.c`
- **Purpose:** GLU projection/view utility functions (`gluPerspective`, `gluLookAt`, `gluProject`, `gluUnProject`, etc.).
- **Important symbols/config:**
  - Matrix helpers: `__gluMakeIdentityd/f`, `__gluMultMatrixVecd`, `__gluMultMatricesd`, `__gluInvertMatrixd`.
  - Public GLU entry points: `gluOrtho2D`, `gluPerspective`, `gluLookAt`, `gluProject`, `gluUnProject`, `gluPickMatrix`.
- **Dependencies:** OpenGL fixed-function APIs (`glOrtho`, `glMultMatrix*`, `glTranslated`, `glTranslatef`, `glScalef`), GLU/WGL headers, `math.h`.
- **Integration role:** Provides GLU32-compatible math/projection API layer for apps/games using legacy GLU.
- **Risks/edge cases:**
  - Early returns for invalid perspective params (`aspect==0`, `deltaZ==0`, etc.) are silent.
  - Matrix inversion fails on singular matrices (`GL_FALSE`).
  - `gluLookAt` uses float intermediates (precision loss vs full double).
  - `gluUnProject` divides by viewport width/height; invalid viewport can break mapping.
- **Study notes:** Verify matrix convention assumptions if debugging mismatched coordinates; this code mirrors classic GLU behavior.

## `sources/gaming/wine/dlls/glu32/quad.c`
- **Purpose:** Implements GLU quadric object state and primitive generation (`gluCylinder`, `gluDisk`/`gluPartialDisk`, `gluSphere`).
- **Important symbols/config:**
  - `GLUquadric` state: normals mode, texture coord flag, orientation, draw style, error callback.
  - `CACHE_SIZE` trig cache cap (`240`), with `slices/stacks` clamped to `CACHE_SIZE-1`.
  - Draw style branches: `GLU_FILL`, `GLU_LINE`, `GLU_POINT`, `GLU_SILHOUETTE`.
- **Dependencies:** Win32 heap APIs for quadric allocation/free, OpenGL immediate mode (`glBegin/glEnd/glVertex/glNormal/glTexCoord`), GLU enums.
- **Integration role:** Runtime geometry emission for legacy GLU helper primitives in compatibility contexts.
- **Risks/edge cases:**
  - Heavy immediate-mode path (CPU and driver overhead).
  - Input validation returns `GLU_INVALID_VALUE` on many geometric edge cases.
  - Intentional fallthrough (`GLU_LINE` → `GLU_SILHOUETTE`) is behavior-critical.
  - Fixed cache size causes tessellation resolution cap.
- **Study notes:** When rendering differences appear, inspect `orientation + normals + drawStyle + textureCoords` combination first.

## `sources/gaming/wine/dlls/glu32/render.c`
- **Purpose:** Converts tessellated mesh into callback render primitives: triangle fans, strips, or standalone triangles; also boundary-only output.
- **Important symbols/config:**
  - `FaceCount` candidate primitive descriptor.
  - Greedy grouping: `MaximumFan`, `MaximumStrip`, `RenderMaximumFaceGroup`.
  - Deferred triangle batching via `tess->lonelyTriList`.
  - Callback dispatch macros from `tess.h` (`CALL_BEGIN...`, `CALL_VERTEX...`, etc.).
- **Dependencies:** `mesh.h` half-edge topology (`GLUface`, `GLUhalfEdge`), tessellator callback state in `GLUtesselator`.
- **Integration role:** Final output stage after interior computation/tessellation (`tess.c` calls `__gl_renderMesh` / `__gl_renderBoundary`).
- **Risks/edge cases:**
  - Greedy primitive selection is not globally optimal, only local maximum.
  - Boundary flag mode changes output granularity and disables strip/fan packing.
  - Correctness relies on face `marked` lifecycle and mesh invariants.
- **Study notes:** For callback ordering/primitive-shape bugs, trace `RenderMaximumFaceGroup` and `RenderLonelyTriangles`.

## `sources/gaming/wine/dlls/glu32/sweep.c`
- **Purpose:** Core sweep-line algorithm computing polygon arrangement and inside/outside monotone regions for tessellation.
- **Important symbols/config:**
  - Internal dictionary (`Dict`) for active edge ordering.
  - `ActiveRegion` with `windingNumber`, `inside`, `dirty`, `fixUpperEdge`, `sentinel`.
  - Invariant-driven routines: `AddRightEdges`, `CheckForIntersect`, `WalkDirtyRegions`, `SweepEvent`.
  - Sentinel coordinates: `SENTINEL_COORD = 4 * GLU_TESS_MAX_COORD`.
- **Dependencies:** `mesh.h` topology mutators (`__gl_meshConnect`, `__gl_meshSplitEdge`, `__gl_meshSplice`, `__gl_meshDelete`), priority queue APIs from `priorityq.c`, geometric predicates/macros from `tess.h`.
- **Integration role:** Main engine called by `__gl_computeInterior`; prepares regions for final monotone tessellation/rendering.
- **Risks/edge cases:**
  - Numerically delicate; many corrective splice paths for near-degenerate intersections.
  - Uses `setjmp/longjmp`-based OOM/error unwinding; callers must maintain cleanup discipline.
  - Heavy dependence on strict geometric predicate consistency (`EdgeSign`, `VertLeq`, intersection clamping).
- **Study notes:** Read top-of-file invariants first; they are the key to understanding why each corrective branch exists.

## `sources/gaming/wine/dlls/glu32/tess.c`
- **Purpose:** Public GLU tessellator API implementation and orchestration pipeline from input contours to callbacks/mesh output.
- **Important symbols/config:**
  - Tess state machine: `T_DORMANT`, `T_IN_POLYGON`, `T_IN_CONTOUR`; `RequireState`/`GotoState`.
  - Properties: tolerance, winding rule, boundary-only mode.
  - Callback registration (`gluTessCallback`) incl. `_DATA` variants and `flagBoundary` side effect.
  - Fast-path cache (`TESS_MAX_CACHE`) + `__gl_renderCache` for simple single-contour cases.
- **Dependencies:** `tess.h`, `mesh.h`, sweep/render subsystems (`__gl_computeInterior`, `__gl_renderMesh`, `__gl_renderBoundary`), Win32 heap, `setjmp`.
- **Integration role:** Entry layer apps call; builds mesh, projects polygon, computes interior, tessellates interior/boundary, emits callbacks or returns mesh.
- **Risks/edge cases:**
  - Incorrect begin/end nesting triggers implicit state recovery plus GLU error callbacks.
  - Coordinate clamping to `GLU_TESS_MAX_COORD` can alter geometry (with warning callback).
  - Missing combine callback during intersection generation sets `fatalError`, suppressing normal output path.
- **Study notes:** Pipeline to remember: collect vertices → optional cache render → project plane → sweep/interior → monotone tessellation → render callbacks or mesh callback.

## `sources/gaming/wine/dlls/glu32/tess.h`
- **Purpose:** Internal tessellation interface and core macros/types shared across tessellation modules.
- **Important symbols/config:**
  - PQ API declarations (`__gl_pqSort*`), geometric predicate macros (`VertLeq`, `EdgeSign`, `Trans*`), direction helpers (`EdgeGoesLeft/Right`).
  - `GLUtesselator` struct: input state, projection state, sweep state (`dict`, `pq`, `event`), callback sets, cache, `jmp_buf env`.
  - Callback dispatch macros choosing `_DATA` callback when present.
- **Dependencies:** `wine/glu.h`, `mesh.h`, `setjmp.h`.
- **Integration role:** Contract/header tying together `tess.c`, `sweep.c`, `render.c`, `priorityq.c`; centralizes algorithm state layout.
- **Risks/edge cases:**
  - Macro-heavy callback dispatch can obscure control flow and side effects.
  - Geometric equality macros use exact floating-point equality (`==`), intentionally paired with explicit merge logic in sweep.
- **Study notes:** Treat this as the map of subsystem boundaries; understanding `GLUtesselator` fields makes source navigation much faster.

