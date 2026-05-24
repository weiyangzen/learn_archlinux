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
