# Research: sources/graphics/mesa/src/gallium/drivers/zink/zink_compiler.h

Source group: `group-021164-382896c55b5f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/gallium/drivers/zink/zink_compiler.c`

- **Purpose**
  - Central Zink shader compiler pipeline: transforms NIR/TGSI into Vulkan-ready SPIR-V, applies Vulkan/driver workarounds, assigns IO/linkage, builds descriptor metadata, and manages shader object/module creation + lifetime.
  - Handles both normal compile and special/generated shaders (quad-emulation GS, generated TCS).

- **Important symbols / configuration**
  - High-level entrypoints: `zink_shader_finalize`, `zink_shader_create`, `zink_shader_init`, `zink_shader_compile`, `zink_shader_compile_separate`, `zink_shader_spirv_compile`, `zink_compiler_assign_io`.
  - Compiler option setup: `zink_screen_init_compiler` fills `screen->nir_options` and `screen->ntv_info` from Vulkan feature bits and driver quirks.
  - Optimization driver: `optimize_nir()` orchestrates repeated NIR pass loops and late algebraic cleanup.
  - Major lowering families:
    - Geometry/line/point emulation: `lower_gl_point_gs`, `lower_line_stipple_*`, `lower_line_smooth_*`, `lower_pv_mode_gs`.
    - Robustness/fallbacks: `lower_txf_lod_robustness`, `bound_bo_access`, `rewrite_bo_access`, `remove_bo_access`, `lower_sparse`.
    - IO/linkage normalization: `add_derefs`, `zink_compiler_assign_io`, `fixup_io_locations`, `prune_io`.
    - Texture/image compatibility: `match_tex_dests`, `lower_zs_swizzle_tex`, `lower_1d_shadow`, `strip_tex_ms`, bindless lowering.
    - 64-bit rewrites for unsupported targets: `lower_64bit_vars`, `lower_64bit_pack`.
  - Push constant layout creation: `create_gfx_pushconst()` aligns with Zink internal push-constant loader offsets.

- **Dependencies**
  - Heavy on Mesa NIR infra (`nir_builder`, intrinsic/tex/alu passes, IO/lowering/vectorization).
  - Uses GLSL type introspection APIs for slot/component mapping and struct/array rewrites.
  - SPIR-V path via `nir_to_spirv` and optional debug validation back-translation (`spirv_to_nir` in debug).
  - Vulkan integration via shader module/object creation (`CreateShaderModule`, `CreateShadersEXT`), descriptor/push-constant layout assumptions tied to Zink descriptor system.

- **Integration role**
  - Sits between frontend shader ingestion (`tgsi_to_nir` / preexisting NIR) and runtime Vulkan pipeline/program creation.
  - Encodes cross-stage compatibility policy (varying remap, default-read behavior, clip/cull/point-size behavior, transform feedback packing).
  - Produces both executable shader objects and cached serialized NIR blobs used by program/shader cache lifecycle.

- **Risks / fragile areas**
  - Pass ordering sensitivity is high; many transformations assume prior scalarization/unlowering/deref conversion.
  - Multiple hardware/driver conditional paths can diverge behavior (`screen->info`, `driver_compiler_workarounds`, extension presence).
  - IO/XFB packing logic (`update_so_info`) contains strict invariants with `UNREACHABLE` on mismatch; regressions can hard-fail.
  - 64-bit rewrite paths and BO access rewriting rely on detailed bit-size/alignment assumptions; easy to regress with new NIR forms.
  - Shader/prune/free paths involve locks/fences and program cache mutation; concurrency bugs would be high-impact.

- **Study notes**
  - Read in this order: `zink_shader_finalize` -> `zink_shader_init` -> `zink_shader_compile` -> `compile_module` -> `zink_shader_spirv_compile`.
  - For linkage issues, focus on `zink_compiler_assign_io`, `add_derefs`, `find_var_io/find_var_deref`, and `fill_zero_reads`.
  - For sampling/render correctness, inspect `match_tex_dests`, `lower_zs_swizzle_tex`, `lower_fbfetch`, `lower_txf_lod_robustness`.
  - For descriptor/buffer bugs, track `unbreak_bos` + `rewrite/remove_bo_access` + bindless lowering path end-to-end.

---

### FILE: `sources/graphics/mesa/src/gallium/drivers/zink/zink_compiler.h`

- **Purpose**
  - Public interface for Zink compiler unit: exposes shader creation/init/finalize/compile APIs, SPIR-V compile helpers, IO assignment, serialization helpers, and generated-TCS utilities.

- **Important symbols / configuration**
  - Constants:
    - `ZINK_INLINE_VAL_FLAT_MASK`, `ZINK_INLINE_VAL_PV_LAST_VERT`: inline uniform slots used by lowering.
    - `ZINK_ALWAYS_INLINE_LIMIT`: threshold to stop costly inlining variants.
  - Inline helper:
    - `clamp_stage()` maps `MESA_SHADER_KERNEL` to `MESA_SHADER_COMPUTE` for Vulkan-facing stage handling.
  - API surface:
    - Compile path (`zink_shader_compile`, `zink_shader_compile_separate`, `zink_shader_spirv_compile`).
    - Lifecycle (`zink_shader_create/init/finalize/free`, `zink_gfx_shader_free`).
    - Special shaders (`zink_create_quads_emulation_gs`, `zink_shader_tcs_create/init/compile`).
    - Serialization/debug (`zink_shader_{de,}serialize`, `zink_print_shader`).

- **Dependencies**
  - Depends on `zink_types.h` for core types (`zink_screen`, `zink_shader`, descriptor enums, shader object structs).
  - References Mesa/NIR and Gallium types in signatures (`nir_shader`, `pipe_screen`, `tgsi_token`).

- **Integration role**
  - Defines the contract used by other Zink modules (program linkage, descriptor setup, cache/lifecycle code) to invoke compiler behavior implemented in `zink_compiler.c`.

- **Risks**
  - Interface is broad and tightly coupled to internal behavior; signature/semantic changes can ripple across program, descriptor, and cache subsystems.
  - Macro constants are ABI-like for internal lowering conventions; mismatches with implementation offsets would break generated code subtly.

- **Study notes**
  - Treat this header as the map of compile phases and ownership boundaries.
  - Cross-check each exported function in `zink_compiler.c` to understand when it is called in pipeline creation vs draw-time variant recompiles.

