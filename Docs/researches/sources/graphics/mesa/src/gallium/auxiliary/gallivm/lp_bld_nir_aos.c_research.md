# Research: sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_nir_aos.c

Source group: `group-020980-8e6b6dc3ba8d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_misc.h`
- **Purpose**
  - Declares Gallivm/LLVM JIT utility APIs and caching metadata used by Gallium LLVM code generation.
- **Important symbols/config**
  - `struct lp_cached_code`: serialized JIT object bytes (`data`, `data_size`), `dont_cache` escape hatch, and `jit_obj_cache` handle.
  - Target/JIT lifecycle APIs: `gallivm_create_target_library_info`, `lp_set_target_options`, `lp_bld_init_native_targets`, `lp_build_create_jit_compiler_for_module`, memory manager getters/frees.
  - LLVM IR helpers: `lp_get_called_value`, `lp_is_function`, stack alignment override.
  - C++-only CPU feature helpers: `lp_build_fill_mattrs`, `lp_build_dump_mattrs`.
- **Dependencies**
  - LLVM C API (`ExecutionEngine`, `Target`) and LLVM config headers.
  - Uses opaque `lp_generated_code` defined elsewhere.
- **Integration role**
  - Central “plumbing” header between Gallium shader builders and LLVM MCJIT setup/caching.
- **Risks**
  - Comment documents known shader-function-pointer relink issue; `dont_cache` is a workaround that can reduce cache effectiveness.
  - API surface crosses C/C++ with conditional declarations; mismatch risk if included inconsistently.
- **Study notes**
  - Follow implementations of `lp_build_create_jit_compiler_for_module` and `lp_free_objcache` to understand cache ownership and lifetime guarantees.

---

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_nir.c`
- **Purpose**
  - Runs a NIR optimization/lowering pipeline tailored for Gallivm before LLVM emission.
- **Important symbols/config**
  - `lp_build_opt_nir(struct nir_shader *nir)` is the sole entrypoint.
  - Early lowering: `nir_lower_tex` (tg4 offsets, txp, implicit LOD handling), `nir_lower_frexp`, `nir_lower_flrp`, `nir_lower_fp16_casts`, `nir_lower_alu`.
  - Stage-specific behavior:
    - Task shader: `nir_lower_task_shader`.
    - Fragment shader: terminate→demote lowering + return/dead-CF cleanup.
  - Iterative loops:
    - Main loop: constant folding, algebraic, pack lowering, tex lowering, subgroup lowering.
    - Late loop: `nir_opt_algebraic_late` with copy-prop/DCE/CSE cleanup.
  - Subgroup lowering uses `lp_native_vector_width / 32`.
- **Dependencies**
  - NIR pass framework/macros (`NIR_PASS`), Mesa shader stage enums, Gallivm vector-width global.
- **Integration role**
  - Normalizes shader IR into forms expected by downstream SoA/AoS translators and LLVM codegen paths.
- **Risks**
  - Behavior is pass-order sensitive; reordering can change legality/perf.
  - Subgroup lowering parameters are fixed here and may underfit unusual targets.
- **Study notes**
  - Compare with driver-specific NIR pipelines to identify duplicated or conflicting pass responsibilities.

---

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_nir.h`
- **Purpose**
  - Public interface for NIR→LLVM builders (SoA and AoS) plus shared helper contracts.
- **Important symbols/config**
  - Build entrypoints: `lp_build_nir_soa`, `lp_build_nir_soa_func`, `lp_build_nir_aos`.
  - Pre-optimization hooks: `lp_build_nir_soa_prepasses`, `lp_build_opt_nir`.
  - `LP_RESV_FUNC_ARGS` = 2 (exec mask + context reserved call args).
  - `struct lp_build_fn` wraps function LLVM type/value.
  - Atomic/image helpers: `lp_translate_atomic_op`, `lp_img_op_from_intrinsic`, packed image op helper.
  - Compute-call ABI enum: `lp_nir_call_context_args` indices and `lp_build_cs_func_call_context`.
  - Inline helper: `lp_nir_array_build_gather_values` builds LLVM array via insert-value loop.
- **Dependencies**
  - LLVM Core C API, NIR types/instructions, Gallivm type system (`lp_bld_type.h`), Mesa stage enums.
- **Integration role**
  - Shared contract layer consumed by multiple Gallivm translation units.
- **Risks**
  - ABI-like enum ordering (`lp_nir_call_context_args`) must stay synchronized with any call-site unpacking code.
- **Study notes**
  - Trace all users of `LP_RESV_FUNC_ARGS` and call-context enum to confirm stable calling convention.

---

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_nir_aos.c`
- **Purpose**
  - Implements NIR→LLVM lowering for an AoS (“linear” 8-bit lane-packed) execution path.
- **Important symbols/config**
  - Core state: `struct lp_build_nir_aos_context` (float/int build contexts, SSA table, reg hash table, swizzle maps, IO/const/sampler bindings).
  - Translation flow in `lp_build_nir_aos`:
    - Runs NIR structural passes (LCSSA, from-SSA, lower locals/vecs, dead cleanup).
    - Declares outputs/regs, indexes SSA defs, walks CFG and emits LLVM.
  - Instruction handlers:
    - ALU: currently minimal (`nir_op_fmul`, `nir_op_mov`, plus `vec2/vec4` packing paths).
    - Intrinsics: load/store reg, IO deref load/store, UBO load, output store.
    - Texture: builds `lp_sampler_params`, supports src parsing and key generation.
  - AoS channel logic:
    - Explicit swizzle remapping (`swizzle_aos`, `swizzle_writemask`) for packed RGBA lane layout.
  - Constant handling:
    - `emit_load_const` assumes normalized float constants and converts to u8 packed vectors.
- **Dependencies**
  - Broad Gallivm helpers (`lp_bld_*`), NIR IR APIs/passes, Mesa hash table utilities, LLVM builder APIs.
- **Integration role**
  - Specialized backend path for shaders compatible with linear/AoS representation; plugs into Gallivm shader compilation.
- **Risks**
  - Multiple hard assertions indicate limited feature coverage:
    - Control flow beyond basic blocks (`if/loop`) aborts.
    - Many unsupported intrinsic/op paths assert.
    - UBO offset path asserts constant offset.
    - Texture emission currently hardcodes `TGSI_TEXTURE_2D` fetch mode.
  - Silent semantic risk if upstream NIR preconditions drift (e.g., value ranges for u8 conversion).
- **Study notes**
  - High-value follow-up: inventory which shader patterns reach this path and confirm prepasses guarantee the asserted constraints.

