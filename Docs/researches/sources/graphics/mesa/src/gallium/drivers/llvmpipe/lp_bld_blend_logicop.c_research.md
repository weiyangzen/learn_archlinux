# Research: sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_bld_blend_logicop.c

Source group: `group-021063-0d26ddc08460`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_bld_alpha.c`
- **Purpose:** Emits LLVM IR for fixed-function alpha test and updates lane mask state.
- **Important symbols/config:** `lp_build_alpha_test(...)`; float alpha/ref are clamped and converted to 8-bit UNORM when render target is an `rgba8` variant.
- **Dependencies:** `util_format_is_rgba8_variant`, Gallivm builders (`lp_build_cmp`, clamp/convert helpers), mask flow (`lp_build_mask_update`, `lp_build_mask_check`).
- **Integration role:** Sits in fragment pipeline before later tests/writes; feeds kill mask for subsequent stages.
- **Risks/study notes:** Hardcoded precision path for rgba8 variants (`FIXME`); duplicated conversion work (comment notes optimization reliance in LLVM).

## `sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_bld_alpha.h`
- **Purpose:** Public declaration for alpha-test IR builder.
- **Important symbols/config:** `lp_build_alpha_test(...)` signature carries compare func, format desc, mask context, and optional branch.
- **Dependencies:** `gallivm/lp_bld.h`, forward declarations for format/type/mask structs.
- **Integration role:** Interface consumed by fragment codegen units.
- **Risks/study notes:** API assumes caller passes type/format pair consistent with color-buffer precision expectations in `.c`.

## `sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_bld_blend.c`
- **Purpose:** Core blend equation/factor IR generation with algebraic optimizations and special normalized-integer handling.
- **Important symbols/config:** `lp_build_blend`, `lp_build_blend_func`, `lp_build_blend_func_commutative`, `lp_build_blend_func_reverse`, `lp_build_alpha_to_coverage`.
- **Dependencies:** Pipe blend enums, Gallivm arithmetic/logic/pack/unpack helpers.
- **Integration role:** Shared blend math backend used by AoS (and related) blend paths.
- **Risks/study notes:** Complex SNORM inverse-factor path has explicit hacky clamping comments; portability caveat around pack/clamp intrinsics on non-SSE2/Altivec targets.

## `sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_bld_blend.h`
- **Purpose:** Blend/logicop API surface.
- **Important symbols/config:** Declares `lp_build_blend`, `lp_build_blend_aos`, `lp_build_logicop`, blend func helpers, and `lp_build_alpha_to_coverage`.
- **Dependencies:** Pipe defines, Gallivm init/builder headers, format enums.
- **Integration role:** Glue header used by raster/fragment codegen paths.
- **Risks/study notes:** `lp_build_blend(..., optimise_only)` contract is subtle (`NULL` possible), so callers must branch accordingly.

## `sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_bld_blend_aos.c`
- **Purpose:** AoS-specific LLVM IR generation for blending, logicop fallback, dual-source factors, and colormask application.
- **Important symbols/config:** `lp_build_blend_aos(...)`; cached factor context (`lp_build_blend_aos_context`); swizzle logic for RGB vs A factors.
- **Dependencies:** Format description/sanitize helpers, Gallivm swizzle/bitarith helpers, pipe blend state.
- **Integration role:** Historical/benchmarking AoS route; can be selected where SoA overhead may not amortize.
- **Risks/study notes:** Many factor corner cases (no dst alpha, SNORM saturate semantics, dual-source) make correctness sensitive; comments note reliance on pre-sanitized blend factors in some no-alpha formats.

## `sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_bld_blend_logicop.c`
- **Purpose:** Maps `PIPE_LOGICOP_*` modes to LLVM bitwise ops.
- **Important symbols/config:** `lp_build_logicop(builder, logicop_func, src, dst)`.
- **Dependencies:** LLVM C API bitwise builders; pipe logicop enums.
- **Integration role:** Invoked by blend path when `logicop_enable` is set and data is integer.
- **Risks/study notes:** Assumes `src`/`dst` type match; floating logicop is intentionally bypassed by caller.

## `sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_bld_depth.c`
- **Purpose:** Generates LLVM IR for depth/stencil compare/update, load/store swizzle paths, and occlusion counting.
- **Important symbols/config:** `lp_depth_type`, `lp_build_depth_stencil_test`, `lp_build_depth_stencil_load_swizzled`, `lp_build_depth_stencil_write_swizzled`, `lp_build_occlusion_count`.
- **Dependencies:** Format descriptors/swizzles, Gallivm compare/pack/swizzle/intrinsics, CPU capability checks.
- **Integration role:** Central fixed-function Z/S block in fragment pipeline, including mask propagation and final packed write values.
- **Risks/study notes:** Very format/layout-sensitive (bit shifts/masks, 32/64-bit special paths, quad swizzles); numerous architecture/perf caveats and comments about tricky LLVM codegen patterns.

## `sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_bld_depth.h`
- **Purpose:** Public interface for depth/stencil IR builder and helpers.
- **Important symbols/config:** Prototypes for depth type derivation, Z/S test, swizzled load/write, occlusion count.
- **Dependencies:** Pipe state, Gallivm base types.
- **Integration role:** Included by raster/FS codegen components.
- **Risks/study notes:** Callers must keep `z_src_type`, `format_desc`, and masks aligned with `.c` assumptions.

## `sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_bld_interp.c`
- **Purpose:** Builds interpolation math for position and shader inputs (SoA quads), including center/sample/centroid modes and indirect access.
- **Important symbols/config:** `lp_build_interp_soa_init`, `lp_build_interp_soa`, `lp_build_interp_soa_update_*`, centroid helper logic, precomputed quad offsets.
- **Dependencies:** TGSI interpolation enums/tokens, Gallivm math/flow/gather helpers, sample mask/position arrays.
- **Integration role:** Feeds per-fragment inputs and position/w for fragment execution and perspective correction.
- **Risks/study notes:** Multisample centroid/sample rules are nuanced; comments call out LLVM-generated code quality concerns and precision/perf tradeoffs.

## `sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_bld_interp.h`
- **Purpose:** Declares interpolation modes, shader input metadata, and SoA interpolation context/API.
- **Important symbols/config:** `enum lp_interp`, `struct lp_shader_input`, `struct lp_build_interp_soa_context`.
- **Dependencies:** Gallivm type/build headers and TGSI exec constants.
- **Integration role:** Contract between setup/FS codegen and interpolation implementation.
- **Risks/study notes:** Context contains many cached arrays/pointers; lifecycle and indexing (`attrib+1` convention) are easy to misuse.

## `sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_clear.c`
- **Purpose:** Pipe clear entrypoint for llvmpipe context.
- **Important symbols/config:** `llvmpipe_clear(...)`; applies render condition, derived clear-state update, optional perf flag disabling depth clear.
- **Dependencies:** `llvmpipe_check_render_cond`, `llvmpipe_update_derived_clear`, `lp_setup_clear`, `LP_PERF`.
- **Integration role:** Wires Gallium clear API to setup/raster backend.
- **Risks/study notes:** No masking/scissor behavior internally (delegates full-buffer semantics to setup path); perf debug flags can silently alter expected clears.

## `sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_clear.h`
- **Purpose:** Declares llvmpipe clear function.
- **Important symbols/config:** `llvmpipe_clear` signature includes color/depth/stencil/scissor params.
- **Dependencies:** `pipe/p_state.h`.
- **Integration role:** Included by context initialization and state modules.
- **Risks/study notes:** Signature exposes masks/scissor even though current implementation is simple pass-through.

## `sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_context.c`
- **Purpose:** Context creation/destruction and core pipe callback wiring.
- **Important symbols/config:** `llvmpipe_create_context`, `llvmpipe_destroy`, render condition handlers, reset-status emulation, texture barrier, fence sync.
- **Dependencies:** Draw module, setup/raster modules, upload/blitter, shader init functions, optional LLVM global context and libdrm hooks.
- **Integration role:** Main bootstrap for llvmpipe runtime object graph and function-table registration.
- **Risks/study notes:** Large teardown path with many owned resources; reset emulation depends on filesystem timestamp logic and short reset window.

## `sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_context.h`
- **Purpose:** Defines `struct llvmpipe_context` and public constructor/helper.
- **Important symbols/config:** Extensive state caches (shaders, samplers/views/images/buffers), dirty flags, query tracking, setup/draw/blitter pointers, LLVM context refs.
- **Dependencies:** Gallium pipe context + llvmpipe-specific state headers.
- **Integration role:** Shared central state accessed across draw/setup/query/flush paths.
- **Risks/study notes:** Highly coupled structure; correctness depends on consistent dirty-bit discipline and resource ref management.

## `sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_cs_tpool.c`
- **Purpose:** Compute-specific thread pool with per-task iteration slicing and per-thread local memory.
- **Important symbols/config:** `lp_cs_tpool_create/destroy`, `lp_cs_tpool_queue_task`, `lp_cs_tpool_wait_for_task`, worker loop with `iter_per_thread`/remainder handling.
- **Dependencies:** util thread primitives/list utilities, compute job metadata (`lp_cs_job_info` via included headers), FP state helpers.
- **Integration role:** Dispatch backend for compute/task/mesh execution chunks.
- **Risks/study notes:** Work partitioning is dynamic and lock-based; denorm-flush toggling depends on shader stage and must stay paired with state restore paths.

## `sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_cs_tpool.h`
- **Purpose:** Declares compute thread pool/task structures and API.
- **Important symbols/config:** `struct lp_cs_tpool`, `struct lp_cs_tpool_task`, `lp_cs_local_mem`, callback typedef.
- **Dependencies:** util threading/list, `lp_state_cs.h`, limits (`LP_MAX_THREADS`).
- **Integration role:** Shared interface for compute scheduler and worker consumers.
- **Risks/study notes:** Header guard/comment mismatch (`LP_CS_QUEUE` / `LP_BIN_QUEUE`) is cosmetic but confusing for maintenance.

## `sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_debug.h`
- **Purpose:** Debug/perf flag definitions and debug-print helper.
- **Important symbols/config:** `LP_DEBUG`, `LP_PERF`, `DEBUG_*`, `PERF_*`, `LP_DBG(...)`.
- **Dependencies:** util debug/printf infra.
- **Integration role:** Global runtime toggles used across llvmpipe for diagnostics and behavior overrides.
- **Risks/study notes:** Perf flags change rendering semantics (e.g., no depth/blend/shade), useful for profiling but can mislead functional testing.

## `sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_draw_arrays.c`
- **Purpose:** Implements `pipe->draw_vbo`: maps buffers, prepares stage resources, invokes draw module, cleans up.
- **Important symbols/config:** `llvmpipe_draw_vbo`, `llvmpipe_init_draw_funcs`.
- **Dependencies:** draw module API, indirect draw utility, llvmpipe prepare/cleanup sampling and images, query/statistics toggles.
- **Integration role:** Primary non-compute draw submission path from Gallium front-end into llvmpipe pipeline.
- **Risks/study notes:** Always `draw_flush` at end (commented TODO to narrow conditions); correct map/unmap symmetry is critical around user/resource buffers.

## `sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_fence.c`
- **Purpose:** Fence implementation for software raster synchronization plus optional sync-fd interop.
- **Important symbols/config:** `lp_fence_create/destroy/signal/wait/timedwait/signalled`; libdrm paths for `fence_get_fd` and imported sync-fd creation.
- **Dependencies:** C11 threads, util timespec helpers, optional libsync/drm dma-buf ioctls, context list iteration for forced completion.
- **Integration role:** Synchronization primitive used by flush/finish and external fence APIs.
- **Risks/study notes:** Dual-mode (SW vs sync-fd) behavior is subtle; sync-fd export path blocks all contexts to emulate correctness.

## `sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_fence.h`
- **Purpose:** Fence type definitions and API declarations.
- **Important symbols/config:** `enum lp_fence_type`, `struct lp_fence`, inline `lp_fence_reference` and `lp_fence_issued`.
- **Dependencies:** util threading/inlines, pipe state.
- **Integration role:** Shared synchronization contract for llvmpipe modules and Gallium hooks.
- **Risks/study notes:** Inline `lp_fence_reference` assumes valid pointers/references; misuse with nulls would be unsafe.

## `sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_flush.c`
- **Purpose:** Flush/finish operations and resource hazard flushing.
- **Important symbols/config:** `llvmpipe_flush`, `llvmpipe_finish`, `llvmpipe_flush_resource`.
- **Dependencies:** draw flush, setup flush, raster fence, fence APIs, screen context list scanning.
- **Integration role:** Central synchronization barrier between producer/consumer stages and CPU access.
- **Risks/study notes:** `flush_resource` may force full `finish` for hazards; conservative but can be expensive.

## `sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_flush.h`
- **Purpose:** Declarations for flush/finish/resource-flush helpers.
- **Important symbols/config:** Function prototypes and argument contracts.
- **Dependencies:** util compiler header and forward declarations.
- **Integration role:** Included by context/resource/surface code needing synchronization.
- **Risks/study notes:** `do_not_block` semantics in `llvmpipe_flush_resource` are easy to mis-handle by callers expecting implicit progress.

## `sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_jit.c`
- **Purpose:** Builds LLVM type layouts for JIT-visible structs and converts Gallium resource state into JIT runtime descriptors.
- **Important symbols/config:** `lp_jit_init_types`, `lp_jit_init_cs_types`, `lp_jit_*_from_pipe`/`*_from_bda` helpers, struct layout validation via `LP_CHECK_*`.
- **Dependencies:** LLVM C API, Gallivm format/resource type builders, llvmpipe resource internals, format/stride helpers.
- **Integration role:** Boundary layer between C-side driver state and generated shader function ABI.
- **Risks/study notes:** Layout/offset correctness is critical ABI contract; many per-target/resource corner cases (arrays, sparse, 3D-as-2D view, tex2d-from-buffer).

## `sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_jit.h`
- **Purpose:** Defines JIT ABI structs, enum field indices/macros, and function pointer signatures for fragment/linear/compute shaders.
- **Important symbols/config:** `lp_jit_context`, `lp_jit_thread_data`, `lp_jit_linear_context`, `lp_jit_cs_context`, `lp_jit_frag_func`, `lp_jit_cs_func`.
- **Dependencies:** Gallivm JIT struct helpers, pipe state, texture/resource types.
- **Integration role:** Shared ABI contract used by codegen and runtime dispatch.
- **Risks/study notes:** Field ordering must stay in lockstep with enum indices and `lp_jit.c` type construction; accidental reordering is high-risk.

## `sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_limits.h`
- **Purpose:** Central implementation limits/constants for llvmpipe.
- **Important symbols/config:** Tile size (`TILE_ORDER=6`, `TILE_SIZE=64`), texture limits, `LP_MAX_SAMPLES=8`, `LP_MAX_THREADS=32`, shader/setup variant caps.
- **Dependencies:** None beyond compile-time use.
- **Integration role:** Used across allocation, scheduling, and capability reporting logic.
- **Risks/study notes:** Limits encode assumptions (32-bit signed offsets, variant cache bounds) that affect performance and correctness tradeoffs.

## `sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_linear.c`
- **Purpose:** SSE-gated linear raster fallback/fast execution path orchestration for fragment variants over rectangular spans.
- **Important symbols/config:** `lp_fs_linear_run`, `lp_linear_check_variant`, interpolation-mask discovery (`check_linear_interp_mask_a/b`), debug fallback coloring.
- **Dependencies:** CPU detect/SSE, linear sampler/interp helpers (`lp_linear_priv.h`), FS variant metadata/key state.
- **Integration role:** Enables alternative spanline pipeline when variant/state constraints allow, otherwise declines.
- **Risks/study notes:** Strict assumptions (constant `w`, const range, sampler/interp constraints); comments note heuristic/path-selection compromises and potential precision differences.

## `sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_linear_fastpath.c`
- **Purpose:** Specialized linear full-pipeline fastpaths (notably blit-like shaders) and selector.
- **Important symbols/config:** `lp_linear_blit_rgba_blit`, `lp_linear_blit_rgb1_blit`, debug `lp_linear_purple`, `lp_linear_check_fastpath`.
- **Dependencies:** SSE build, util rect/surface helpers, FS variant kind/key/sampler state.
- **Integration role:** Early substitution of whole linear execution with compact hand-written routines for matching variants.
- **Risks/study notes:** Highly format/state-specific checks; any drift between shader assumptions and key validation can yield silent misrender or fallback misses.

