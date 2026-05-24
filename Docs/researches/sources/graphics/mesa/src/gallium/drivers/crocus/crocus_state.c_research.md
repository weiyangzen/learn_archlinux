# Research: sources/graphics/mesa/src/gallium/drivers/crocus/crocus_state.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/mesa/src/gallium/drivers/crocus/crocus_state.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/mesa/src/gallium/drivers/crocus/crocus_state.c/chunk-ffafcaafe436-00001-of-00002_research.md` |
| 2 | 262144-353560 | `Docs/researches/chunks/sources/graphics/mesa/src/gallium/drivers/crocus/crocus_state.c/chunk-ffafcaafe436-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-ffafcaafe436-00001-of-00002`

## `sources/graphics/mesa/src/gallium/drivers/crocus/crocus_state.c` (chunk `00001/00002`)

### Purpose
This chunk is the core of Crocus render-state management for Intel Gen4–Gen8 in Gallium. It translates Gallium CSO/state-tracker state into Intel command packets and emits dynamic GPU state into batch/state buffers at draw time.

### Important symbols and configuration
- **State translation helpers**
  - `translate_prim_type`, `translate_compare_func`, `translate_shadow_func`, `translate_cull_mode`, `translate_wrap`, etc.
  - `pipe_asserts()` compile-time enum mapping validation between Gallium and HW enums.
- **State streaming/allocation**
  - `stream_state()`, `emit_state()` manage dynamic state BO allocation/alignment/wrap/flush behavior.
- **Cache/pipe sync around base-address and pipeline changes**
  - `flush_before_state_base_change()`, `flush_after_state_base_change()`
  - `emit_pipeline_select()`, `setup_l3_config()`, `emit_l3_state()`
- **CSO structs + Gallium hooks**
  - Blend: `crocus_blend_state`, `crocus_create_blend_state`, `crocus_bind_blend_state`
  - Depth/stencil/alpha: `crocus_depth_stencil_alpha_state`, `crocus_create_zsa_state`, `crocus_bind_zsa_state`
  - Rasterizer: `crocus_rasterizer_state`, `crocus_create_rasterizer_state`, `crocus_bind_rasterizer_state`
  - Samplers/views/surfaces: creation/bind/upload paths (`crocus_create_sampler_state`, `crocus_upload_sampler_states`, `crocus_create_sampler_view`, `crocus_create_surface`)
  - Buffers/images/xfb: `crocus_set_constant_buffer`, `crocus_set_shader_buffers`, `crocus_set_shader_images`, stream-output target creation/bind.
- **Shader interface + binding**
  - Program key population (`crocus_populate_*_key`) for VS/TES/GS/FS/CS specialization.
  - Binding-table construction (`crocus_populate_binding_table`) and SURFACE_STATE emission helpers (`emit_surface_state`, `emit_sampler_view`, `emit_image_view`, UBO/SSBO emitters).
- **Main render upload path**
  - `crocus_upload_dirty_render_state()` consumes `state.dirty` / `state.stage_dirty` and emits the required command packets incrementally.

### Dependencies
- **Mesa/Gallium core**: `pipe_*` state structs/hooks, util helpers, shader info.
- **Intel backend/compiler**: `elk_*_prog_data`, VUE maps, dispatch metadata.
- **ISL**: surface/view/image parameter and SURFACE_STATE packing.
- **Crocus internals**: batch/context/resource/shader caches and dirty-flag taxonomy.
- **GenXML macros**: `GENX(...)` packet structs/packers, heavily gated by `GFX_VER`.

### Integration role
This file is the central bridge between API-facing mutable Gallium state and hardware packets. It owns:
1. CSO lifecycle and state-tracker hook handling.
2. Generation-specific packet precomputation.
3. Per-draw/per-stage dirty-bit driven command emission.
4. Resource view/binding-table/sampler/surface encoding that other Crocus modules depend on for correct execution.

### Risks and pitfalls
- **Ordering-sensitive flushes/workarounds**: many undocumented or empirical flush/stall sequences (SBA, L3, PMA fix, PIPELINE_SELECT). Reordering can cause hangs.
- **Generation divergence**: extensive `#if GFX_VER...` branches; easy to regress one platform while fixing another.
- **State-cache/address assumptions**: base-address updates and cache invalidations are subtle and partly workaround-driven.
- **Format/view corner cases**: depth/stencil reinterpretation, gather fallbacks, compressed-format surface paths, border-color layout differences.
- **Null/partial binding behavior**: many paths emit null surfaces/states; mismatches with shader expectations can cause undefined rendering.
- **Chunk is partial**: this segment ends mid-function (`crocus_upload_dirty_render_state`), so later command emission/completion logic is not visible here.

### Study notes
- Read in this order:
  1. Header comments + `stream_state()/emit_state()`
  2. CSO create/bind/set hooks
  3. Surface/sampler/image emit helpers
  4. `crocus_populate_binding_table()`
  5. `crocus_upload_dirty_render_state()`
- Track one feature end-to-end (e.g., sampler state): Gallium hook -> CSO -> stage dirty bit -> packet emission.
- While reviewing changes, always cross-check `GFX_VER` split logic and required flush barriers.

### Chunk 2: `chunk-ffafcaafe436-00002-of-00002`

### `sources/graphics/mesa/src/gallium/drivers/crocus/crocus_state.c` (chunk `ffafcaafe436-00002-of-00002`)

**Purpose**
- This chunk covers the back half of Crocus state emission: raster/WM/depth/scissor/VF updates for render draws, indirect draw setup, compute dispatch setup, buffer rebind invalidation, PIPE_CONTROL workaround logic, batch-end/reset hooks, and screen/context state vtable initialization.
- It is the core “state upload + synchronization correctness” layer between Gallium pipe state and Intel Gen4–Gen8 command packets.

**Important symbols / configuration**
- Render state flow:
  - `crocus_upload_render_state(...)`
  - `crocus_upload_dirty_render_state(...)` (continued here via many `CROCUS_DIRTY_*` branches)
- Compute state flow (Gen7+):
  - `crocus_upload_compute_state(...)`
  - Emits `MEDIA_VFE_STATE`, `MEDIA_CURBE_LOAD`, `INTERFACE_DESCRIPTOR`, `GPGPU_WALKER`.
- Resource/state lifecycle:
  - `crocus_destroy_state(...)`
  - `crocus_rebind_buffer(...)`
  - `crocus_batch_reset_dirty(...)`
- Synchronization / flush logic:
  - `crocus_emit_raw_pipe_control(...)`
  - `flags_to_post_sync_op(...)`, `get_post_sync_flags(...)`
  - `gen7_emit_isp_disable(...)`, `crocus_state_finish_batch(...)`
- Gen-conditional behavior is pervasive via `#if GFX_VER...` / `GFX_VERx10...`; correctness depends on per-generation packet fields and WAs.

**Dependencies**
- Internal Crocus helpers/macros: `crocus_emit_cmd`, `crocus_batch_emit`, `crocus_emit_merge`, `stream_state`, `emit_state`, `KSP`, `ro_bo/rw_bo/ggtt_bo`, `crocus_mocs`, `crocus_get_scratch_space`.
- Compiler/program metadata: `elk_fs_prog_data`, `elk_cs_prog_data`, `shader_info`, `elk_cs_get_dispatch_info`.
- ISL/depth emit path: `isl_emit_depth_stencil_hiz_s`, `isl_*` view/format helpers.
- MI builder/register ops for indirect/predicate handling on newer gens.

**Integration role**
- Connects Gallium API calls (`draw_vbo`, `launch_grid`, state binds/sets) to hardware packet streams.
- Maintains dirty tracking (`state.dirty`, `state.stage_dirty`) so only required packets are re-emitted.
- Handles context-restore hazards (notably ISP disable and constant-state reinit requirements) and end-of-batch sequencing.
- Registers function pointers in `genX(crocus_init_screen_state)` / `genX(crocus_init_state)` to wire this module into driver bring-up.

**Risks / fragility**
- PIPE_CONTROL logic is highly workaround-driven; bad flag combos can cause hangs or silent ordering bugs.
- Heavy generation branching increases regression risk when touching shared code paths.
- Indirect draw/dispatch predicate handling is subtle (register loads, XOR/LOADINV flows, draw-count behavior).
- Rebind path relies on `bind_history` / `bind_stages`; missing a case can leave stale BO references or stale bindings.
- Scratch/URB/thread field encodings are hardware-specific and easy to mis-program.

**Study notes**
- Trace one render draw end-to-end: dirty bits set -> packet emissions in `crocus_upload_dirty_render_state` -> `3DPRIMITIVE`.
- Separately trace compute dispatch: stage dirty updates -> VFE/CURBE/IDD -> `GPGPU_WALKER`.
- Build a small matrix of PIPE_CONTROL flags vs. forced extra bits/WAs in `crocus_emit_raw_pipe_control`.
- Cross-check comments referencing PRM/WA text with actual helper callers (`crocus_pipe_control.c`) to understand intended API constraints.
