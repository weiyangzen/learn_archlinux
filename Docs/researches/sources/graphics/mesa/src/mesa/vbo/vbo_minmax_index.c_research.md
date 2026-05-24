# Research: sources/graphics/mesa/src/mesa/vbo/vbo_minmax_index.c

Source group: `group-021637-47b1008e1b9d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/mesa/vbo/vbo.h`
- **Purpose**: Public VBO module interface and shared data model for immediate-mode execution (`exec`) and display-list capture (`save`) paths.
- **Important symbols/config**:
  - `VBO_MAX_PRIM` (64): max batched begin/end primitives per VBO submission.
  - `gl_vertex_processing_mode` (`VP_MODE_FF`, `VP_MODE_SHADER`): controls attribute aliasing behavior.
  - `vbo_exec_context` / `vbo_save_context`: core runtime state (attribute formats, enabled masks, vertex buffer cursors, copied-wrap vertices, eval maps, VAOs).
  - Min/max index API: `vbo_get_minmax_index*`, gallium variant.
  - No-op dispatch/install hooks for OOM fallback.
- **Dependencies**: GL core types/context (`main/*`), VBO attribute enum (`vbo_attrib.h`), Gallium draw structs (`pipe/p_state.h`).
- **Integration role**: Central contract used by all `vbo_exec_*`, `vbo_save_*`, no-op, and min/max modules; defines cross-module state layout and entrypoints.
- **Risks**: Dense shared structs are brittle; field ordering/semantics changes can silently break multiple compilation units.
- **Study notes**: Trace `vbo_exec_context.vtx.enabled/attr/attrptr` lifecycle across `vbo_exec_api.c` and `vbo_exec_draw.c`.

## `sources/graphics/mesa/src/mesa/vbo/vbo_attrib.h`
- **Purpose**: Canonical VBO attribute namespace, including legacy + generic + material pseudo-attributes.
- **Important symbols/config**:
  - `enum vbo_attrib` up to `VBO_ATTRIB_MAX`.
  - Material range macros and `VBO_MATERIAL_SHIFT` (material-to-generic remap in FF mode).
  - Bit masks: `VBO_ATTRIBS_LEGACY`, `VBO_ATTRIBS_MATERIALS`.
  - `VBO_MAX_COPIED_VERTS` (31) for wrap handling.
- **Dependencies**: `BITFIELD64_*` macro utilities.
- **Integration role**: Shared indexing contract for dispatch entrypoints, current-attribute storage, VAO translation, and FF/shader alias mapping.
- **Risks**: Any enum reordering breaks alias maps and bitmask math; comments indicate intentional non-aliasing for display-list correctness.
- **Study notes**: Keep a mapping table between `VERT_ATTRIB_*` and `VBO_ATTRIB_*` while reading execution code.

## `sources/graphics/mesa/src/mesa/vbo/vbo_attrib_tmp.h`
- **Purpose**: Macro-templated implementation of a very large set of GL attribute entrypoints (`glVertex*`, `glColor*`, `glVertexAttrib*`, packed formats, NV/ARB/EXT variants).
- **Important symbols/config**:
  - Core write macros (`ATTRF/ATTRI/ATTRD/...`) eventually call `ATTR_UNION`.
  - Packed conversion helpers (`ATTR_UI`, `ATTR_UI_INDEX`) for `2_10_10_10`, `10F_11F_11F`.
  - `TAG(...)` indirection enables multiple generated variants (normal exec, HW select, noop).
  - `HW_SELECT_MODE` gate excludes non-vertex APIs in select path.
- **Dependencies**: Conversion helpers in `vbo_util.h`, half-float and packed-float utilities, context/error macros from including TU.
- **Integration role**: Shared generated body included by `vbo_exec_api.c` and `vbo_noop.c` with different macro definitions.
- **Risks**: Macro-heavy code is hard to reason about; subtle per-variant behavior depends on include-time macro environment.
- **Study notes**: Read together with the `ATTR_UNION` definition in each including file to understand real behavior.

## `sources/graphics/mesa/src/mesa/vbo/vbo_context.c`
- **Purpose**: Initialize/destroy VBO subsystem state inside `gl_context`, including current-attribute arrays and exec/save subsystems.
- **Important symbols/config**:
  - `init_legacy_currval`, `init_generic_currval`, `init_mat_currval`: build constant-stride current attribute arrays.
  - `_vbo_CreateContext`: initializes exec/save, creates internal VAO, binds all attribs to binding 0.
  - `_vbo_current_attrib`: runtime lookup via `_vbo_attribute_alias_map` and current VP mode.
- **Dependencies**: context/state subsystems, eval math init, VAO APIs, `vbo_private.h`.
- **Integration role**: Bootstraps all later VBO execution and provides current-attribute indirection used during draws/state updates.
- **Risks**: Incorrect initial format/size assumptions propagate into current-state updates and VAO setup.
- **Study notes**: Pair with `vbo_exec.c` alias map to understand FF vs shader current-attribute addressing.

## `sources/graphics/mesa/src/mesa/vbo/vbo_exec.c`
- **Purpose**: Core exec-mode utilities for attribute aliasing, primitive merge heuristics, and split-buffer vertex carryover.
- **Important symbols/config**:
  - `_vbo_attribute_alias_map[VP_MODE_MAX][VERT_ATTRIB_MAX]`: FF mode remaps generics to material/select slots.
  - `vbo_try_prim_conversion`, `vbo_merge_draws`: merge adjacent begin/end draws when legal.
  - `vbo_copy_vertices`: copies restart vertices when a primitive spans buffer wraps.
- **Dependencies**: `vbo_private.h`, GL primitive semantics, context state (`patch_vertices`, stipple).
- **Integration role**: Shared logic consumed by API and draw paths to reduce draw count and preserve primitive correctness across flushes.
- **Risks**: Primitive-edge cases (line loop, adjacency, patches in dlist mode) are complex; wrong copy/merge rules produce topology corruption.
- **Study notes**: Validate each primitive’s modulo/copy rule against OpenGL primitive assembly behavior.

## `sources/graphics/mesa/src/mesa/vbo/vbo_exec.h`
- **Purpose**: Private exec subsystem header exposing init/flush/map/eval functions.
- **Important symbols/config**: Declarations for `vbo_exec_vtx_*`, eval update and eval execution helpers.
- **Dependencies**: `vbo.h`, `vbo_attrib.h`, core Mesa headers.
- **Integration role**: Interface boundary between exec API logic and buffer/eval implementation files.
- **Risks**: Low by itself; synchronization of declarations with implementations matters.
- **Study notes**: Use as roadmap for navigating `vbo_exec_api.c`, `vbo_exec_draw.c`, `vbo_exec_eval.c`.

## `sources/graphics/mesa/src/mesa/vbo/vbo_exec_api.c`
- **Purpose**: Main immediate-mode exec implementation: begin/end flow, attribute accumulation, material/eval entrypoints, flush behavior, dispatch table wiring.
- **Important symbols/config**:
  - `ATTR_UNION_BASE`: central write path for both non-position attributes and vertex emission.
  - `vbo_exec_wrap_buffers`, `vbo_exec_vtx_wrap`, `vbo_exec_wrap_upgrade_vertex`: handle buffer full and dynamic vertex-format growth.
  - `vbo_exec_copy_to_current`: pushes accumulated attribs/materials back to GL current state.
  - `_mesa_Begin/_mesa_End`: primitive tracking, merge, line-loop conversion, dispatch switching.
  - HW select variant inclusion of `vbo_attrib_tmp.h` inserts select-result offset attribute.
- **Dependencies**: dispatch system, draw/state validation, VBO private helpers, material/light/eval core.
- **Integration role**: Bridge from public GL entrypoints to VBO internal buffers and eventual draw submission.
- **Risks**:
  - Format-upgrade path is intricate (pointer relocation/replay of copied vertices).
  - Begin/end dispatch transitions must remain consistent with GLThread and display-list paths.
  - Material/current synchronization errors can cause subtle state bugs.
- **Study notes**: Focus first on `ATTR_UNION_BASE` and `_mesa_End`, then trace flush path into `vbo_exec_draw.c`.

## `sources/graphics/mesa/src/mesa/vbo/vbo_exec_draw.c`
- **Purpose**: Turns accumulated exec vertices/primitives into a draw: VAO binding, VBO map/unmap lifecycle, Gallium draw submission.
- **Important symbols/config**:
  - `vbo_exec_bind_arrays`: maps VBO attribute layout to VAO attrib formats using mode-dependent aliasing/filter.
  - `vbo_exec_vtx_map/unmap`: buffer allocation and mapping policy; persistent vs non-persistent map behavior.
  - `vbo_exec_vtx_flush`: copy wrap vertices, prepare draw state, call `DrawGalliumMultiMode`, reset for next batch.
- **Dependencies**: buffer/VAO/state tracker (`st_prepare_draw`), context caps (`glBeginEndBufferSize`, `ARB_buffer_storage`).
- **Integration role**: Final execution stage from immediate-mode capture to backend draw call.
- **Risks**:
  - Mapping flags and buffer-space accounting are easy to break (esp. persistent mode).
  - Incorrect enabled/filter masks can mismatch shader/fixed-function inputs.
- **Study notes**: Compare `persistent_mapping` and non-persistent branches; verify how `buffer_offset` advances.

## `sources/graphics/mesa/src/mesa/vbo/vbo_exec_eval.c`
- **Purpose**: Evaluator-map support for `EvalCoord*` in exec mode, including optional auto-normal generation.
- **Important symbols/config**:
  - `vbo_exec_eval_update`: builds active map tables from `ctx->Eval*` enables.
  - `vbo_exec_do_EvalCoord1f/2f`: evaluates enabled maps into current attribute slots; emits vertex through dispatch.
  - Auto-normal path uses surface derivatives and cross-product normalization.
- **Dependencies**: math eval routines (`m_eval`), dispatch callbacks, context eval state.
- **Integration role**: Legacy evaluator feature integration into immediate-mode vertex stream.
- **Risks**: Precision/normalization and attribute-size assumptions; dispatch recursion/ordering must remain correct.
- **Study notes**: Check how eval map dimensions (`sz`) interact with prior `vbo_exec_fixup_vertex` in API layer.

## `sources/graphics/mesa/src/mesa/vbo/vbo_minmax_index.c`
- **Purpose**: Compute index-buffer min/max for indexed draws, with optional cache on buffer objects.
- **Important symbols/config**:
  - Cache key: `(offset, count, index_size)`, hash-table storage in `bufferObj->MinMaxCache`.
  - Cache heuristics disable cache for streaming-like usage and certain buffer roles/flags.
  - `vbo_get_minmax_index_mapped`: CPU scan (SSE4.1 optimized for `uint32` non-restart path).
  - `vbo_get_minmax_indices_gallium`: multi-draw aggregation and contiguous-draw coalescing.
- **Dependencies**: buffer mapping APIs, hash table, CPU caps/SSE helper, Gallium draw-info structs.
- **Integration role**: Supplies tighter index bounds for draw validation/backend optimization.
- **Risks**:
  - Cache invalidation/dirty handling under multithreaded shared BO usage.
  - Primitive-restart exclusion correctness for all index sizes.
- **Study notes**: Track where `MinMaxCacheDirty` and usage-history flags are set elsewhere in Mesa for full cache behavior.

## `sources/graphics/mesa/src/mesa/vbo/vbo_noop.c`
- **Purpose**: Installs no-op vertex-format dispatch tables for OOM/failure scenarios where immediate-mode vertex storage is unavailable.
- **Important symbols/config**:
  - `_mesa_noop_*` entrypoints and `ATTR_UNION` macro that discards writes.
  - `vbo_install_exec_vtxfmt_noop`, `vbo_install_save_vtxfmt_noop`.
  - `_mesa_using_noop_vtxfmt` detector via `Begin` pointer comparison.
- **Dependencies**: dispatch table generation includes (`api_beginend_init.h`), attrib template header.
- **Integration role**: Safety fallback to keep API calls valid/no-crash under resource failure.
- **Risks**: Silent data loss is intentional; diagnosing OOM behavior requires noticing noop dispatch activation.
- **Study notes**: In exec map failure path (`vbo_exec_vtx_map`), verify when noop is installed and restored.

## `sources/graphics/mesa/src/mesa/vbo/vbo_private.h`
- **Purpose**: Internal VBO helpers, inline utilities, and private cross-file declarations.
- **Important symbols/config**:
  - Context conversion helpers (`vbo_context`, `gl_context_from_vbo_exec`, etc.).
  - Type/format helpers (`vbo_attrtype_to_integer_flag`, `vbo_set_vertex_format`, defaults-as-union).
  - Vertex budget helper `vbo_compute_max_verts` with reserved extra slot for line-loop conversion.
  - VAO mask translation helpers for FF vs shader (`_vbo_get_vao_filter`, `_vbo_get_vao_enabled_from_vbo`).
- **Dependencies**: exec/save headers, state tracker atom flags, core macros/container utilities.
- **Integration role**: Shared “glue” layer used by most VBO source files.
- **Risks**: Inline helper semantics are widely assumed; tiny changes can have broad behavior impact.
- **Study notes**: Keep this header open when reading draw/API files; many key invariants are encoded here.

## `sources/graphics/mesa/src/mesa/vbo/vbo_save.c`
- **Purpose**: Lifecycle management for display-list VBO capture subsystem.
- **Important symbols/config**:
  - `vbo_save_init`: initializes save API state/VAO slots and `CurrentSavePrimitive`.
  - `vbo_save_destroy`: releases VAOs, primitive/vertex stores, copied buffer, and current BO.
- **Dependencies**: `vbo_private.h`, buffer/VAO refs, util memory helpers.
- **Integration role**: Resource setup/teardown wrapper around richer save/playback logic implemented in other `vbo_save_*` files.
- **Risks**: Mostly ownership/cleanup correctness; leaks/dangling refs if structure contracts change.
- **Study notes**: Read with `vbo_save.h` and playback files to understand how stores are populated/consumed.

## `sources/graphics/mesa/src/mesa/vbo/vbo_save.h`
- **Purpose**: Data model and API for display-list vertex-list storage/playback.
- **Important symbols/config**:
  - `struct vbo_save_vertex_list`: compact hot node + `cold` extension for heavy metadata.
  - `private_refcount[VP_MODE_MAX]`, per-mode `pipe_vertex_state`, enabled attrib masks.
  - Buffer sizing policy: `VBO_SAVE_BUFFER_SIZE` = 1MB.
  - Store structs: `vbo_save_vertex_store`, `vbo_save_primitive_store`.
  - Playback and loopback function declarations.
- **Dependencies**: display-list core (`dlist.h`), VBO headers, Gallium draw structs via included types.
- **Integration role**: Contract between save-time recording and playback-time execution paths.
- **Risks**: Complex lifetime/refcounting across display-list nodes and shared BO/state objects.
- **Study notes**: The hot/cold split is performance-motivated; useful to inspect cache/locality assumptions when modifying node layout.

