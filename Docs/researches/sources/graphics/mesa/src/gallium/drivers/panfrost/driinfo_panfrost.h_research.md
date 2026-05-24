# Research: sources/graphics/mesa/src/gallium/drivers/panfrost/driinfo_panfrost.h

Source group: `group-021092-b06d4c598afd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/gallium/drivers/panfrost/.clang-format`
- **Purpose**: Local formatting policy for Panfrost driver sources, inheriting parent style but overriding macro-aware and layout-specific behavior.
- **Important configuration**: `ColumnLimit: 80`, `AlignConsecutiveBitFields: Consecutive`, `SpaceBeforeParens: ControlStatementsExceptControlMacros`, `BreakStringLiterals: false`.
- **Key symbol list**: Large `ForEachMacros` allow clang-format to treat Panfrost/Mesa iteration and packing macros (`bi_foreach_*`, `mir_foreach_*`, `pan_pack`, `panvk_*`, etc.) like control-flow constructs.
- **Dependencies**: Depends on parent `.clang-format` and on macro naming stability in Panfrost/NIR/Mesa utility headers.
- **Integration role**: Prevents formatter from mangling macro-heavy GPU descriptor/IR traversal code; important for readability of generated-style packing code.
- **Risks / study notes**: New loop-like macros must be added here or formatting degrades; this file is a maintenance hotspot whenever macro APIs evolve.

## FILE: `sources/graphics/mesa/src/gallium/drivers/panfrost/driinfo_panfrost.h`
- **Purpose**: Declares Panfrost DRI configuration options exposed to users/runtime via driconf.
- **Important options**: AFBC toggles (`pan_afbc_tiled`, `pan_force_afbc_packing`, thresholds), CSF tiler chunk controls (`pan_csf_chunk_size`, `pan_csf_initial_chunks`, `pan_csf_max_chunks`), core masks, relaxed AFBC YUV import rule.
- **Dependencies**: DRI config macro framework (`DRI_CONF_*`) and runtime consumers in Panfrost driver init/config paths.
- **Integration role**: Runtime tuning layer for performance/memory behavior without recompiling.
- **Risks**: Misconfiguration can shift memory/perf behavior significantly (tiler chunk sizes, AFBC packing thresholds); typo in help text (`theshold`) indicates low-risk doc debt.
- **Study notes**: Correlate each option with where it is parsed and consumed in device/screen setup for debugging user reports.

## FILE: `sources/graphics/mesa/src/gallium/drivers/panfrost/meson.build`
- **Purpose**: Build graph for Panfrost Gallium driver, including common code and per-architecture static libs.
- **Important symbols**: `panfrost_versions = ['4','5','6','7','9','10','12','13','14']`; per-arch selection between `pan_jm.c` (pre-v10) and `pan_csf.c` (v10+); `-DPAN_ARCH=<ver>`.
- **Dependencies**: Meson targets/deps (`idep_nir`, `dep_libdrm`, `idep_pan_packers`, `idep_libpan_per_arch`), include dirs, shared driver sub-libs.
- **Integration role**: Central architecture fan-out mechanism; produces `libpanfrost-vX` variants linked into unified `libpanfrost`.
- **Risks**: Version list drift or missing source in one arch bucket causes silent feature skew/build breakage; shared file dual-inclusion (e.g., `pan_blend_cso.c`) relies on `PAN_ARCH` guards being correct.
- **Study notes**: Verify new architecture enablement always updates this list and `idep_libpan_per_arch` map consistently.

## FILE: `sources/graphics/mesa/src/gallium/drivers/panfrost/pan_blend_cso.c`
- **Purpose**: Blend shader cache lifecycle (generic build) and per-arch blend shader generation/compilation path (`PAN_ARCH` builds).
- **Important symbols**: `pan_blend_shader_cache_init/cleanup`, `GENX(pan_blend_get_shader_locked)`, `pan_lower_blend_constants`, `PAN_UBO_SYSVALS`, `pan_shader_compile`.
- **Dependencies**: NIR passes (`nir_shader_intrinsics_pass`), Pan compiler pipeline (`pan_preprocess_nir`, `pan_postprocess_nir`), pool allocator for binary upload, hash table cache.
- **Integration role**: Bridges high-level blend state to GPU executable blend shaders when fixed-function blending is insufficient.
- **Risks**: Cache key completeness is critical; wrong key fields can return invalid shaders. Locking contract is external (“locked” API) and misuse can race. Arch-specific assertions gate correctness.
- **Study notes**: Track how rt format/sample count/logicop/alpha-to-one propagate into key and NIR lowering; inspect PAN_ARCH<6 framebuffer lowering path for legacy quirks.

## FILE: `sources/graphics/mesa/src/gallium/drivers/panfrost/pan_blend_cso.h`
- **Purpose**: Type definitions and API for blend state metadata and blend shader cache objects.
- **Important symbols**: `struct pan_blend_info`, `struct panfrost_blend_state`, `struct pan_blend_shader_cache`, `struct pan_blend_shader`, `GENX(pan_blend_get_shader_locked)`.
- **Dependencies**: Gallium `pipe_blend_state`, Pan blend equation/types, hash table/pool infra, NIR types.
- **Integration role**: Shared contract between context state setup and draw-time command emission.
- **Risks**: Bitfield packing assumptions (`PIPE_MAX_COLOR_BUFS` width) and lock discipline around shader cache access are correctness-sensitive.
- **Study notes**: `load_dest_mask` and `enabled_mask` are precomputed hot-path accelerators used in cmdstream decisions.

## FILE: `sources/graphics/mesa/src/gallium/drivers/panfrost/pan_blit.c`
- **Purpose**: Blitter save/restore wrapper and Panfrost blit execution with AFBC legalization and batch synchronization.
- **Important symbols**: `panfrost_blitter_save`, `panfrost_blit_no_afbc_legalization`, `panfrost_blit`, `pan_legalize_format`, `panfrost_flush_all_batches`.
- **Dependencies**: Gallium `util_blitter`, pan resource format/legalization utilities, render condition handling.
- **Integration role**: Safe blit path that avoids recursive legalization and enforces batch boundaries around format conversions.
- **Risks**: Unsupported blits hit `UNREACHABLE`; legalization and flush ordering is essential to avoid stale/compressed layout hazards.
- **Study notes**: Distinguish no-legalization helper from full entrypoint; the latter always legalizes src/dst linear view formats first.

## FILE: `sources/graphics/mesa/src/gallium/drivers/panfrost/pan_bo.c`
- **Purpose**: Buffer object allocation, caching, mapping, import/export, refcounting, and wait/sync interactions with kernel BO/VM APIs.
- **Important symbols**: `panfrost_bo_create/unreference/import/export`, BO cache helpers (`panfrost_bo_cache_fetch/put/evict_*`), `panfrost_bo_wait`, `to_kmod_bo_flags`.
- **Dependencies**: `pan_kmod` BO/VM interfaces, pthread locks (`bo_cache.lock`, `bo_map_lock`), list/LRU infra, atomics, mmap/munmap, pandecode tracing hooks.
- **Integration role**: Core memory-management layer used by resources, descriptors, shader binaries, and batch scratch/shared allocations.
- **Risks**: Concurrency and lifetime are subtle (import vs unreference races explicitly handled). Cache correctness depends on flags and wait semantics. Shared BOs disable local wait shortcuts and caching.
- **Study notes**: Allocation fallback chain is intentional: cache-nowait → alloc → cache-wait → evict-all+alloc; useful for memory pressure debugging.

## FILE: `sources/graphics/mesa/src/gallium/drivers/panfrost/pan_bo.h`
- **Purpose**: BO flags/access model, `panfrost_bo` structure, and public BO API declarations.
- **Important symbols/config**: allocation flags (`PAN_BO_EXECUTE`, `GROWABLE`, `INVISIBLE`, `DELAY_MMAP`, `SHARED`, `SHAREABLE`), GPU access bits, inline helpers (`panfrost_bo_size/handle`, label setters).
- **Dependencies**: `pan_pool`, `kmod/pan_kmod.h`, util list/time/atomic types.
- **Integration role**: Canonical BO contract used across context/resource/cmdstream code.
- **Risks**: Flag combinations have strict semantics (`GROWABLE` implies invisible, delayed mmap differs from invisible). Misuse can break mapping or cache behavior.
- **Study notes**: `gpu_access` is a software-side optimization hint for wait elision; correctness still falls back to kernel wait for shared BOs.

## FILE: `sources/graphics/mesa/src/gallium/drivers/panfrost/pan_cmdstream.c`
- **Purpose**: Main draw/dispatch command stream construction, descriptor emission, shader/resource binding, state translation, and batch submission glue across Midgard/Bifrost/Valhall.
- **Important symbols**: `JOBX(...)` backend switch, state creators (`panfrost_create_*_state`), draw path (`prepare_draw`, `panfrost_draw_vbo`, `panfrost_single_draw_direct`, indirect path), compute path (`panfrost_launch_grid_on_batch`), descriptor emitters (`panfrost_emit_*` family), blend/varying/UBO/sysval logic, `GENX(panfrost_cmdstream_screen_init)`.
- **Dependencies**: Broad dependency surface: Gallium util helpers, Panfrost batch/job/resource/pool/shader modules, genxml pack macros, NIR metadata, AFBC/format utilities.
- **Integration role**: Central execution pipeline translating Gallium state and shader metadata into per-arch hardware descriptors and job chains.
- **Risks**: High complexity and arch conditionals (`PAN_ARCH` gates) make regressions likely when changing shared paths. Descriptor allocation failures frequently return `0`; callers must tolerate gracefully. Dirty-bit interactions are performance-critical and correctness-sensitive.
- **Study notes**: Focus first on `panfrost_update_state_3d` + `panfrost_update_shader_state` + `prepare_draw` as state machine core; then trace per-arch descriptor differences (<=7 fused RSD vs >=9 separated tables).

## FILE: `sources/graphics/mesa/src/gallium/drivers/panfrost/pan_cmdstream.h`
- **Purpose**: Command-stream shared structs/helpers and arch-conditional inline policy for descriptor/draw behavior.
- **Important symbols**: `PAN_GPU_SUPPORTS_*_INDIRECT`, `panfrost_rasterizer`, `panfrost_zsa_state`, `panfrost_vertex_state`, helpers like `panfrost_fs_required`, `pan_allow_forward_pixel_to_kill`, `pan_draw_mode`, `panfrost_emit_resources`.
- **Dependencies**: `PAN_ARCH` compile-time contract, genxml macros, context/job headers, Gallium draw/index enums.
- **Integration role**: Defines data layout used by `pan_cmdstream.c` and encapsulates small but critical policy decisions used in hot paths.
- **Risks**: Inline logic bugs propagate widely (e.g., FS-required predicate, overdraw flags). `PAN_ARCH` assumptions must match hardware capability and build slicing.
- **Study notes**: `panfrost_fs_required` is a key optimization/correctness gate for empty-FS paths and should be audited with blend/zs/pls interactions.

## FILE: `sources/graphics/mesa/src/gallium/drivers/panfrost/pan_context.c`
- **Purpose**: Gallium context implementation for Panfrost: state binding, clears/flush/barriers, query lifecycle, stream output, global buffers, synchronization, context creation/destruction.
- **Important symbols**: `panfrost_create_context`, `panfrost_destroy`, `panfrost_clear`, `panfrost_flush`, `panfrost_set_*` state hooks, query handlers (`begin/end/get_query_result`), `panfrost_get_blend`.
- **Dependencies**: Panfrost subsystems (BO, batch, shader, resource, fence, AFBC), Gallium helper utilities, DRM syncobj/sync-file APIs.
- **Integration role**: Front-door API layer from Gallium to Panfrost backend, including dirty tracking and CPU-side fallback logic (render condition, indirect emulation conditions).
- **Risks**: Dirty-flag correctness directly affects draw-time re-emission. Query result paths can force waits/flushes and affect perf. Synchronization object handling must remain leak/race free.
- **Study notes**: `panfrost_get_blend` is the policy bridge between blend CSO analysis and runtime framebuffer/shader typing; useful for debugging unexpected blend shader use.

## FILE: `sources/graphics/mesa/src/gallium/drivers/panfrost/pan_context.h`
- **Purpose**: Core Panfrost context/type definitions, dirty enums, shader keying/sysval schemas, and cross-module prototypes.
- **Important symbols/config**: `enum pan_dirty_3d`, `enum pan_dirty_shader`, `struct panfrost_context`, shader key structs (`panfrost_fs_key`, `panfrost_vs_key`), sysval encoding macros (`PAN_SYSVAL_*`, `PAN_UBO_SYSVALS`), resource table enum for Valhall.
- **Dependencies**: Broad include surface across encoder/job/resource/blend and Gallium/utility/compiler types.
- **Integration role**: Shared ABI-like header for context, shader varianting, and state tracking used by cmdstream/resource/shader modules.
- **Risks**: Any field/enum drift has wide blast radius. Bitmask widths and array bounds (`PIPE_MAX_*`) must stay aligned with Gallium constants.
- **Study notes**: Understand `dirty`/`dirty_shader` semantics and cleanup helpers (`panfrost_clean_state_3d`) before modifying draw/dispatch paths; sysval ID packing is central to constant buffer emission logic.

