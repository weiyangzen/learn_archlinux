# Research: sources/graphics/mesa/src/freedreno/ir3/ir3_compiler_nir.c

Source group: `group-020930-867e7113d612`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/freedreno/ir3/ir3_compiler_nir.c`

- **Purpose**: Main NIR-to-IR3 lowering/selection pipeline for Freedreno. It translates NIR ALU/intrinsics/tex/CF into IR3 ops, builds CFG/phis, applies stage-specific ABI rules, runs mid-end/backend passes, and finalizes shader variant metadata (inputs/outputs/constlen/quirks).
- **Important symbols/configuration**:
  - `emit_alu()`, `emit_intrinsic()`, `emit_tex()`/`emit_tex_txs()`/`emit_tex_info()`: core instruction selection.
  - Memory/IO lowering helpers: `emit_intrinsic_load_ubo*`, `emit_intrinsic_load/store_ssbo`, shared/scratch/image/global atomics, barriers.
  - Control-flow lowering: `emit_if()`, `emit_loop()`, `emit_phi()` + `resolve_phis()`, predication helpers (`emit_predicated_branch`, `fold_conditional_branch`).
  - Stage I/O shaping: `setup_input()`, `setup_output()`, `pack_inlocs()`, stream-out path (`emit_stream_out()`).
  - Final orchestration: `ir3_compile_shader_nir()`, including pass sequence (`ir3_cf/cp/cse/dce/...`, scheduling, RA, legalization).
  - Heavy use of `compiler->info->props` and gen/quirk flags (scalar ALU, bindless modes, dp4acc, tess/shared behavior, cache/barrier quirks, etc.).
- **Dependencies**:
  - IR3 builders/IR core (`ir3.h`, `ir3_ra.h`, sched/legalize passes).
  - Context/helper layer (`ir3_context.*`), image/bindless mapping (`ir3_image.h`), NIR metadata/intrinsics.
  - Generation-specific intrinsic callbacks through `ctx->funcs` (`ir3_a4xx_funcs`, `ir3_a6xx_funcs`).
- **Integration role**: This is the compiler front+middle orchestration point connecting NIR lowering decisions to hardware-constrained IR3 emission and final machine-ready variant metadata.
- **Risks**:
  - Many gen-specific branches and quirks can silently regress older/newer GPUs.
  - Barrier/scope semantics are subtle (`FENCE/BAR/CCINV`, shared/buffer/image classes); mistakes risk data hazards/deadlocks.
  - Bool/bit-size and half/shared interactions are fragile (explicit workarounds present).
  - Predication/branch folding and phi resolution rely on strict CFG/layout assumptions.
- **Study notes**:
  - Best reading path: `ir3_compile_shader_nir()` -> `emit_instructions()` -> `emit_function()` -> `emit_instr()` family.
  - Then trace post-emit pass pipeline to understand where correctness vs optimization responsibilities split.
  - Pay attention to where metadata fields on `so` are set; backend and driver ABI depend on them.

---

## FILE: `sources/graphics/mesa/src/freedreno/ir3/ir3_context.c`

- **Purpose**: Initializes per-compile context, runs late NIR normalization/lowering strategy, and provides shared helpers for SSA mapping, shared/non-shared value adaptation, predicate/address materialization, array load/store synthesis, and error reporting.
- **Important symbols/configuration**:
  - `ir3_context_init()`: clones NIR, runs lowering/optimization loop, divergence analysis, prefetch heuristics, selects gen function table (`ir3_a4xx_funcs`/`ir3_a6xx_funcs`), initializes mapping/hash tables.
  - SSA plumbing: `ir3_get_def()`, `ir3_get_src_shared()`, `ir3_put_def()`.
  - Address/predicate caches: `ir3_get_addr0()`, `ir3_get_predicate()`.
  - Array emulation helpers: `ir3_declare_array()`, `ir3_create_array_load/store()`.
  - Immediate-offset lowering: `ir3_lower_imm_offset()`.
- **Dependencies**:
  - NIR pass APIs and Freedreno-specific NIR passes (`ir3_nir_lower_variant`, branch/triop opts, tex prefetch lowering).
  - IR3 builder helpers and register/type utilities.
- **Integration role**: Shared service layer used by `ir3_compiler_nir.c` during emission; it enforces consistent source typing/sharedness/addressing conventions and centralizes compile-time NIR prep.
- **Risks**:
  - NIR pass ordering is intentional; reordering can undo lowers or hurt codegen quality.
  - Predicate/address caching correctness depends on builder cursor/block-local behavior.
  - Shared-reg conversion (`get_shared`) can introduce extra moves; wrong placement can violate dominance/order.
- **Study notes**:
  - Focus first on `ir3_context_init()` pass ordering comments; they explain why some transforms are “late”.
  - Then read `ir3_get_src_shared()` + `get_shared()` and `ir3_get_predicate()`; many emission paths rely on these invariants.

---

## FILE: `sources/graphics/mesa/src/freedreno/ir3/ir3_context.h`

- **Purpose**: Declares the per-shader compile context, stage/gen function-dispatch interface, and core helper APIs/macros used throughout NIR->IR3 lowering.
- **Important symbols/configuration**:
  - `struct ir3_context`: compile state (current block/builder, SSA maps, IO tables, sysval handles, caches, quirks, limits, error state).
  - `struct ir3_context_funcs`: gen-specific intrinsic lowering callbacks.
  - Core APIs: `ir3_context_init/free`, `ir3_context_set_block`, SSA/source helpers, address/predicate helpers, array helpers.
  - Utility contracts: `ir3_bitsize()`, `utype_*()`, `compile_assert`.
- **Dependencies**:
  - IR3 core/compiler headers and NIR-facing helpers.
- **Integration role**: Contract boundary between generic lowering logic and generation-specific emit backends; also central type/signature agreement across files.
- **Risks**:
  - Context fields are heavily stateful and cross-coupled; misuse can break dominance, typing, or ABI metadata.
  - Inline helpers (`ir3_bitsize`) affect bool representation globally; mistakes cascade.
- **Study notes**:
  - Keep this header open while reading `ir3_compiler_nir.c`; most nonlocal state mutations are through this struct.

---

## FILE: `sources/graphics/mesa/src/freedreno/ir3/ir3_cp.c`

- **Purpose**: Copy-propagation and move-folding pass for IR3, including immediate/constant folding, flag combination, limited source swapping for cat3 ops, and texture S2EN simplification.
- **Important symbols/configuration**:
  - Entry: `ir3_cp(ir, so, lower_imm_to_const)`.
  - Core logic: `instr_cp()` + `reg_cp()`.
  - Move eligibility/flag algebra: `is_eligible_mov()`, `combine_flags()`.
  - Immediate lowering: `lower_immed()` integrates with shader const state (`ir3_const_add_imm/find_imm`).
  - Cat3 special handling: `try_swap_cat3_two_srcs()` for MAD/SAD constraints.
  - Cleanup optimization: folds S2EN tex sampling into immediate-encoded samplers when legal.
- **Dependencies**:
  - IR3 register/instruction validation helpers (`ir3_valid_flags`, `ir3_valid_immediate`, etc.).
  - Const-state allocator in shader variant.
- **Integration role**: Early/mid optimization pass repeatedly used in the compile loop; reduces instruction count/register pressure and unlocks later DCE/CSE/scheduling opportunities.
- **Risks**:
  - Flag propagation mistakes (`abs/neg/bnot/shared/half`) can change semantics.
  - Immediate-to-const lowering can fail due to const space limits; behavior depends on pass mode.
  - Source swapping in cat3 must preserve operand semantics and hardware constraints.
- **Study notes**:
  - Trace one path: MOV chain -> `reg_cp()` -> `combine_flags()` -> validator checks -> unuse/use_count updates.
  - Understand `lower_imm_to_const` mode differences, since compile pipeline invokes CP in both permissive and restricted modes.

