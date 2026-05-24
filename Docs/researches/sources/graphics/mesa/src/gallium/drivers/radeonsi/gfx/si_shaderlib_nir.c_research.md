# Research: sources/graphics/mesa/src/gallium/drivers/radeonsi/gfx/si_shaderlib_nir.c

Source group: `group-021129-a7efdc04d4d2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/gallium/drivers/radeonsi/gfx/si_shaderlib_nir.c`

**Purpose**
- Builds a library of small, driver-internal NIR shaders (mostly compute, plus a blit VS and passthrough TCS) used for clears, copies, DCC/FMAsk ops, and query result reduction.

**Important symbols / configuration**
- `si_create_shader_state`: central finalize+wrap path; computes `nir->info.source_blake3` if unset, calls `finalize_nir`, returns `pipe_shader_from_nir`.
- `unpack_2x16`: utility to decode packed user SGPR payloads.
- DCC/FMAsk helpers:
  - `si_create_dcc_retile_cs`
  - `gfx9_create_clear_dcc_msaa_cs`
  - `si_clear_image_dcc_single_shader`
  - `si_create_fmask_expand_cs`
- Buffer/data movement helpers:
  - `si_create_clear_buffer_rmw_cs`
  - `si_create_ubyte_to_ushort_compute_shader`
- Tess/blit helpers:
  - `si_create_passthrough_tcs`
  - `si_get_blitter_vs` (uses `vs.blit_sgprs_amd`, `window_space_position`, optional layer output)
- Query reduction shaders:
  - `si_create_query_result_cs` (legacy/general path; dense control bitfield in UBO consts)
  - `gfx11_create_sh_query_result_cs` (gfx11+ shader query format/modes)
- Repeated configuration patterns: explicit `workgroup_size`, `num_ssbos/num_images/num_ubos`, `user_data_components_amd`, strict access/alignment flags on SSBO ops.

**Dependencies**
- NIR builder/lowering (`nir_builder`, `nir_*`, `nir_serialize`, `nir_lower_system_values`, `nir_recompute_io_bases`).
- AMD address math helpers (`ac_nir_dcc_addr_from_coord`, `ac_get_global_ids`).
- Radeonsi context/screen state (`si_context`, `si_screen->info`, shader info structs).

**Integration role**
- Acts as a shader factory layer for radeonsi runtime operations that need GPU-side data transforms/reductions without full pipeline shaders.
- Encodes ABI contracts between command submission and shaders via packed user SGPR/UBO bitfields.

**Risks**
- Bitfield/packing contracts are fragile (`user_data_components_amd`, query control flags); any producer/consumer mismatch breaks behavior silently.
- Addressing/alignment assumptions (`align_mul`, DCC block math, sample pairing) are hardware-format sensitive.
- Query shaders have complex control flow; easy regression surface for availability/chaining/overflow modes.

**Study notes**
- Cross-read callsites in query/clear paths to map who fills each user-data/UBO field.
- Validate query mode flags against structs/protocol docs before refactors.
- For DCC paths, track `dcc_equation` vs `display_dcc_equation` usage per format/MSAA mode.

---

## FILE: `sources/graphics/mesa/src/gallium/drivers/radeonsi/gfx/si_sqtt.c`

**Purpose**
- Implements SQTT (thread trace) lifecycle for radeonsi, including BO allocation/resize, start/stop command streams, capture retrieval, RGP marker emission, and pipeline/code-object metadata registration.

**Important symbols / configuration**
- BO and CS lifecycle:
  - `si_sqtt_init_bo`, `si_sqtt_resize_bo`
  - `si_sqtt_init_cs` (prebuilds per-IP start/stop command buffers)
  - `si_emit_sqtt_start`, `si_emit_sqtt_stop`, `si_sqtt_start`, `si_sqtt_stop`
  - `si_begin_sqtt`, `si_end_sqtt`, `si_get_sqtt_trace`
- Public control:
  - `si_init_sqtt`, `si_destroy_sqtt`, `si_handle_sqtt`
- Trigger/config knobs:
  - `AMD_THREAD_TRACE_INSTRUCTION_TIMING`
  - `AMD_THREAD_TRACE_TRIGGER` (frame number or trigger file)
  - `AMD_THREAD_TRACE_SPM`
  - default `start_frame = 10`
- Marker writers:
  - `si_emit_sqtt_userdata` (writes SQ_THREAD_TRACE_USERDATA regs)
  - event/barrier/user markers (`si_sqtt_write_event_marker`, `si_write_event_with_dims_marker`, `si_sqtt_describe_barrier_*`, `si_write_user_event`)
- Pipeline metadata path:
  - `si_sqtt_pipeline_is_registered`
  - `si_sqtt_register_pipeline`
  - `si_sqtt_add_code_object`
  - `si_sqtt_pipe_to_rgp_shader_stage`
  - `si_sqtt_describe_pipeline_bind`

**Dependencies**
- AMD common tracing/RGP helpers (`ac_sqtt`, `ac_rgp`, PM4 emit helpers).
- Winsys command submission/fences/buffer lists.
- Radeonsi barrier and CP DMA helpers; optional SPM integration.

**Integration role**
- Bridges runtime GPU execution with offline RGP tooling by controlling capture windows and emitting correlation metadata/events.
- Hooks into frame progression (`si_handle_sqtt`) to auto-trigger captures and retry on failed/partial traces.

**Risks**
- Global statics `num_frames` and `num_events` are process-global, not context-local; potential cross-context interference.
- Capture robustness depends on fence waits, barrier correctness, and trigger file unlink behavior.
- Manual record-list and code buffer ownership in destroy paths is error-prone if future paths add early exits.
- Resize path destroys/recreates CS objects; failure handling must stay consistent to avoid dangling state.

**Study notes**
- Trace one full capture flow: `si_handle_sqtt` start -> stop -> fence wait -> `ac_sqtt_get_trace` -> `ac_dump_rgp_capture`.
- Verify event ordering assumptions around draw/dispatch and barrier markers in callsites outside this file.
- When debugging missing captures, inspect trigger parsing, fence signaling, and `ac_sqtt_get_trace` failure/resize loop first.

