# Research: sources/graphics/mesa/src/gallium/drivers/crocus/crocus_program_cache.c

Source group: `group-021012-b0fb078d12c9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/gallium/drivers/crocus/crocus_program_cache.c`
- **Purpose**: In-memory shader variant cache keyed by `(cache_id + driver key blob)`, plus backing BO storage for uploaded machine code used by GPU state packets.
- **Important symbols/config**: `struct keybox`, `crocus_find_cached_shader`, `crocus_upload_shader`, `crocus_cache_new_bo`, `crocus_alloc_item_data`, `find_existing_assembly`; 64-byte shader alignment; separate cache IDs (`BLORP`, `SF`, `CLIP`, etc.).
- **Dependencies**: Mesa hash table/ralloc, crocus BO APIs (`crocus_bo_alloc/map/unmap`), ELK prog data, BLORP hooks.
- **Integration role**: Bridge between shader compilation and draw/BLORP execution; also handles BO growth and forces state-base-address re-emit when BO changes.
- **Risks**: `keybox_equals` compares only payload bytes (not `cache_id`), while hash includes `cache_id`; correctness depends on hash-table collision behavior. Full-cache linear scans for assembly dedup can become expensive. BO resize invalidates prior addresses and requires careful dirty/state tracking.
- **Study notes**: Track lifetime ownership (`ralloc_steal` of prog data/params/system values) and when cache dedup reuses offsets vs creates new uploads.

## FILE: `sources/graphics/mesa/src/gallium/drivers/crocus/crocus_query.c`
- **Purpose**: Implements Gallium query objects (occlusion, timestamps, pipeline stats, SO overflow, conditional rendering, monitor queries) with per-gen paths.
- **Important symbols/config**: `struct crocus_query`, snapshot structs, `write_value`, `write_overflow_values`, `calculate_result_on_cpu`, optional MI_MATH GPU result path (`calculate_result_on_gpu`), `crocus_render_condition`.
- **Dependencies**: Pipe query API, batch/syncobj/fence infra, gen-specific `vtbl` register/memory store-load helpers, Intel perf monitor integration.
- **Integration role**: Connects command emission and synchronization to user-visible query APIs; also feeds render/compute predication state used by conditional rendering paths.
- **Risks**: Complex generation branches (`GFX_VER`, `GFX_VERx10`) and sync behavior differences can cause subtle stalls/timeouts. “No-wait” conditional render may be demoted. Predication and cross-engine (render vs compute) predicate propagation is fragile.
- **Study notes**: Follow query lifecycle (`create -> begin -> end -> get_result/resource`) and where `snapshots_landed` ordering is enforced via PIPE_CONTROL/store imm.

## FILE: `sources/graphics/mesa/src/gallium/drivers/crocus/crocus_resolve.c`
- **Purpose**: Central resolve/aux-state/cache-coherency logic for textures/render targets/depth-stencil before and after draw.
- **Important symbols/config**: `crocus_resource_prepare_access/finish_write`, `crocus_predraw_resolve_*`, `crocus_postdraw_update_resolve_tracking`, cache tracking sets (`render` hash, `depth` set), `crocus_hiz_exec`, `crocus_resolve_color`, `crocus_mcs_partial_resolve`.
- **Dependencies**: ISL aux state machine (`isl_aux_prepare_access`, transitions), BLORP resolve ops, PIPE_CONTROL flush helpers, shader binding/FB state in `crocus_context`.
- **Integration role**: Enforces correctness across auxiliary compression (CCS/MCS/HiZ), render-to-texture hazards, format/aux reinterpretation, and depth/stencil shadow updates.
- **Risks**: Missing a required flush/resolve can cause corruption or GPU hangs. Conservative flushes hurt performance. Gen-specific HiZ synchronization rules are strict and easy to regress.
- **Study notes**: Understand aux transitions per slice/layer and the two cache domains tracked (`render` vs `depth`) as a correctness contract around intra-batch reuse.

## FILE: `sources/graphics/mesa/src/gallium/drivers/crocus/crocus_resource.c`
- **Purpose**: Resource lifecycle and mapping layer: creation/import/export, BO allocation, modifiers, aux allocation/init, transfer map/unmap, invalidation, history-based flush bits.
- **Important symbols/config**: modifier selection (`select_best_modifier`), surface config (`crocus_resource_configure_main`), aux config/init (`crocus_resource_configure_aux`), transfer paths (`direct`, `tiled_memcpy`, `s8`, GPU staging copy), `crocus_invalidate_resource`, `crocus_flush_bits_for_history`.
- **Dependencies**: ISL layout APIs, DRM/i915 handles/modifiers, crocus bufmgr/BO map APIs, Gallium transfer helper, BLORP copy path.
- **Integration role**: Core memory and layout plumbing used by nearly all driver stages; also provides map-time resolve behavior and cache invalidation semantics for CPU/GPU coherence.
- **Risks**: Format/tiling/modifier mismatches can break sharing/import; map heuristics trade latency vs extra copies; stencil W-tiling software paths are error-prone; aux disable-on-export policy affects performance/correctness expectations.
- **Study notes**: Pay attention to when mapping triggers `crocus_resource_access_raw` and when busy resources shift to GPU staging copies to avoid stalls.

## FILE: `sources/graphics/mesa/src/gallium/drivers/crocus/crocus_resource.h`
- **Purpose**: Public resource-layer types and helper APIs for crocus resources, views, transfers, aux state, and common conversion helpers.
- **Important symbols/config**: `struct crocus_resource` (main + aux + shadow + sharing metadata), `struct crocus_surface`, `struct crocus_sampler_view`, aux APIs (`prepare_access`, `finish_write`, aux state get/set), history flush APIs.
- **Dependencies**: Gallium resource/screen types, ISL, Intel device info, crocus BO manager.
- **Integration role**: Contract between resource management, resolve/cache tracking, state emission, and shader/image/surface binding code.
- **Risks**: Misuse of aux APIs or layer/level range helpers can desync metadata from real contents. `READ_ONCE/WRITE_ONCE` macros in screen headers are relied on by query code paths.
- **Study notes**: This header encodes many invariants (packed depth/stencil handling, logical layers, aux semantics) that implementation files assume.

## FILE: `sources/graphics/mesa/src/gallium/drivers/crocus/crocus_screen.c`
- **Purpose**: Screen/device bring-up and capability publication; initializes compiler, buffer manager, disk cache, gen-specific vtables, and pipe_screen hooks.
- **Important symbols/config**: `crocus_screen_create`, `crocus_init_shader_caps`, `crocus_init_compute_caps`, `crocus_init_screen_caps`, `genX_call(...)`, driconf reads (`bo_reuse`, throttling, etc.).
- **Dependencies**: Intel device probing, virtio shim, ELK compiler, perf config, transfer helper, monitor/query infra.
- **Integration role**: Entry point wiring all global driver subsystems; exposes API capabilities consistent with hardware generation.
- **Risks**: Capability over/under-reporting can break CTS/app behavior. Early-return error paths appear to leak partially initialized allocations unless cleaned by caller conventions. Static name buffer is shared/non-thread-local.
- **Study notes**: Capability bits here must align with actual per-gen implementations in query/resource/state paths.

## FILE: `sources/graphics/mesa/src/gallium/drivers/crocus/crocus_screen.h`
- **Purpose**: Screen-level structs/prototypes, including the generation vtable used across crocus code.
- **Important symbols/config**: `struct crocus_vtable` function matrix (state upload, register load/store, BLT helpers, key population), `struct crocus_screen` global fields, constants (`CROCUS_MAX_TEXTURE_SAMPLERS`, alignments).
- **Dependencies**: Gallium screen API, ISL, Intel device/virtio, compiler enums, bufmgr.
- **Integration role**: Defines the dispatch boundary between generic crocus code and gen-specific implementations compiled from `crocus_state.c`, `crocus_query.c`, `crocus_blorp.c`, etc.
- **Risks**: Vtable completeness/consistency is critical; missing init or wrong function pointer can silently corrupt command streams.
- **Study notes**: Use this as the map for “where does this operation become gen-specific?”

## FILE: `sources/graphics/mesa/src/gallium/drivers/crocus/crocus_todo.txt`
- **Purpose**: Lightweight developer TODO scratchpad.
- **Important symbols/config**: Notes include “re-emit SURFACE_STATE_BASE_ADDRESS every batch”, per-gen rgb32 issues, gen6 vec4 push constants.
- **Dependencies**: None directly; references known driver debt.
- **Integration role**: Signals unresolved technical debt areas likely tied to state emission correctness/perf.
- **Risks**: Not authoritative; may be stale or incomplete.
- **Study notes**: Cross-check with current code paths (e.g., SBA re-emit logic in batch/state code) before treating as active work.

## FILE: `sources/graphics/mesa/src/gallium/drivers/crocus/driinfo_crocus.h`
- **Purpose**: Declares crocus driconf options exposed to users/debuggers.
- **Important symbols/config**: `dual_color_blend_by_location`, `disable_throttling`, `always_flush_cache`, `limit_trig_input_range`, `bo_reuse`, `lower_depth_range_rate`.
- **Dependencies**: DRI config macro framework; consumed in `crocus_screen_create`.
- **Integration role**: Runtime behavior toggles for perf/debug/workarounds without recompiling.
- **Risks**: Debug/perf toggles can change synchronization behavior and hide/expose bugs.
- **Study notes**: Match option semantics with where each flag is consumed in code (screen/context/state paths).

## FILE: `sources/graphics/mesa/src/gallium/drivers/crocus/gen4_blorp_exec.h`
- **Purpose**: Gen4/5-era BLORP pipeline packet emission helpers for VS/SF/WM/CC setup and state pointer programming.
- **Important symbols/config**: `dynamic_state_address`, `instruction_state_address`, `blorp_emit_*_state`, `blorp_emit_pipeline`; uses shader kernels from program cache BO.
- **Dependencies**: BLORP batch API, genxml packet builders, ELK prog_data, crocus batch URB fields.
- **Integration role**: Provides low-level 3D pipeline setup for BLORP operations on older gens where packet layout differs.
- **Risks**: Generation-specific thread counts/register block setup are brittle; wrong kernel pointers or URB settings can hard-fail GPU execution.
- **Study notes**: Correlate with `crocus_program_cache.c` because kernel offsets come from cache BO.

## FILE: `sources/graphics/mesa/src/gallium/drivers/crocus/meson.build`
- **Purpose**: Build graph for crocus driver and per-hardware-version static libs.
- **Important symbols/config**: `files_libcrocus`, per-gen loop building `crocus_per_hw_ver{40..80}` with `-DGFX_VERx10=...`, final `libcrocus` linkage with ISL/intel perf/compiler libs.
- **Dependencies**: GenXML pack sources, Mesa utility/intel internal deps, libdrm/valgrind.
- **Integration role**: Enforces the architecture split: common code + compiled-per-gen query/state/blorp/blt implementations selected at runtime.
- **Risks**: Missing a file in either common or per-gen lists causes link/runtime symbol gaps; macro-defined generation compiles can hide ifdefs that never get built.
- **Study notes**: This file explains why `crocus_query.c` can use `GFX_VER` compile-time branching while still supporting multiple gens in one driver.

