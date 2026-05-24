# Research: sources/graphics/mesa/src/amd/compiler/tests/test_optimizer_postRA.cpp

Source group: `group-020728-ac1370d9d3fd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/amd/compiler/tests/test_optimizer.cpp`
- **Purpose:** Large regression suite for ACO optimizer peepholes/canonicalization across many GPU generations (`GFX8`–`GFX12`), especially instruction combining and modifier propagation.
- **Important symbols/configuration:** `BEGIN_TEST(...)`, `setup_cs(...)`, `finish_opt_test()`, helper builders (`fneg`, `fabs`, `fadd`, `fmul`, `fma`, `f2f16/f2f32`, `u2u16`), explicit FP mode toggles (`program->blocks[0].fp_mode.*`, `program->next_fp_mode.*`), block construction via `create_and_insert_block()`.
- **Dependencies:** `helpers.h` test DSL, ACO IR builder (`bld`), opcode enums (`aco_opcode::*`), operand/definition flags (`precise`, `NaNPreserve`, `SzPreserve`, DPP controls, opsel bits).
- **Integration role:** Guards optimizer behavior for neg/abs folding, output modifiers, clamp/min-max-to-med3 transforms, add/shift combines, denorm propagation, DPP propagation, mixed-precision `mad_mix` rewrites, packed ops (`vop3p`, `pk_fma`), fp64 modifier/omod/clamp lowering, and GFX12 scalar-trans forms.
- **Risks:** Extremely broad matrix is brittle; small backend legality changes (FP mode, denorm handling, DPP/opsel constraints, exact opcode availability per GFX) can invalidate many expectations. String-pattern golden checks (`//!`, `~gfx`) can drift from real semantic intent.
- **Study notes:** Read by test cluster name (`optimize.*` / `optimizer.*`), then by architecture guards (`~gfx...`). Many cases intentionally build “before” IR idioms and assert canonical “after” forms.

## `sources/graphics/mesa/src/amd/compiler/tests/test_optimizer_postRA.cpp`
- **Purpose:** Post-register-allocation optimizer regressions, mainly branch-condition folding and DPP combine legality after physical register assignment.
- **Important symbols/configuration:** Fixed physregs (`PhysReg`, `setFixed`), `finish_optimizer_postRA_test()`, explicit control-flow builders (`emit_divergent_if_else`), VCC/EXEC/SCC mutation scenarios.
- **Dependencies:** `helpers.h`, ACO post-RA pass behavior, branch pseudos (`p_cbranch_*`), scalar compares/logic (`s_cmp*`, `s_and_b64`), DPP forms.
- **Integration role:** Ensures post-RA transforms only trigger when liveness/overwrites are safe (VCC/EXEC/SCC not clobbered), and validates DPP combines across blocks/CF boundaries.
- **Risks:** Highly sensitive to register assignment and CFG details; minor RA or scheduler changes can alter overwrite timing and break assumptions.
- **Study notes:** The key pattern is “optimize when flag producer is directly reusable; block optimization when overwritten (fully or partially).”

## `sources/graphics/mesa/src/amd/compiler/tests/test_reduce_assign.cpp`
- **Purpose:** Targeted regression for `setup_reduce_temp` around divergent control flow, phi placement, and linear VGPR lifetime.
- **Important symbols/configuration:** `p_start_linear_vgpr`, `p_reduce`, `p_phi`, expected `p_end_linear_vgpr` after merge.
- **Dependencies:** `helpers.h`, reduce-temp setup and RA validator behavior.
- **Integration role:** Protects correctness when a linear VGPR must stay live across divergent if/else and phi copy region.
- **Risks:** File includes explicit TODO noting validator weakness; this indicates known fragility in verification coverage.
- **Study notes:** Minimal but high-value edge case; good starting point for debugging linear VGPR lifetime bugs around merges.

## `sources/graphics/mesa/src/amd/compiler/tests/test_regalloc.cpp`
- **Purpose:** Comprehensive RA stress suite: subdword allocation, precoloring, parallelcopy resolution, linear VGPR packing/compaction, vector-aligned operands, call ABI clobber handling, tied-def instructions, and special GFX11/GFX12 cases.
- **Important symbols/configuration:** `finish_ra_test(ra_test_policy{...})`, `use_compact_relocate`, `program->dev.{vgpr_limit,sgpr_limit}`, `p_start/end_linear_vgpr`, helper `create_call(...)` with ABI blocks and preserved VGPR ranges.
- **Dependencies:** `helpers.h`, RA pipeline internals, pseudo ops (`p_split_vector`, `p_create_vector`, `p_parallelcopy`, `p_call`, phis), hardware-specific ops (`image_bvh8_intersect_ray`, atomics).
- **Integration role:** Regression safety net for move insertion correctness, liveness/kill handling, operand/def interference, aligned vector operand rewrites, and call clobber recovery.
- **Risks:** Very stateful tests with fixed regs and artificial pressure; changes in allocation heuristics can cause broad expected-output churn even when semantics remain correct.
- **Study notes:** Group tests by theme (`precolor.*`, `linear_vgpr.*`, `call.*`, `tied_defs.*`, `vector_aligned.*`) to understand RA subsystems incrementally.

## `sources/graphics/mesa/src/amd/compiler/tests/test_scheduler.cpp`
- **Purpose:** Scheduler tests for VOPD dual-issue packing on GFX11/GFX12, including commutation, mov-to-add canonicalization, WAR hazards, same-VGPR constraints, and dot/fma constant forms.
- **Important symbols/configuration:** `finish_schedule_vopd_test()`, dual-op expectations (`v_dual_* :: v_dual_*`), explicit register placement (`reg_v0..reg_v3`, `reg_s0`), per-arch expected divergences.
- **Dependencies:** `helpers.h`, VOPD scheduler legality model (OPX/OPY constraints), opcode-specific commutativity and operand-slot constraints.
- **Integration role:** Prevents invalid dual-pair formation and verifies profitable rewrites that enable pairing without violating hazard or encoding rules.
- **Risks:** Architecture-specific behavior differs significantly (notably GFX11 vs GFX12), so backend tuning can legitimately shift pairability and require careful expectation updates.
- **Study notes:** Focus on why pairing is rejected in each negative case: non-commutative op, modifier presence, SGPR operand position, same-VGPR restrictions, or WAR conflicts.

