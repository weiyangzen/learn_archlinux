# Research: sources/graphics/mesa/src/intel/compiler/elk/elk_test_vec4_dead_code_eliminate.cpp

Source group: `group-021502-801d8181bb9b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/intel/compiler/elk/elk_test_simd_selection.cpp`
- **Purpose:** Unit tests for compute-shader SIMD compile/selection policy (`SIMD8/16/32`) and spill/required-width/debug-flag behavior.
- **Important symbols/config:** `SIMDSelectionTest`, `SIMDSelectionCS`, `elk_simd_selection_state`, `elk_simd_should_compile`, `elk_simd_mark_compiled`, `elk_simd_select`, `elk_simd_select_for_workgroup_size`, `DEBUG_DO32`, `required_width`, `prog_data->local_size[]`, `devinfo->max_cs_workgroup_threads`.
- **Dependencies:** GoogleTest, `elk_private.h`, Intel debug/device info structs, ralloc allocator.
- **Integration role:** Regression guard for SIMD decision logic used by compute compilation flow; validates both fixed and variable workgroup paths.
- **Risks:** Heavy reliance on encoded assumptions (e.g., default SIMD16 preference, spill fallback to narrower width); tests may need updates if selection heuristics intentionally change.
- **Study notes:** Good entry point for understanding policy precedence: required width > feasibility > spill sensitivity > debug override (`DO32` only when non-spilling candidate exists).

## `sources/graphics/mesa/src/intel/compiler/elk/elk_test_vec4_cmod_propagation.cpp`
- **Purpose:** Validates vec4 conditional-modifier propagation optimization (`opt_cmod_propagation`) across many instruction patterns.
- **Important symbols/config:** Custom `cmod_propagation_vec4_visitor`, helper `cmod_propagation()`, checks around `ELK_OPCODE_CMP/ADD/MOV/AND/SEL/MAD`, writemask/swizzle matching, predicate/flag hazards, `devinfo->ver` specific cases (notably gfx5 vs gfx7 SEL behavior).
- **Dependencies:** GoogleTest, vec4 IR (`elk_vec4.h`, `elk_vec4_builder.h`), CFG (`elk_cfg.h`), NIR shader stub creation.
- **Integration role:** Locks correctness of flag-producing instruction folding/removal that can shrink instruction count and reduce flag traffic.
- **Risks:** Edge-case sensitivity around flag semantics and pre-gen6 SEL lowering; small backend semantic changes can break many expectations.
- **Study notes:** Tests map almost 1:1 to logic branches in `elk_vec4_cmod_propagation.cpp`; use them as behavioral spec for safe/unsafe propagation.

## `sources/graphics/mesa/src/intel/compiler/elk/elk_test_vec4_copy_propagation.cpp`
- **Purpose:** Verifies vec4 copy-propagation swizzle composition and invalidation when source channels are overwritten.
- **Important symbols/config:** `copy_propagation_vec4_visitor`, `opt_copy_propagation()`, tests `test_swizzle_swizzle` and `test_swizzle_writemask`.
- **Dependencies:** GoogleTest, vec4 IR core.
- **Integration role:** Guards correctness of register-value forwarding in optimizer pipeline.
- **Risks:** Subtle swizzle/writemask bugs can silently miscompile vector-channel mapping.
- **Study notes:** Minimal but high-signal tests; they focus on channel provenance rather than broad instruction coverage.

## `sources/graphics/mesa/src/intel/compiler/elk/elk_test_vec4_dead_code_eliminate.cpp`
- **Purpose:** Regression test for DCE preserving writes needed for both data flow and flag/predicate use.
- **Important symbols/config:** `dead_code_eliminate_vec4_visitor`, `dead_code_eliminate()`, scenario with `CMP -> MOV.x -> predicated SEL`, final scratch write to keep liveness.
- **Dependencies:** GoogleTest, vec4 IR.
- **Integration role:** Protects against over-aggressive writemask trimming that would break predicate-flag semantics.
- **Risks:** DCE interacts with flag liveness; incorrect live analysis assumptions can remove needed channels.
- **Study notes:** Single test but targets a historically fragile pattern: “some channels dead, flags still live”.

## `sources/graphics/mesa/src/intel/compiler/elk/elk_test_vec4_register_coalesce.cpp`
- **Purpose:** Tests register coalescing pass (`opt_register_coalesce`) for compute-to-MRF/GRF rewrite safety.
- **Important symbols/config:** `_register_coalesce`, tests for single-use coalesce, multi-use prevention, DP4/MUL channel-specific rewrites.
- **Dependencies:** GoogleTest, vec4 IR.
- **Integration role:** Validates removal of temporary MOV chains while preserving regioning/writemask correctness.
- **Risks:** Coalescing can break with hidden interference, partial writes, or multi-use temps; tests cover representative hazards but not exhaustive.
- **Study notes:** Useful to understand required preconditions: one-use temp, no interference, compatible writemasks/regions.

## `sources/graphics/mesa/src/intel/compiler/elk/elk_test_vf_float_conversions.cpp`
- **Purpose:** Tests conversion between VF packed immediate format and IEEE float (`elk_vf_to_float`, `elk_float_to_vf`).
- **Important symbols/config:** Lookup table generation in `SetUp`, bitwise float compare via `f2u`, coverage of sign bit, round-trip, ±0 special case, non-representable inputs.
- **Dependencies:** GoogleTest, `elk_reg.h`, `<math.h>`.
- **Integration role:** Guards immediate-encoding correctness used by vector-float optimization paths.
- **Risks:** Conversion corner cases (signed zero, representability limits) are easy to regress and can poison constant folding/encoding.
- **Study notes:** Special handling of `±0.0` and rejection of values that alias reserved VF encodings is explicitly documented and tested.

## `sources/graphics/mesa/src/intel/compiler/elk/elk_vec4.cpp`
- **Purpose:** Core vec4 backend implementation: IR register classes, optimization passes, lowering, payload/uniform setup, register allocation flow, and VS compile path.
- **Important symbols/config:** `src_reg`/`dst_reg` constructors/equality, `vec4_instruction` capability checks, major passes (`opt_algebraic`, `opt_reduce_swizzle`, `opt_register_coalesce`, `lower_simd_width`, `scalarize_df`, `opt_set_dependency_control`), orchestration in `vec4_visitor::run()`, external `elk_compile_vs`.
- **Dependencies:** vec4/fs infrastructure, CFG/live/perf analyses, Intel device/debug info, NIR lowering/postprocess helpers, codegen path (`elk_vec4_generate_assembly`, `elk_fs_generator` for scalar VS).
- **Integration role:** Central execution pipeline for non-scalar vec4 vertex compilation and shared optimization machinery.
- **Risks:** High complexity and architecture-conditional logic (`devinfo->ver/verx10`); pass ordering is critical and regressions can be non-local.
- **Study notes:** `run()` is the best map of pass dependencies and phase boundaries; watch invalidate-analysis calls to understand dataflow/liveness cache correctness.

## `sources/graphics/mesa/src/intel/compiler/elk/elk_vec4.h`
- **Purpose:** Public C++ interface for vec4 backend visitor and assembly entrypoint declarations.
- **Important symbols/config:** `vec4_visitor` API surface (emitters, optimization hooks, lowering hooks, NIR emit hooks, RA/spill controls), analysis members (`live_analysis`, `performance_analysis`), `elk_vec4_generate_assembly`.
- **Dependencies:** `elk_shader.h`, vec4 IR/support headers, GLSL/NIR headers.
- **Integration role:** Contract between vec4 implementation, stage-specific visitors, and external compile entrypoints.
- **Risks:** Large interface breadth; virtual-method requirements mean subclass omissions/errors can fail late.
- **Study notes:** Use this as index of pass and lowering responsibilities before diving into `.cpp` implementations.

## `sources/graphics/mesa/src/intel/compiler/elk/elk_vec4_builder.h`
- **Purpose:** Instruction-builder utility for constructing vec4 IR with consistent exec/group/mask metadata and platform workarounds.
- **Important symbols/config:** `vec4_builder` insertion cursors (`at`, `at_end`, `group`, `exec_all`), typed null regs, ALU/CMP/IF helpers, operand fixups (`fix_unsigned_negate`, `fix_3src_operand`, `fix_math_operand`, `fix_math_instruction`).
- **Dependencies:** vec4 IR allocator/types, backend shader context.
- **Integration role:** Primary ergonomic API for emitting vec4 IR in visitors and tests.
- **Risks:** Builder-side implicit fixups can mask backend restrictions; misuse of dispatch/group can create subtle exec-mask bugs.
- **Study notes:** Critical for understanding why generated IR sometimes includes preparatory MOV/UNPACK ops.

## `sources/graphics/mesa/src/intel/compiler/elk/elk_vec4_cmod_propagation.cpp`
- **Purpose:** Implements local reverse-scan cmod propagation/removal of redundant null-dst compares in vec4.
- **Important symbols/config:** `writemasks_incompatible`, `opt_cmod_propagation_local`, handling for `CMP` with zero/non-zero RHS, `AND`/`MOV` `.nz` forms, flag read/write hazards, swizzle/writemask adaptation when collapsing compares.
- **Dependencies:** vec4 core, CFG utilities, EU conditional helpers (`elk_swap_cmod`).
- **Integration role:** Mid-pipeline optimizer reducing compare instructions and exploiting existing ALU cmod support.
- **Risks:** Highly semantics-sensitive around flags, saturation, integer MUL, and CMP/CMPN special flag behavior.
- **Study notes:** Pair directly with `elk_test_vec4_cmod_propagation.cpp`; tests document intended legality boundaries.

## `sources/graphics/mesa/src/intel/compiler/elk/elk_vec4_copy_propagation.cpp`
- **Purpose:** Implements local copy and constant propagation with per-channel provenance tracking.
- **Important symbols/config:** `copy_entry` (`value[4]`, `saturatemask`), `is_direct_copy`, `get_copy_value`, `try_constant_propagate`, `try_copy_propagate`, architecture/regioning constraints, saturate propagation limitations.
- **Dependencies:** vec4 core, CFG, EU helpers.
- **Integration role:** Key dataflow simplification pass that feeds later algebraic, CSE, DCE, and coalescing opportunities.
- **Risks:** Many legality checks tied to hardware restrictions (3-src, align1 DF ops, source mods, uniform swizzles); missing checks can miscompile.
- **Study notes:** The pass is block-local and resets at control-flow boundaries; this is a deliberate precision-vs-complexity tradeoff.

## `sources/graphics/mesa/src/intel/compiler/elk/elk_vec4_cse.cpp`
- **Purpose:** Local common subexpression elimination for vec4 IR using an available-expression buffer (AEB).
- **Important symbols/config:** `aeb_entry`, `is_expression`, `operands_match`, `instructions_match`, `opt_cse_local`; temp materialization when reusing prior expression result.
- **Dependencies:** vec4 core, live-variable analysis, CFG.
- **Integration role:** Removes duplicate computations within basic blocks and introduces temporaries when needed to preserve values.
- **Risks:** Matching rules are strict but still complex (commutativity, writemask subset, VF immediates); incorrect equivalence can change semantics.
- **Study notes:** Liveness-assisted AEB pruning is central to keeping local CSE safe and bounded.

## `sources/graphics/mesa/src/intel/compiler/elk/elk_vec4_dead_code_eliminate.cpp`
- **Purpose:** Backward dataflow DCE for vec4 instructions, including separate handling for destination and flag liveness.
- **Important symbols/config:** `vec4_visitor::dead_code_eliminate`, live bitsets (`live`, `flag_live`), writemask shrinking, null-dst substitution, NOP conversion/removal, predicate/partial-write constraints.
- **Dependencies:** vec4 live-variable analysis, CFG.
- **Integration role:** Core cleanup pass in optimization loop; enables later simplifications and reduces register pressure.
- **Risks:** Must preserve side effects, accumulator behavior, and flag semantics; partial-write and non-writemask-capable opcodes are sensitive.
- **Study notes:** The dual tracking of data and flag liveness explains many “don’t delete yet” decisions seen in tests.

