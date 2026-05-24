# Research: sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_state_fs_linear_llvm.c

Source group: `group-021067-15eb88dee631`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [lp_state_fs.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_state_fs.c)
- **Purpose:** Main llvmpipe fragment pipeline/JIT orchestration; builds LLVM IR for interpolation, FS execution, alpha/depth/stencil tests, sample-mask handling, blending, and framebuffer writes.
- **Important symbols/config:** `generate_fs_loop`, `generate_fragment`, `generate_unswizzled_blend`, `make_variant_key`, `generate_variant`, `llvmpipe_update_fs`; depth mode flags (`EARLY_DEPTH_TEST`, `LATE_DEPTH_TEST`, etc.); format conversion helpers (`lp_mem_type_from_format_desc`, `lp_blend_type_from_format_desc`, `convert_to_blend_type`).
- **Dependencies:** Heavy on `gallivm/lp_bld_*`, NIR (`lp_build_nir_soa`, `nir_*` info/scanning), Gallium format/blend/stencil utilities, draw module, disk cache + BLAKE3 (`nir_serialize`, `_mesa_blake3_*`), llvmpipe state (`lp_context`, `lp_setup`, `lp_jit`).
- **Integration role:** Core FS state machine for the driver: creates/binds/deletes FS state, computes variant keys from current pipeline state, caches/evicts variants, compiles JIT entry points, and wires per-draw resources/strides/masks into runtime ABI.
- **Risks:** Very high control-flow complexity around multisample + early/late depth paths; several inline comments flag fragile behavior/hacks (format conversion edge cases, sample-mask interactions); correctness sensitive to variant-key completeness and NIR/TGSI metadata assumptions.
- **Study notes:** Trace path `llvmpipe_update_fs -> make_variant_key -> generate_variant -> generate_fragment -> generate_fs_loop`; keep a separate map of “mask lifetime” and “depth mode transitions” when auditing bugs.

### [lp_state_fs.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_state_fs.h)
- **Purpose:** Public/internal interface for llvmpipe FS state objects, variant keys, and lifecycle helpers.
- **Important symbols/config:** `lp_fragment_shader_variant_key` (depth/stencil/blend/alpha/MSAA/sampler/image/static state), `lp_fragment_shader_variant`, `lp_fragment_shader`, `RAST_WHOLE`/`RAST_EDGE_TEST`, `LP_FS_KIND_*`.
- **Dependencies:** Gallium pipe state/types, list utilities, JIT ABI (`lp_jit.h`), sampler/image static state structs.
- **Integration role:** Contract shared by FS codegen, analysis, fastpath, and linear-path modules; encodes what state dimensions produce distinct JIT variants.
- **Risks:** Key is variable-sized and manually packed (`samplers` then `images`); any mismatch in key-size math or memcpy scope can cause cache-key/variant aliasing bugs.
- **Study notes:** Treat this header as the canonical schema for variant identity and function-pointer wiring.

### [lp_state_fs_analysis.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_state_fs_analysis.c)
- **Purpose:** NIR pattern analysis to classify FS as linear-compatible (`LP_FS_KIND_LLVM_LINEAR`) vs general path.
- **Important symbols/config:** `is_fs_input`, `get_nir_input_info`, `get_texcoord_provenance`, `check_load_const_in_zero_one`, `llvmpipe_nir_fn_is_linear_compat`, `llvmpipe_fs_analyse_nir`.
- **Dependencies:** NIR IR walking and opcode metadata, `lp_tgsi_info` texture info population.
- **Integration role:** Gatekeeper for enabling linear pipeline optimizations; feeds texture-coordinate provenance and texture op restrictions used by linear executors.
- **Risks:** Pattern matching is intentionally strict and brittle (false negatives likely); rejects many legal shaders by design; assumes specific instruction shapes (`vec2`, `load_deref`, limited ALU ops).
- **Study notes:** Good file to inspect when a shader unexpectedly misses linear fastpath; verify provenance checks first.

### [lp_state_fs_fastpath.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_state_fs_fastpath.c)
- **Purpose:** SSE debug/diagnostic fastpath hooks for fragment variants (red/green/no-op outputs).
- **Important symbols/config:** `llvmpipe_fs_variant_fastpath`, mask helpers (`expand_mask`, `mm_store_mask_si128`), debug shaders `red`, `green`, `no_op`.
- **Dependencies:** SSE2 intrinsics, CPU detect/debug flags (`DEBUG_LINEAR`, `PERF_NO_SHADE`, `DEBUG_NO_FASTPATH`).
- **Integration role:** Optional override of `variant->jit_function[]` before LLVM path, mostly for debugging visibility/perf experiments.
- **Risks:** Narrow format support (`B8G8R8A8/X8`), SSE-only build path, mostly dormant code (`if (0)` blocks) which can rot.
- **Study notes:** Useful for sanity-testing raster coverage/mask plumbing independent of full FS codegen.

### [lp_state_fs_linear.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_state_fs_linear.c)
- **Purpose:** Handwritten C/SSE linear-path implementations for specific blit-like shaders and blend modes.
- **Important symbols/config:** `nearest_sampler` + `fetch_row*`, blend kernels (`blend_noop`, `blend_premul`), shader kernels (`blit_rgba`, `blit_rgb1`, `blit_rgba_blend_premul`), selector `llvmpipe_fs_variant_linear_fastpath`.
- **Dependencies:** SSE2 utils, texture/resource layout in `lp_jit_resources`, sampler static-state checks (`is_nearest_clamp_sampler`).
- **Integration role:** Non-LLVM fastpath for common window-aligned textured quad cases; can bypass heavier general JIT fragment pipeline.
- **Risks:** Strong geometric/state assumptions (w=1, nearest+clamp, limited formats); subtle edge handling in clamped fetch variants; fallback correctness depends on selector rigor.
- **Study notes:** Compare with `lp_state_fs_analysis.c` conditions to understand when this path is reachable vs skipped.

### [lp_state_fs_linear_llvm.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_state_fs_linear_llvm.c)
- **Purpose:** Generates LLVM JIT function for linear FS execution over 4-pixel chunks (`unorm8[16]` vectors), using precomputed interpolator/sampler rows.
- **Important symbols/config:** `linear_sampler`, `emit_fetch_texel_linear`, `llvm_fragment_body`, `llvmpipe_fs_variant_linear_llvm`; function ABI uses `jit_linear_context` and returns advanced color pointer.
- **Dependencies:** Gallivm builders, NIR clone + `lp_build_nir_aos`, blend/alpha builders, linear JIT context accessors.
- **Integration role:** Fallback/extension linear path when C fastpath does not cover a linear-compatible shader; still optimized compared with full tiled FS pipeline.
- **Risks:** Implementation is tightly scoped to linear constraints (single color-target oriented behavior, strict input/output assumptions); per-call NIR clone/build path complexity may be maintenance-sensitive.
- **Study notes:** Follow dataflow: context accessors -> input/sampler callback calls -> `llvm_fragment_body` -> block loop + tail handling; this is the key to debug linear LLVM miscompiles.

