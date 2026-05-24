# Research: sources/graphics/mesa/src/mesa/vbo/vbo_save_loopback.c

Source group: `group-021638-535311414a28`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/mesa/vbo/vbo_save_api.c`

- **Purpose:** Core display-list compile path for VBO save mode. It captures immediate-mode and draw-array/element calls into `vbo_save_vertex_list` nodes, normalizes/merges primitives, builds optional deduplicated vertex+index buffers, and prepares VAO/driver-ready draw metadata.
- **Important symbols/configuration:**
  - `compile_vertex_list`: main compiler from temporary RAM vertex stream into BO-backed draw data.
  - `ATTR_UNION` + `vbo_attrib_tmp.h`: generated save-entrypoints for attribute setters; position attribute emission triggers vertex write.
  - `upgrade_vertex` / `fixup_vertex`: handles attribute size/type evolution mid-list, including replay of wrapped vertices.
  - `merge_prims`, `convert_line_loop_to_strip`, primitive conversion via `u_index_generator`.
  - `update_vao` / `compare_vao`: VAO reuse for `VP_MODE_FF` and `VP_MODE_SHADER`, with attribute alias map `_vbo_attribute_alias_map`.
  - `ctx->ListState.Current.UseLoopback`: disables index/dedup optimizations when loopback replay is required.
  - Buffer sizing uses `VBO_SAVE_BUFFER_SIZE`; BO id base `VBO_BUF_ID`.
- **Dependencies:**
  - Mesa core state/list/array/buffer modules (`dlist`, `arrayobj`, `bufferobj`, `state`, `draw_validate`).
  - Gallium helpers (`u_indices`, `u_prim`) for primitive/index translation.
  - Hash table utilities for vertex dedup (`_mesa_hash_table_*`).
  - Playback-side consumers in `vbo_save_draw.c` / `vbo_save_loopback.c`.
- **Integration role:** Produces the canonical saved node payload (`cold->prims`, `cold->ib`, VAOs, optional `pipe_vertex_state`) consumed by list playback. Also manages begin/end dispatch switching and fallback-to-opcode behavior for unsupported mixed cases (Eval/CallList inside begin-end).
- **Risks / edge cases:**
  - Complex offset correction (`start_offset`, `buffer_offset`, index shifting) is correctness-sensitive for BO sharing and draw merging.
  - Mid-primitive attribute introduction (`dangling_attr_ref`) forces loopback/fixup; easy source of subtle replay mismatches.
  - Dedup path depends on hash+memcmp over raw attribute unions; format/type consistency assumptions must hold.
  - Multiple realloc/malloc paths can OOM; code sets `save->out_of_memory` and degrades dispatch, but partial-state handling must remain consistent.
- **Study notes:** Read in this order: `vbo_save_NotifyBegin`/`_save_End` lifecycle -> `ATTR_UNION` write model -> `compile_vertex_list` transformation stages -> fallback path `dlist_fallback` -> high-level draw wrappers (`save_Draw*`) that feed the same compiler.

---

## `sources/graphics/mesa/src/mesa/vbo/vbo_save_draw.c`

- **Purpose:** Playback executor for compiled save nodes. Chooses fast Gallium `draw_vertex_state` path when legal, otherwise restores/binds VAO state and uses DrawGallium fallback, with optional “copy last vertex attrs to current state”.
- **Important symbols/configuration:**
  - `vbo_save_playback_vertex_list`: public playback entry; handles begin/end error checks and path selection.
  - `vbo_save_playback_vertex_list_gallium`: fast path gate on `HasDrawVertexState`, render mode, shader input compatibility, and valid prim mask.
  - `playback_copy_to_current` + `copy_vao`: syncs non-position current attributes/materials and updates related dirty flags (`_NEW_CURRENT_ATTRIB`, `_NEW_MATERIAL`, edge flag, color material).
  - Private refcount optimization on `pipe_vertex_state` (`private_refcount`) to reduce atomic churn.
  - `loopback_vertex_list` used by explicit loopback playback entry.
- **Dependencies:**
  - State tracker draw setup (`st_prepare_draw`, pipeline masks).
  - Context/shader validity (`ctx->ValidPrimMask`, `DrawGLError`, VP inputs).
  - Saved node structures created in `vbo_save_api.c`.
- **Integration role:** Runtime bridge from display-list node data to actual driver draw calls; preserves GL semantics by handling invalid-shader errors, begin/end nesting checks, edge flag and varying-input state restoration.
- **Risks / edge cases:**
  - Fast path rejects zero-stride/non-matching vertex-element inputs and dual-slot inputs; fallback coverage must remain correct.
  - Ownership/refcount transfer logic is performance-critical and concurrency-sensitive.
  - Incorrect `copy_to_current` behavior can break legacy “current attribute” semantics after list execution.
- **Study notes:** Trace one call through `vbo_save_playback_vertex_list` with both fast and slow branches, then inspect how `node->modes`, `start_counts`, and `cold->info` (prepared in compiler) drive multi-draw behavior.

---

## `sources/graphics/mesa/src/mesa/vbo/vbo_save_loopback.c`

- **Purpose:** Immediate-mode replay fallback for saved vertex lists. Re-emits attributes/vertices through Exec dispatch (`glBegin/glEnd` + `VertexAttrib*NV`) instead of indexed/driver draw paths.
- **Important symbols/configuration:**
  - `_vbo_loopback_vertex_list`: builds ordered replay attribute table from saved VAOs and replays each saved primitive.
  - `loopback_prim`: emits begin/end and per-vertex attribute calls; respects wrapped-primitive behavior via `wrap_count`.
  - `append_attr` and `vert_attrfunc[]`: map attribute size to `VertexAttrib{1,2,3,4}fvNV`.
  - Attribute order enforces provoking vertex attribute last (`GENERIC0` preferred, else `POS`).
- **Dependencies:**
  - Exec dispatch table (`ctx->Dispatch.Exec`).
  - Saved VAO/primitives produced by compile stage.
  - Bit scanning and VBO attribute enums/aliasing conventions.
- **Integration role:** Correctness fallback when optimized playback is unsafe/unavailable (e.g., loopback-required lists, certain begin/end or mixed-command cases).
- **Risks / edge cases:**
  - Relies on aliasing assumptions between NV/legacy/material attributes; changes in attribute routing can break replay fidelity.
  - Wrap handling is fragile if precomputed wrap metadata is wrong (explicitly noted in comments).
  - Performance is inherently slower due to per-vertex API-style dispatch.
- **Study notes:** Compare replay attribute mask construction against compiler VAO creation to verify both sides agree on enabled attributes and offsets.

---

## `sources/graphics/mesa/src/mesa/vbo/vbo_util.h`

- **Purpose:** Small inline utility layer for packed vertex attribute decoding/conversion and validation macros for packed attribute APIs.
- **Important symbols/configuration:**
  - Conversion helpers: `conv_ui10_to_norm_float`, `conv_ui2_to_norm_float`, `conv_i10_to_i`, `conv_i2_to_i`.
  - Signed normalized conversion with API-version semantics:
    - `conv_i10_to_norm_float`, `conv_i2_to_norm_float` choose GL 4.2+/GLES3 equation vs legacy equation.
  - Validation macros:
    - `ERROR_IF_NOT_PACKED_TYPE`
    - `ERROR_IF_NOT_PACKED_TYPE_EXT` (also allows `GL_UNSIGNED_INT_10F_11F_11F_REV` for `VertexAttribP[123]ui[v]` paths).
- **Dependencies:** Uses `gl_context` version/profile checks (`_mesa_is_gles3`, `_mesa_is_desktop_gl`, `ctx->Version`) and error emission contract expected by callers.
- **Integration role:** Shared low-level correctness helpers used by VBO attribute entrypoint implementations to decode packed formats and enforce legal enums.
- **Risks / edge cases:**
  - Signed bitfield structs (`attr_bits_10`, `attr_bits_2`) depend on compiler behavior for bitfield sign extension; this is conventional but worth portability awareness.
  - Version-dependent normalization formulas are specification-sensitive; regressions here affect attribute value correctness across API versions.
- **Study notes:** When debugging packed-attribute mismatches, verify caller path chooses correct macro (`*_EXT` vs non-EXT) and confirm context version/profile selects expected normalization equation.

