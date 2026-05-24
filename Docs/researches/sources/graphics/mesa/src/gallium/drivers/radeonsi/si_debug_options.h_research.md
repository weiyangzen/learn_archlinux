# Research: sources/graphics/mesa/src/gallium/drivers/radeonsi/si_debug_options.h

Source group: `group-021117-ce69dc1bf84a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/gallium/drivers/radeonsi/driinfo_radeonsi.h`

- **Purpose**: Declares radeonsi-specific DRI configuration options exposed to users/runtime.
- **Important symbols/configuration**:
  - `DRI_CONF_SECTION_PERFORMANCE`: enables `adaptive_sync` and `mesa_glthread_driver`.
  - `DRI_CONF_SECTION_DEBUG`: wraps radeonsi debug options.
  - `OPT_BOOL` / `OPT_INT`: local macros that prefix options with `radeonsi_`.
  - Includes `si_debug_options.h` to instantiate actual options.
- **Dependencies**: DRI config macro framework; `si_debug_options.h`.
- **Integration role**: Bridge between generic Mesa DRI config parsing and radeonsi option namespace.
- **Risks**: Macro misuse or include-order changes could silently mis-register options.
- **Study notes**: Read together with `si_debug_options.h` and the option-parsing path in radeonsi screen/context init.

---

## FILE: `sources/graphics/mesa/src/gallium/drivers/radeonsi/gfx11_query.c`

- **Purpose**: Implements GFX11 shader-query backend (primitives generated/emitted, streamout stats/overflow).
- **Important symbols/configuration**:
  - Buffer lifecycle: `gfx11_alloc_query_buffer`, `gfx11_release_query_buffers`.
  - Query ops: `gfx11_sh_query_begin/end/get_result/get_result_resource/destroy`.
  - GPU result path: `gfx11_sh_query_get_result_resource` launches compute shader (`sh_query_result_shader`) over SSBOs.
  - Atom integration: `emit_shader_query`, `si_mark_atom_dirty`, `SI_GS_QUERY_BUF`.
  - Fence protocol: per-chunk `fence` write via `si_cp_release_mem`, optional wait via `si_cp_wait_mem`.
- **Dependencies**: `si_pipe.h`, `si_query.h`, winsys buffer map, internal shader-buffer binding, command submission helpers, suballocator.
- **Integration role**: Connects Gallium query API to NGG/GS query memory layout and GPU-side reduction for buffer results.
- **Risks**:
  - Potential loop hazard in `for (;;)` chunk traversal if `end==0` path continues without advancing (needs careful validation in full context).
  - Correctness depends on refcount/list discipline across overlapping queries.
  - Synchronization assumptions rely on CP fence serialization and barrier calls.
- **Study notes**: Cross-check with query struct definitions in `si_query.h` and compute shader creation (`gfx11_create_sh_query_result_cs`) for memory layout contract.

---

## FILE: `sources/graphics/mesa/src/gallium/drivers/radeonsi/meson.build`

- **Purpose**: Defines radeonsi build graph, generated tracepoint sources, source lists, conditional deps, and final driver linkage.
- **Important symbols/configuration**:
  - `si_tracepoints` custom target generates `si_tracepoints.c/.h` and perfetto header.
  - `files_libradeonsi`: core compilation unit list (includes queried files here).
  - Feature gates: `with_gfx_compute`, `with_perfetto`, `amd_with_llvm`, `with_amdgpu_virtio`.
  - Per-GFX-version static libs from `si_state_draw.cpp` with `-DGFX_VER=...`.
  - `radeonsi-build-id` option injects `RADEONSI_BUILD_ID_OVERRIDE`.
- **Dependencies**: Meson options/deps (`dep_libdrm`, `dep_llvm`, `idep_aco`, etc.), generated headers, winsys/common libs.
- **Integration role**: Central composition point for radeonsi artifacts and compile-time feature selection.
- **Risks**: Conditional source/dependency mismatches can create link-time or feature-regression issues across configurations.
- **Study notes**: Track how compile options (`with_gfx_compute`, LLVM/ACO) alter runtime code paths in context/query/barrier/clear modules.

---

## FILE: `sources/graphics/mesa/src/gallium/drivers/radeonsi/si_barrier.c`

- **Purpose**: Implements cache/pipeline synchronization policy and packet emission across GFX6–GFX12.
- **Important symbols/configuration**:
  - Flag reduction/state tracking: `get_reduced_barrier_flags`.
  - Emitters: `gfx10_emit_barrier`, `gfx6_emit_barrier`; selected by `si_init_barrier_functions`.
  - Internal-op helpers: `si_barrier_before_internal_op`, `si_barrier_after_internal_op`, simple buffer wrappers.
  - API hooks: `si_memory_barrier`, `si_texture_barrier`, FB pre/post rendering barriers.
  - Uses PWS/ACQUIRE/RELEASE paths and generation-specific TS event semantics.
- **Dependencies**: `si_build_pm4.h`, query/task shader state helpers, coherency helpers (`si_make_CB_shader_coherent`, etc.), CP utility functions.
- **Integration role**: Core coherency contract used by buffer copies, clears, query result compute passes, framebuffer transitions.
- **Risks**:
  - Complexity of generation-specific behavior (GFX9 TS event quirks, GFX11/12 metadata handling) is error-prone.
  - State-based reduction can under/over-flush if counters/flags drift.
  - Security/TMZ path allocates separate scratch BO; must stay consistent with secure submission mode.
- **Study notes**: Map each `SI_BARRIER_*` flag to hardware packet effects; verify callsites in clear/copy/query paths for minimal but sufficient sync.

---

## FILE: `sources/graphics/mesa/src/gallium/drivers/radeonsi/si_buffer.c`

- **Purpose**: Buffer resource creation/allocation/mapping/invalidation/copy/clear plumbing for radeonsi.
- **Important symbols/configuration**:
  - Resource policy: `si_init_resource_fields` (domains/flags from usage/bind/debug/hw capabilities).
  - Allocation: `si_alloc_resource`; destruction: `si_resource_destroy`.
  - Map path: `si_buffer_transfer_map` with staging/upload fallback and invalidation heuristics.
  - Invalidate/reallocate: `si_invalidate_buffer`, `si_reallocate_buffer_change_flags`.
  - Copy/clear integration: `si_copy_buffer`, `si_clear_buffer`, `si_resource_copy_buffer`.
  - Screen/context hook install: `si_init_screen_buffer_functions`, `si_init_buffer_functions`.
- **Dependencies**: winsys BO APIs, uploader/suballocator helpers, barrier helpers, CP DMA and compute clear/copy paths.
- **Integration role**: Central memory-object layer connecting Gallium resource API with AMD winsys BO semantics and coherency logic.
- **Risks**:
  - Mapping heuristics are nuanced; mistakes can cause stalls or stale data.
  - Buffer replacement/rebind must remain atomic-enough for multi-context sharing assumptions.
  - Sparse/userptr/shared/fixed-address edge cases constrain invalidation paths.
- **Study notes**: Follow `PIPE_MAP_*` flag transitions in `si_buffer_transfer_map`; correlate with `valid_buffer_range` and barrier usage.

---

## FILE: `sources/graphics/mesa/src/gallium/drivers/radeonsi/si_build_pm4.h`

- **Purpose**: Macro/inline helper layer for constructing PM4 command packets with register-tracking optimizations.
- **Important symbols/configuration**:
  - Command-buffer framing macros: `radeon_begin/end/emit`.
  - Register setters: `radeon_set_*`, `radeon_opt_set_*` families for config/context/SH/UCONFIG.
  - Generation-specific buffered register helpers: `gfx11_*`, `gfx12_*`.
  - User-data base selector: `si_get_user_data_base(...)`.
- **Dependencies**: `si_pipe.h`, `ac_cmdbuf_*` helpers, tracked register state in `si_context`.
- **Integration role**: Foundational emit API used throughout barrier, CP DMA, state programming, and draw/compute setup.
- **Risks**:
  - Macro-heavy interface can hide side effects and complicate debugging.
  - Correctness depends on register enum/value tracking consistency and compile-time gfx-version assumptions.
- **Study notes**: Treat as “packet DSL”; inspect callsites rather than macros alone to understand effective emitted sequences.

---

## FILE: `sources/graphics/mesa/src/gallium/drivers/radeonsi/si_clear.c`

- **Purpose**: Implements color/depth/stencil clear strategy selection (fast clear via metadata, compute clear, gfx blit fallback).
- **Important symbols/configuration**:
  - Clear scheduling structs/helpers: `si_clear_info`, `si_execute_clears`, init helpers.
  - DCC parameter logic: `gfx8_get_dcc_clear_parameters`, `gfx11_get_dcc_clear_parameters`.
  - Fast clear orchestrator: `si_fast_clear`; compute path: `si_fb_clear_via_compute`.
  - API entry points: `gfx6_clear`, `gfx12_clear`, `si_clear_render_target`, `si_clear_depth_stencil`.
  - Compute-fast-clear reusable path: `si_compute_fast_clear_image`.
- **Dependencies**: texture metadata layout, barrier APIs, compute clear/image kernels, blitter utilities.
- **Integration role**: Performance-critical policy module balancing compression-aware clears and fallback paths per GPU generation.
- **Risks**:
  - Many hardware/format-specific conditions; easy regression in corner formats/MSAA/mips/layers.
  - Metadata coherency (DCC/CMASK/HTILE dirty masks) must stay consistent with barrier/decompress paths.
  - Several documented workarounds/hacks indicate fragile behavior on specific ASICs.
- **Study notes**: Build decision tree by generation (<=GFX10.3 vs GFX11 vs GFX12) and metadata type (DCC/CMASK/HTILE).

---

## FILE: `sources/graphics/mesa/src/gallium/drivers/radeonsi/si_context.c`

- **Purpose**: Creates/destroys radeonsi contexts and wires core callbacks, allocators, aux contexts, and reset handling.
- **Important symbols/configuration**:
  - Lifecycle: `si_create_context`, `si_destroy_context`.
  - Reset/debug callbacks: `si_get_reset_status`, `si_set_device_reset_callback`, `si_set_debug_callback`.
  - Logging/noop/thread pinning hooks: `si_set_log_context`, `si_set_context_param`, `si_set_frontend_noop`.
  - Aux context management: `si_get_aux_context`, `si_put_aux_context_flush`.
- **Dependencies**: winsys context APIs, uploader/suballocator/slab allocators, gfx/mm init modules, hash/dynarray utilities.
- **Integration role**: Top-level orchestration point that binds all submodules (buffer, fence, textures, gfx/mm pipelines).
- **Risks**:
  - Complex init/fail cleanup paths; resource leaks or partial-init misuse are common risk areas.
  - Reset recovery touches aux/async contexts and must remain race-safe.
- **Study notes**: Trace initialization order; many downstream modules assume fields/callbacks are populated here.

---

## FILE: `sources/graphics/mesa/src/gallium/drivers/radeonsi/si_cp_dma.c`

- **Purpose**: Implements CP DMA clear/copy/write-data helpers and related synchronization/workarounds.
- **Important symbols/configuration**:
  - Packet emission core: `si_emit_cp_dma`.
  - Public operations: `si_cp_dma_clear_buffer`, `si_cp_dma_copy_buffer`, `si_cp_write_data`, `si_cp_copy_data`.
  - Sync/ordering helpers: `si_cp_dma_prepare`, `si_cp_dma_wait_for_idle`, `CP_DMA_SYNC/RAW_WAIT/CLEAR`.
  - Legacy workaround: `si_cp_dma_realign_engine` for alignment-sensitive ASICs.
- **Dependencies**: PM4 emit helpers, barrier direct emit, winsys buffer list APIs, compute-copy fallback chooser in caller paths.
- **Integration role**: Low-level copy/clear engine used when compute path is unsuitable or as fallback.
- **Risks**:
  - Alignment and per-family workaround logic is subtle; mistakes can cause severe perf drops or data hazards.
  - Secure/TMZ submission toggling must match resource encryption state.
- **Study notes**: Compare CP DMA path vs compute path selection in `si_buffer.c` for performance/coherency implications.

---

## FILE: `sources/graphics/mesa/src/gallium/drivers/radeonsi/si_cp_utils.c`

- **Purpose**: Thin wrappers around AC command-buffer CP release/acquire/pfp-sync utilities with radeonsi context semantics.
- **Important symbols/configuration**:
  - `si_cp_release_mem_pws`, `si_cp_acquire_mem_pws`, `si_cp_release_acquire_mem_pws`.
  - `si_cp_acquire_mem` (includes pre-GFX10 quirks and context-roll behavior).
  - `si_cp_pfp_sync_me`.
- **Dependencies**: `ac_cmdbuf_cp.h`, `si_pipe.h`, SQTT tracing hooks.
- **Integration role**: Shared synchronization primitive layer used heavily by barrier logic.
- **Risks**:
  - Small wrappers but high impact: wrong engine/stage/gcr bits can break coherency globally.
- **Study notes**: Read in tandem with `si_barrier.c`; this file is mechanism, barrier file is policy.

---

## FILE: `sources/graphics/mesa/src/gallium/drivers/radeonsi/si_debug.c`

- **Purpose**: Command stream capture/logging, debug-state dumps, BO list diagnostics, and VM fault reporting.
- **Important symbols/configuration**:
  - CS snapshot and lifecycle: `si_save_cs`, `si_destroy_saved_cs`.
  - IB parsing/log chunks: `si_parse_current_ib`, `si_log_cs`, `si_log_hw_flush`.
  - Debug registers dump: `si_dump_debug_registers`.
  - BO list reporting: `si_dump_bo_list`.
  - Fault path: `si_check_vm_faults` (collects logs and exits).
- **Dependencies**: AC debug/parser, ddebug utilities, winsys register/buffer-map APIs, u_log infra.
- **Integration role**: Observability backbone for diagnosing hangs/faults/perf issues in radeonsi command submission.
- **Risks**:
  - Debug paths can be expensive and intrusive; some paths run external commands (`umr`) and can fail silently.
  - Fault handler exits process after dump, which is intentional but disruptive.
- **Study notes**: Useful entrypoint for understanding actual emitted PM4 and residency when chasing coherency bugs.

---

## FILE: `sources/graphics/mesa/src/gallium/drivers/radeonsi/si_debug_options.h`

- **Purpose**: Defines radeonsi runtime debug/perf options (expanded by macros from `driinfo_radeonsi.h`).
- **Important symbols/configuration**:
  - Boolean toggles: shader compilation/logging behavior, cache behavior, clear/zerovram, DCC/MSAA, etc.
  - Integer knobs: `tc_max_cpu_storage_size`, `max_vram_map_size`.
  - Ends by `#undef OPT_BOOL` / `#undef OPT_INT` to avoid macro leakage.
- **Dependencies**: Requires `OPT_BOOL`/`OPT_INT` macro definitions from includer.
- **Integration role**: Central catalog of user-facing driver knobs influencing buffer, clear, shader, and debug behavior.
- **Risks**: Option interactions can cause non-obvious behavior changes (perf cliffs, debugging side effects).
- **Study notes**: Correlate each option with use sites (`DBG(...)` checks and `screen->options.*`) to map operational impact.

