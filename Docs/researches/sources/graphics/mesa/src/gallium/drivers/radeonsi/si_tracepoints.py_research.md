# Research: sources/graphics/mesa/src/gallium/drivers/radeonsi/si_tracepoints.py

Source group: `group-021122-e29e3a6e2a31`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/gallium/drivers/radeonsi/si_texture.c`

- **Purpose:** Core radeonsi texture resource implementation: creation/import/export, tiling/surface layout selection, metadata (DCC/CMASK/HTILE), CPU transfer mapping, sparse commitment, and dma-buf modifier support.
- **Important symbols/configuration:**
  - Creation/layout: `si_choose_tiling`, `si_init_surface`, `si_texture_create_with_modifier`, `si_texture_create_object`.
  - Transfer path: `si_texture_transfer_map` / `si_texture_transfer_unmap`, staging helpers (`si_copy_to_staging_texture`, `si_copy_from_staging_texture`), multi-plane copy support.
  - Metadata control: `si_texture_discard_cmask`, `si_texture_disable_dcc`, `si_texture_discard_dcc`, `si_eliminate_fast_color_clear`, `si_set_tex_bo_metadata`.
  - External sharing: `si_texture_get_handle`, `si_texture_from_handle`, `si_texture_from_winsys_buffer`, modifier query/selection helpers.
  - Sparse textures: `si_texture_commit`, `si_get_sparse_texture_virtual_page_size`.
  - GFX branching is pervasive (`GFX6-11` vs `GFX12` behavior differs materially).
- **Dependencies:** Gallium `pipe_resource`/`pipe_transfer`; AMD surface/layout helpers (`ac_surface_*`, modifier helpers), winsys BO/metadata APIs (`ws->surface_init`, `buffer_get_handle`, `buffer_commit`, etc.), format utils (`util_format_*`), blit/copy paths (`si_gfx_blit`, `si_resource_copy_region`).
- **Integration role:** This file is the bridge between Gallium’s generic resource API and AMD-specific memory/surface hardware constraints, and it installs texture callbacks via `si_init_screen_texture_functions` and `si_init_context_texture_functions`.
- **Risks/hotspots:**
  - Documented unresolved multi-context ordering hazard when disabling DCC.
  - Many per-GPU workaround branches; easy regression surface when adding new formats/usages.
  - Handle export can trigger in-place reallocation/flushes and metadata mutation; interop-sensitive.
  - Imported non-dedicated images fall back to linear assumptions; correctness depends on producer behavior.
  - `si_copy_from_staging_texture` compressed path uses `util_format_get_nblocksx` for both width/height; verify if height should use Y-block helper.
- **Study notes:** Best read order: creation (`si_texture_create_with_modifier`), export/import (`si_texture_get_handle`/`si_texture_from_handle`), transfer map/unmap, then metadata disable/eliminate logic.

## FILE: `sources/graphics/mesa/src/gallium/drivers/radeonsi/si_tracepoints.py`

- **Purpose:** Tracepoint codegen definition for radeonsi u_trace + Perfetto integration.
- **Important symbols/configuration:**
  - `begin_end_tp(...)` helper emits paired `si_begin_*` / `si_end_*` tracepoints.
  - Defined tracepoints: `draw` (`count`) and `compute` (`group_x/y/z`).
  - Default enable list is built dynamically in `si_default_tps` (defaults enabled unless `tp_default_enabled=False`).
  - Output generation via `utrace_generate(...)` and `utrace_generate_perfetto_utils(...)`.
- **Dependencies:** Python `u_trace` generator module (loaded via `--import-path`), generated header dependency `si_perfetto.h`.
- **Integration role:** Build-time generator that produces C-side tracepoint scaffolding consumed by radeonsi tracing runtime (`si_utrace.c` and Perfetto device-side hooks).
- **Risks/hotspots:**
  - Runtime toggles and generated symbol names must stay aligned with C integration (`toggle_name`, `tp_perfetto` naming).
  - Very small default set now; missing tracepoints can limit profiling granularity.
- **Study notes:** If adding tracepoints, keep argument schemas and print formats stable; regenerate both normal u_trace outputs and perfetto utils together.

## FILE: `sources/graphics/mesa/src/gallium/drivers/radeonsi/si_utrace.c`

- **Purpose:** Runtime plumbing for radeonsi GPU timestamp tracing and flush submission into u_trace/Perfetto data source.
- **Important symbols/configuration:**
  - Timestamp record/read: `si_utrace_record_ts`, `si_utrace_read_ts`.
  - Init/fini: `si_utrace_init`, `si_utrace_fini`.
  - Submission flush: `si_utrace_flush`.
  - Duplicate timestamp suppression via `last_timestamp_cmd` + `last_timestamp_cmd_cdw`; writes `U_TRACE_NO_TIMESTAMP` marker.
  - GPU identity hash built from PCI tuple for DS device init.
- **Dependencies:** `si_perfetto.h` device-side helpers (`si_ds_*`), `util/u_trace_gallium.h`, hash utility, context/resource mapping (`si_buffer_map`, `si_emit_ts`).
- **Integration role:** Connects radeonsi command submission lifecycle with trace event timestamps and per-submission flush metadata queue.
- **Risks/hotspots:**
  - `si_utrace_flush` allocates `flush_data` without explicit null check.
  - Timestamp unit conversion depends on `clock_crystal_freq` interpretation; wrong units would skew traces globally.
  - Uses CPU mapping for timestamp reads; requires coherent synchronization assumptions.
- **Study notes:** Validate generated tracepoint symbols from `si_tracepoints.py` against this runtime and `si_perfetto.h` when updating tracing.

## FILE: `sources/graphics/mesa/src/gallium/drivers/radeonsi/si_utrace.h`

- **Purpose:** Public radeonsi utrace interface declaration.
- **Important symbols/configuration:** `si_utrace_init`, `si_utrace_fini`, `si_utrace_flush`.
- **Dependencies:** `si_pipe.h` for `struct si_context`; standard integer types.
- **Integration role:** Small API surface consumed by context lifecycle/submission paths.
- **Risks/hotspots:** Minimal on its own; correctness depends on call ordering (init before use, fini at teardown, flush per submission).
- **Study notes:** Keep header/API synchronized with any future changes in flush metadata type or tracing backend wiring.

