# Research: sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_test_lookup_multiple.c

Source group: `group-021068-20f40f46af7c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_state_gs.c`
- **Purpose:** Wires Gallium geometry shader state lifecycle (`create/bind/delete`) into llvmpipe and draw module.
- **Important symbols/config:** `llvmpipe_create_gs_state`, `llvmpipe_bind_gs_state`, `llvmpipe_delete_gs_state`, `LP_NEW_GS`, `PIPE_SHADER_IR_TGSI/NIR`, `state->stream_output`, `state->no_tokens`.
- **Dependencies:** `draw_create/bind/delete_geometry_shader`, `llvmpipe_register_shader`, TGSI debug dump (`tgsi_dump`), llvmpipe context state.
- **Integration role:** Bridge between pipe shader API and draw’s GS object; marks dirty bit so downstream pipeline recomp/action occurs.
- **Risks/study notes:** Handles tokenless/NIR paths explicitly; failure path frees state correctly. Worth checking consistency with other stage state objects (VS/TCS/TES) for behavior parity.

## `sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_state_rasterizer.c`
- **Purpose:** Creates split rasterizer state for draw module vs llvmpipe setup, depending on features needing draw pipeline.
- **Important symbols/config:** `struct lp_rasterizer_state { lp_state, draw_state }`, `need_pipeline`, `clear_flags`, `LP_NEW_RASTERIZER`.
- **Dependencies:** `draw_set_rasterizer_state`, `lp_setup_bind_rasterizer`, `pipe_rasterizer_state`.
- **Integration role:** Central policy point deciding where raster features are executed (draw vs local setup/raster).
- **Risks/study notes:** `need_pipeline` heuristic is policy-critical; extending local raster support requires updating both `need_pipeline` and `clear_flags` safely.

## `sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_state_sampler.c`
- **Purpose:** Manages sampler states/views/images per shader stage, dirty tracking, and mapping texture/image memory into draw.
- **Important symbols/config:** `llvmpipe_bind_sampler_states`, `llvmpipe_set_sampler_views`, `prepare_shader_sampling`, `prepare_shader_images`, cleanup functions, perf flags (`PERF_NO_*`), dirty bits (`LP_NEW_*`, `LP_CSNEW_*`).
- **Dependencies:** draw module sampler/image setters, resource map/unmap helpers, `pipe_sampler_view_reference`, format utils, setup module fragment sampler views.
- **Integration role:** Synchronizes API sampler/view/image state with draw-time mapped memory and stage-specific recomp/sync paths.
- **Risks/study notes:** Many edge cases: foreign-context views tolerated with warning, display-target map/unmap lifecycle, array/cube layer offset math, buffer-view bounds asserts. Cleanup correctness is critical to avoid stale mappings.

## `sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_state_setup.c`
- **Purpose:** Builds and caches LLVM JIT “setup variants” that compute triangle interpolation coefficients (`a0/dadx/dady`) for fragment inputs.
- **Important symbols/config:** `lp_setup_variant_key`, `generate_setup_variant`, `emit_tri_coef`, `calc_coef4`, `apply_perspective_corr`, `lp_do_offset_tri`, variant LRU/culling (`LP_MAX_SETUP_VARIANTS`), dirty linkage via `llvmpipe_update_setup`.
- **Dependencies:** Gallivm/LLVM builder APIs, NIR input metadata, rasterizer state (flatshade/twoside/polygon offset), setup module binding.
- **Integration role:** Core shader-linkage stage between post-VS data and fragment interpolation/raster setup behavior.
- **Risks/study notes:** Known precision caveat documented (origin-based interpolation error for far/small tris). Variant key includes float fields, so cache matching depends on exact float bit patterns. Culling forces finish/flush due lifetime hazards.

## `sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_state_setup.h`
- **Purpose:** Declares setup-variant key, variant object, and JIT function ABI for setup coefficient generation.
- **Important symbols/config:** `struct lp_setup_variant_key`, `lp_jit_setup_triangle`, `struct lp_setup_variant`, `uses_constant_interp`, polygon offset fields.
- **Dependencies:** `lp_bld_interp.h`, LLVM/Gallivm types, llvmpipe context list management.
- **Integration role:** Shared contract between setup variant generator and setup/raster consumers.
- **Risks/study notes:** Comment notes technical debt: float values in key should move to JIT context; current design can inflate variant space.

## `sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_state_so.c`
- **Purpose:** Implements stream-output target creation/binding/destruction and offset reporting.
- **Important symbols/config:** `llvmpipe_create_so_target`, `llvmpipe_set_so_targets`, `llvmpipe_so_offset`, `draw_so_target::internal_offset`.
- **Dependencies:** draw context SO mapping (`draw_set_mapped_so_targets`), resource references, llvmpipe resource raw data pointer.
- **Integration role:** Connects Gallium transform feedback state to draw module writable mappings.
- **Risks/study notes:** Cross-context target usage only warns. Uses direct buffer data pointer for mapping; correctness relies on resource residency/flush discipline elsewhere.

## `sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_state_surface.c`
- **Purpose:** Handles framebuffer state changes and derives depth-format properties used by llvmpipe and draw.
- **Important symbols/config:** `llvmpipe_set_framebuffer_state`, `lp->floating_point_depth`, `lp->mrd`, `LP_NEW_FRAMEBUFFER`, `PERF_NO_DEPTH`.
- **Dependencies:** util framebuffer compare/copy, format description/depth helpers, draw zs format/viewmask, setup framebuffer bind.
- **Integration role:** Global render-target/depth context update point; feeds setup variant depth-bias logic via `floating_point_depth/mrd`.
- **Risks/study notes:** Depth-disabled perf mode mutates framebuffer zs state; callers relying on original fb zs attachment must use copied state carefully.

## `sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_state_tess.c`
- **Purpose:** Tessellation control/eval shader lifecycle and tess fixed-function state forwarding.
- **Important symbols/config:** `create/bind/delete_tcs_state`, `create/bind/delete_tes_state`, `set_tess_state`, `set_patch_vertices`, dirty bits `LP_NEW_TCS/LP_NEW_TES`.
- **Dependencies:** draw tess shader APIs, shader registration/debug TGSI dump.
- **Integration role:** Stage-state bridge enabling draw module tess pipeline from pipe API.
- **Risks/study notes:** TCS/TES creation treats token/NIR presence similarly; review no-token behavior compatibility with frontend expectations.

## `sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_state_vertex.c`
- **Purpose:** Vertex elements and vertex buffer state creation/binding/update.
- **Important symbols/config:** `lp_velems_state`, `llvmpipe_set_vertex_buffers`, `LP_NEW_VERTEX`.
- **Dependencies:** draw vertex element/buffer setters, `util_set_vertex_buffers_count`.
- **Integration role:** Feeds vertex fetch/layout state into draw module and marks llvmpipe dirty for state-dependent updates.
- **Risks/study notes:** Straightforward ownership/free model; ensure `count <= PIPE_MAX_ATTRIBS` invariants hold across callers.

## `sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_state_vs.c`
- **Purpose:** Vertex shader state lifecycle wrapper around draw VS objects.
- **Important symbols/config:** `llvmpipe_create_vs_state`, `llvmpipe_bind_vs_state`, `llvmpipe_delete_vs_state`, `LP_NEW_VS`, TGSI debug path.
- **Dependencies:** `draw_create/bind/delete_vertex_shader`, shader registration.
- **Integration role:** Primary entry for VS installation into draw pipeline.
- **Risks/study notes:** Bind skips redundant rebinding (`if llvmpipe->vs == vs`), reducing churn; verify side effects aren’t needed on rebind in edge cases.

## `sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_surface.c`
- **Purpose:** Surface/resource operations: copies, blits, clears (RT/DS/texture/buffer), sample positions, flush-resource hook.
- **Important symbols/config:** `lp_resource_copy[_ms]`, `lp_blit`, `llvmpipe_clear_render_target`, `llvmpipe_clear_depth_stencil`, `llvmpipe_clear_texture`, `llvmpipe_clear_buffer`.
- **Dependencies:** util blitter/copy/clear helpers, llvmpipe transfer map MSAA, render condition checks, setup framebuffer rebind workaround.
- **Integration role:** Core CPU-side image manipulation path and blitter fallback orchestration preserving/restoring full pipeline state.
- **Risks/study notes:** Complex blit state save/restore surface; comment indicates required framebuffer rebind workaround after blit writes. MSAA paths perform per-sample loops; correctness depends on sample-count assumptions and map/unmap success paths.

## `sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_surface.h`
- **Purpose:** Public declaration for llvmpipe surface-function initialization.
- **Important symbols/config:** `llvmpipe_init_surface_functions`.
- **Dependencies:** llvmpipe context forward declaration.
- **Integration role:** Header hook used during context init.
- **Risks/study notes:** Minimal API surface, low risk.

## `sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_test.h`
- **Purpose:** Shared test harness declarations for llvmpipe Gallivm unit tests.
- **Important symbols/config:** test entrypoints (`test_all/some/single`), vector read/write/compare helpers, `rdtsc` abstraction, `LP_TEST_NUM_SAMPLES`.
- **Dependencies:** lp_bld/lp_type types, pipe/util helpers, compiler/arch conditionals.
- **Integration role:** Common contract used by multiple standalone test binaries.
- **Risks/study notes:** `rdtsc` portability varies; non-x86 paths return `0`, affecting perf metrics relevance.

## `sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_test_arit.c`
- **Purpose:** Validates unary arithmetic LLVM builders against scalar reference math across curated edge values.
- **Important symbols/config:** `unary_test_t`, `unary_tests[]`, `build_unary_test_func`, `flush_denorm_to_zero`, precision-bit checks.
- **Dependencies:** Gallivm JIT, lp_build_* arithmetic builders, CPU feature detection.
- **Integration role:** Regression/perf sanity for generated arithmetic IR semantics.
- **Risks/study notes:** Contains architecture/runtime-specific expected-failure exceptions (SSE4.1 rounding, old MSVCRT expf behavior). Good map of known numerical compromises.

## `sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_test_blend.c`
- **Purpose:** Exhaustive/randomized tests for LLVM-generated blend code against software reference implementation.
- **Important symbols/config:** `compute_blend_ref[_term]`, `add_blend_test`, huge combinatorial loops over funcs/factors/types, cycle sampling with outlier rejection.
- **Dependencies:** `lp_build_blend_aos`, pipe blend enums, shared vector helpers.
- **Integration role:** Verifies blend codegen correctness and rough throughput.
- **Risks/study notes:** Massive test matrix can be slow; includes statistical filtering for `rdtsc` noise but still environment-sensitive.

## `sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_test_conv.c`
- **Purpose:** Tests vector type conversion codegen (`lp_build_conv`) across many lp_type combinations.
- **Important symbols/config:** `conv_types[]`, `add_conv_test`, skip logic for known failures/inapplicable shape combos, epsilon-based compare.
- **Dependencies:** Gallivm, conversion builder, shared vector helpers.
- **Integration role:** Guards conversion correctness for packed/unpacked SIMD paths used across raster/shader code.
- **Risks/study notes:** Duplicate “Known failures” filter appears twice (likely accidental duplication). Some problematic conversions intentionally skipped, so coverage is partial by design.

## `sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_test_format.c`
- **Purpose:** Tests format fetch codegen (`lp_build_fetch_rgba_aos`) for float and unorm8 decode paths against util format test vectors.
- **Important symbols/config:** `add_fetch_rgba_test`, `test_format_float`, `test_format_unorm8`, optional fetch cache pointer use.
- **Dependencies:** util format descriptions/tests/S3TC helpers, Gallivm format builders.
- **Integration role:** Validates texture format unpack behavior used by sampling/fetch paths.
- **Risks/study notes:** S3TC mismatches are explicitly ignored; only formats with precompiled fetch funcs are tested.

## `sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_test_lerp.c`
- **Purpose:** Edge-case tests for `lp_build_lerp` semantics across normalized/fixed/floating integer widths and rounding boundaries.
- **Important symbols/config:** `build_lerp_test_func`, `test_lerp`, macro-driven `test_lerp_type`, `LP_BLD_LERP_PRESCALED_WEIGHTS`.
- **Dependencies:** Gallivm JIT, lp_build arithmetic utilities, alignment allocators.
- **Integration role:** Newer targeted correctness tests for interpolation/lerp builder behavior.
- **Risks/study notes:** Comments and expected vectors focus on half-way rounding correctness. Type-name detection logic uses `if (...) if (...) else` pattern that is unusual; worth sanity-checking readability/intent.

## `sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_test_lookup_multiple.c`
- **Purpose:** Ensures multiple JIT function lookups/dispatches in one module work and printf/assert helpers link correctly.
- **Important symbols/config:** `NUM_FUNC=10`, `add_printf_test`, repeated `gallivm_jit_function` + invocation.
- **Dependencies:** Gallivm printf/assert builders.
- **Integration role:** Coverage for symbol lookup/multi-function JIT plumbing.
- **Risks/study notes:** Primarily smoke-test; no strong functional assertions beyond successful execution.

## `sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_test_main.c`
- **Purpose:** Shared utility implementations plus CLI test runner main for llvmpipe unit-test binaries.
- **Important symbols/config:** vector element read/write/random/compare/dump helpers, argument parsing (`-v`, `-s`, `-o`, `n`), denorm handling via `util_fpstate_set_denorms_to_zero`.
- **Dependencies:** lp constants (`lp_const_*`), Gallivm init/shutdown, util math/fpstate.
- **Integration role:** Provides reference conversion/comparison semantics and orchestrates selected test mode.
- **Risks/study notes:** Comparison uses tolerance scaling; may mask tiny regressions while reducing false positives. Runner behavior depends on translation unit-provided `test_*` functions.

## `sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_test_printf.c`
- **Purpose:** Simple JIT smoke test for `lp_build_printf` and `lp_build_assert`.
- **Important symbols/config:** `add_printf_test`, generated function `test_printf`, invocation in `test_all`.
- **Dependencies:** Gallivm printf/assert support.
- **Integration role:** Validates debug/diagnostic runtime hooks in generated LLVM code.
- **Risks/study notes:** No output verification; only checks that codegen/execution path doesn’t fail.

## `sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_tex_sample.c`
- **Purpose:** Thin glue to create LLVM sampler SOA object for llvmpipe and optionally provide texture-cache pointer callback.
- **Important symbols/config:** `lp_llvm_sampler_soa_create`, `LP_USE_TEXTURE_CACHE`, `lp_llvm_texture_cache_ptr`.
- **Dependencies:** `lp_bld_llvm_sampler_soa_create`, sampler dynamic state accessors, jit thread-data cache helper.
- **Integration role:** Connects generic Gallivm sampling codegen with llvmpipe runtime/JIT thread data.
- **Risks/study notes:** Current header sets `LP_USE_TEXTURE_CACHE 0`, so cache callback path is compiled out by default.

## `sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_tex_sample.h`
- **Purpose:** Declares llvmpipe sampler-creation entry and compile-time texture-cache toggle.
- **Important symbols/config:** `LP_USE_TEXTURE_CACHE 0`, `lp_llvm_sampler_soa_create(...)`.
- **Dependencies:** `gallivm/lp_bld.h`, sampler state forward declarations.
- **Integration role:** Public interface for texture sampling glue layer.
- **Risks/study notes:** Cache disabled at compile time here; behavior/perf experiments require changing this define and validating downstream expectations.

