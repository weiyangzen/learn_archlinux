# Research: sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_rast_linear_fallback.c

Source group: `group-021064-9c6d29db0f01`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_linear_interp.c`
- **Purpose:** SSE-only fast interpolation of fragment inputs for the linear (non-swizzled) rectangle/blit path, producing packed 8-bit rows.
- **Important symbols/config:** `float_to_{u,s}fixed_1_15`, `interp_0_8`, `lp_linear_init_interp`, `lp_linear_init_noop_interp`, `DETECT_ARCH_SSE`, `FIXED15_ONE`.
- **Dependencies:** `util/u_sse.h`, `util/u_math.h`, `lp_linear_priv.h`, `FAIL` macro and llvmpipe debug flags.
- **Integration role:** Initializes per-attribute row generators used by linear JIT shaders; chooses row-recompute vs cached row (`interp_noop`) based on `dady==0`.
- **Risks:** Strict `0..1` corner checks can reject fast path; exact float zero checks for `dsdy`; 1.15 quantization/clamping can introduce small precision drift; SSE-disabled builds always return `false`.
- **Study notes:** Track how `usage_mask`, perspective premultiply (`oow`), and RGBA→BGRA swizzle match sampler/output expectations.

## FILE: `sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_linear_priv.h`
- **Purpose:** Internal contract for linear fast path samplers/interpolators and fetch function polymorphism.
- **Important symbols/config:** `lp_linear_elem`, `lp_linear_sampler`, `lp_linear_interp`, `is_*_sampler` helpers, `FAIL`.
- **Dependencies:** Gallium sampler/texture state enums, SSE types under `DETECT_ARCH_SSE`.
- **Integration role:** Shared state layout used by `lp_linear_sampler.c`, `lp_linear_interp.c`, and linear raster/JIT entrypoints.
- **Risks:** Fixed row buffers (`row[64]`) and width alignment assumptions require tile-width discipline.
- **Study notes:** Useful anchor header to understand fast-path eligibility checks and per-row fetch callback flow.

## FILE: `sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_linear_sampler.c`
- **Purpose:** SSE-optimized texture row fetch/stretches for linear path, handling nearest/linear filtering, clamping, and channel order transforms.
- **Important symbols/config:** Fixed-point constants (`FIXED16_*`), fetch kernels (`fetch_*`), `sampler_is_nearest`, `lp_linear_init_sampler`, `lp_linear_check_sampler`.
- **Dependencies:** `lp_linear_sampler_tmp.h` template instantiations, SSE lerp/stretch helpers, texture metadata from `lp_jit_texture`.
- **Integration role:** Chooses a specific row-fetch function pointer based on filter, wrap, alignment, axis alignment, format, and `rgba_order`.
- **Risks:** Highly branchy function-pointer selection matrix; non-obvious hardcoded `foo = 1` coordinate offset is brittle/readability risk; strict format/wrap constraints reject many cases.
- **Study notes:** Start from `lp_linear_init_sampler` decision tree, then inspect chosen fetch implementations for performance behavior.

## FILE: `sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_linear_sampler_tmp.h`
- **Purpose:** Macro template that generates format/order-specific nearest and linear fetch helpers.
- **Important symbols/config:** `FETCH_TYPE`, `OP`, `OP128`, `NO_MEMCPY`, generated `fetch_*` variants.
- **Dependencies:** Macro context from including file (`lp_linear_sampler.c`), fixed-point fields in `lp_linear_sampler`.
- **Integration role:** Avoids duplicated per-format code while reusing BGRA core linear kernels and post-conversion paths.
- **Risks:** Macro indirection complicates debugging and symbol tracing; behavior depends on include-time macro correctness.
- **Study notes:** Read once with one instantiation (e.g., `bgrx_swapped`) to map template pattern, then trust generated family.

## FILE: `sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_memory.c`
- **Purpose:** Defines a globally aligned fallback tile buffer.
- **Important symbols/config:** `lp_dummy_tile`, `LP_MIN_VECTOR_ALIGN`, `TILE_SIZE`.
- **Dependencies:** `lp_limits.h`, `lp_memory.h`.
- **Integration role:** Used as safe dummy storage in some out-of-memory/placeholder paths.
- **Risks:** Shared global buffer means misuse could hide bugs if written unexpectedly.
- **Study notes:** Small but central for fail-safe behavior in rasterization setup.

## FILE: `sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_memory.h`
- **Purpose:** Declares shared aligned dummy tile storage.
- **Important symbols/config:** `extern alignas(LP_MIN_VECTOR_ALIGN) uint8_t lp_dummy_tile[...]`.
- **Dependencies:** compiler alignment macros, llvmpipe limits.
- **Integration role:** Included by raster internals (`lp_rast_priv.h`) for fallback tile access.
- **Risks:** None beyond global mutable state semantics.
- **Study notes:** Reference point for memory-alignment assumptions in JIT/raster code.

## FILE: `sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_perf.c`
- **Purpose:** Stores/resets/prints llvmpipe performance counters.
- **Important symbols/config:** global `lp_count`, `lp_reset_counters`, `lp_print_counters`, `DEBUG_COUNTERS`.
- **Dependencies:** `lp_perf.h`, debug print infra.
- **Integration role:** Diagnostic output for coverage/binning/shading/compile behavior.
- **Risks:** Percentage calculations divide by totals that may be zero, yielding debug NaN/inf output.
- **Study notes:** Correlate counters with `LP_COUNT` call sites in rasterization code for perf triage.

## FILE: `sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_perf.h`
- **Purpose:** Declares counter schema and debug-only increment macros.
- **Important symbols/config:** `struct lp_counters`, `LP_COUNT`, `LP_COUNT_ADD`, `MESA_DEBUG && !THREAD_SANITIZER` gating.
- **Dependencies:** compiler/types support.
- **Integration role:** Compile-time instrumentation hook used across raster/setup paths.
- **Risks:** Macros compile to no-ops in non-debug, so tooling relying on counters must account for build type.
- **Study notes:** The struct fields define what the engine can measure without extra instrumentation.

## FILE: `sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_public.h`
- **Purpose:** Minimal public entrypoint declaration for llvmpipe screen creation.
- **Important symbols/config:** `llvmpipe_create_screen(struct sw_winsys*)`.
- **Dependencies:** forward-declared Gallium interfaces.
- **Integration role:** External API boundary from winsys to llvmpipe driver.
- **Risks:** None in this file.
- **Study notes:** Good top-level starting point for driver initialization flow.

## FILE: `sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_query.c`
- **Purpose:** Implements Gallium query lifecycle and result aggregation for llvmpipe.
- **Important symbols/config:** `llvmpipe_{create,destroy,begin,end}_query`, `get_query_result`, `get_query_result_resource`, render condition checks.
- **Dependencies:** fences/flush (`lp_fence`, `lp_flush`), setup hooks (`lp_setup_begin/end_query`), context pipeline stats.
- **Integration role:** Bridges per-thread raster counters/timestamps to API-visible query results and query-buffer writes.
- **Risks:** Assumes valid `offset/result_type/index` from caller; some paths rely on proper begin/end pairing for sane elapsed time math; fence state races are mitigated but subtle.
- **Study notes:** Follow fence handling first, then per-query-type switch logic (especially pipeline statistics and SO overflow predicates).

## FILE: `sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_query.h`
- **Purpose:** Defines internal query object storage and query API hooks.
- **Important symbols/config:** `struct llvmpipe_query` (per-thread `start/end`, fence, stats arrays), init/check declarations.
- **Dependencies:** thread limits (`LP_MAX_THREADS`), Gallium query/stat structs.
- **Integration role:** Shared object layout used by setup/raster/query modules.
- **Risks:** Fixed-size per-thread arrays require thread-count discipline.
- **Study notes:** Keep this struct in sync mentally with fields written in `lp_rast.c` query commands and read in `lp_query.c`.

## FILE: `sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_rast.c`
- **Purpose:** Core bin execution engine and raster thread scheduler for llvmpipe.
- **Important symbols/config:** tile begin/end, command dispatch tables (`dispatch_blit/tri/tri_debug`), `rasterize_bin/scene`, thread loop, `lp_rast_queue_scene`.
- **Dependencies:** scene queue, fences, shader variants/JIT function pointers, performance counters, linear rasterizer entry (`lp_linear_rasterize_bin`).
- **Integration role:** Consumes binned scene commands and chooses fast path (`blit`, `linear`, or general triangle) per bin characterization.
- **Risks:** Dispatch tables must stay aligned with `LP_RAST_OP_*`; multithread sequencing depends on barriers/semaphores; many fast-path assumptions around format/state.
- **Study notes:** Read in order: scene queueing -> per-bin path selection -> per-command shader execution.

## FILE: `sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_rast.h`
- **Purpose:** Public rasterization interfaces, command encoding types, and fixed-point/tile constants.
- **Important symbols/config:** `LP_RAST_OP` enum, `lp_rast_cmd_arg`, `lp_rast_state`, `lp_rast_shader_inputs`, `GET_A0/GET_DADX/GET_DADY`.
- **Dependencies:** JIT context/resource types, framebuffer utility types.
- **Integration role:** Common ABI between setup (producer of commands) and rasterizer (consumer).
- **Risks:** Bitfield widths and packed command semantics are tight; enum/table mismatches are high-impact.
- **Study notes:** Treat as protocol definition for scene bin commands.

## FILE: `sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_rast_debug.c`
- **Purpose:** Debug utilities to inspect bin contents, command sequencing, tile coverage/overdraw visualization.
- **Important symbols/config:** `lp_debug_bin`, `lp_debug_draw_bins_by_coverage`, `lp_debug_draw_bins_by_cmd_length`, command label/name maps.
- **Dependencies:** raster command/state structures, FS kind debug helper.
- **Integration role:** Offline diagnostics for binning quality and fast-path behavior.
- **Risks:** Heavy debug traversal cost; static accumulators for overall coverage are process-global.
- **Study notes:** Useful when validating binner correctness or unexpected overdraw.

## FILE: `sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_rast_linear.c`
- **Purpose:** Executes bins through scanline-style linear JIT shaders (rect/tile/blit-focused path).
- **Important symbols/config:** `lp_rast_linear_tile`, `lp_rast_linear_rect`, `dispatch_linear`, `lp_linear_rasterize_bin`.
- **Dependencies:** linear JIT hooks (`variant->jit_linear`, `jit_linear_blit`), fallback routine.
- **Integration role:** Specialized execution path selected by `lp_rast.c` when bin type/state allow linear rasterization.
- **Risks:** Strong assumptions (single BGRA cbuf, no depth, rect/tile/blit-only bins); otherwise falls back.
- **Study notes:** Compare fast success path vs `lp_rast_linear_rect_fallback` to understand bailout cost.

## FILE: `sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_rast_linear_fallback.c`
- **Purpose:** Fallback rectangle rasterization for linear path using 4x4 stamp masks.
- **Important symbols/config:** edge mask tables, `shade_quads`, `partial`, `lp_rast_linear_rect_fallback`.
- **Dependencies:** generic quad shader invocation (`variant->jit_function`), rectangle bounds.
- **Integration role:** Safety net when linear JIT helpers reject/cannot handle a rect.
- **Risks:** Duplicated masking logic with non-linear rect path can drift over time.
- **Study notes:** Good reference for rectangle stamp-mask decomposition without scene/bin complexity.

## FILE: `sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_rast_priv.h`
- **Purpose:** Internal rasterizer structures, helper inlines, and private function declarations.
- **Important symbols/config:** `lp_rasterizer_task`, `lp_rasterizer`, `BEGIN_JIT_CALL/END_JIT_CALL`, block pointer helpers.
- **Dependencies:** scene/state/texture internals, dummy tile storage, thread primitives.
- **Integration role:** Shared private backbone for raster source files.
- **Risks:** Debug globals (`jit_line/jit_state/jit_task`) are explicitly not thread-safe; pointer arithmetic helpers require strict alignment/format invariants.
- **Study notes:** Essential for understanding per-thread data flow and memory addressing in all raster ops.

## FILE: `sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_rast_rect.c`
- **Purpose:** General-path rectangle rasterization inside a tile with full/partial 4x4 stamp handling.
- **Important symbols/config:** mask tables, `full`, `partial`, `intersect_rect_and_tile`, `lp_rast_rectangle`.
- **Dependencies:** quad shading helpers from `lp_rast_priv.h`, perf counters.
- **Integration role:** Handles `LP_RAST_OP_RECTANGLE` in non-linear dispatch.
- **Risks:** Boundary math relies on inclusive box semantics and mask tables; off-by-one errors would be subtle.
- **Study notes:** Compare with linear fallback implementation; logic is similar but output path differs.

## FILE: `sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_rast_tri.c`
- **Purpose:** Triangle rasterization front-end plus SIMD-specialized paths and template instantiations for many plane/sample variants.
- **Important symbols/config:** SIMD mask builders (`build_masks_32`, `build_mask_linear_32`), specialized `lp_rast_triangle_32_*`, macro-generated includes from `lp_rast_tri_tmp.h`.
- **Dependencies:** SSE or POWER8 vector intrinsics, fixed-point macros, quad shading helpers.
- **Integration role:** Supplies most `LP_RAST_OP_TRIANGLE*` command handlers used by general raster dispatch.
- **Risks:** High complexity and architecture-conditional code paths increase maintenance/regression risk; fixed-point/sign-bit assumptions are performance-critical.
- **Study notes:** Read SIMD special cases first, then template-generated generic path for the core algorithm.

## FILE: `sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_rast_tri_tmp.h`
- **Purpose:** Template implementing hierarchical triangle coverage testing (16x16 -> 4x4) and shading.
- **Important symbols/config:** `TAG(do_block_4)`, `TAG(do_block_16)`, `TAG(lp_rast_triangle)`, `NR_PLANES`, `MULTISAMPLE`, `RASTER_64`.
- **Dependencies:** mask builders from including unit, fixed-point edge equations, perf counters.
- **Integration role:** Instantiated multiple times to generate plane-count and sample-mode-specific triangle functions.
- **Risks:** Macro-heavy generation obscures control flow; subtle correctness depends on sign conventions and bitmask composition.
- **Study notes:** Understand this file once; most triangle variants are parameterized wrappers around this core.

## FILE: `sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_scene.c`
- **Purpose:** Scene lifecycle, bin/data allocation, resource/shader reference tracking, and rasterization prep/cleanup.
- **Important symbols/config:** `lp_scene_create/destroy`, `lp_scene_begin/end_binning`, `lp_scene_begin/end_rasterization`, bin iterators, resource ref lists.
- **Dependencies:** framebuffer utilities, llvmpipe resource map/unmap APIs, setup context/slab allocator, fence refs.
- **Integration role:** Producer-side container for all per-frame bin commands and shared payload consumed by raster threads.
- **Risks:** Memory/map lifetime is intricate (multiple map refs, deferred unmap); scene/resource size heuristics can force flush behavior; mutex contention on bin iteration in multithread raster.
- **Study notes:** Follow allocation and teardown paths carefully; they define ownership and leak/sync boundaries across setup/raster.

## FILE: `sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_scene.h`
- **Purpose:** Scene/bin data structures and inline command/data allocation APIs.
- **Important symbols/config:** `cmd_block`, `cmd_bin`, `lp_scene`, `lp_scene_alloc(_aligned)`, `lp_scene_bin_command`, size limits (`LP_SCENE_MAX_SIZE`, `LP_SCENE_MAX_RESOURCE_SIZE`).
- **Dependencies:** raster command protocol (`lp_rast.h`), threading/debug headers.
- **Integration role:** Shared interface used by setup to build scenes and raster to consume them.
- **Risks:** Capacity constants (`CMD_BLOCK_MAX`, block sizes) and inline allocation assumptions are central; misuse can cause silent OOM fallback/disabled primitives.
- **Study notes:** This is the structural map for scene memory/layout; pair with `lp_scene.c` for behavior.

