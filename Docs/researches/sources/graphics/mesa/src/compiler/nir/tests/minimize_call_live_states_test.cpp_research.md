# Research: sources/graphics/mesa/src/compiler/nir/tests/minimize_call_live_states_test.cpp

Source group: `group-020878-657ff0fb0077`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/compiler/nir/tests/algebraic_parser_test.py`
- **Purpose:** Validates `nir_algebraic` pattern parser/validator error handling, especially bit-size consistency checks for search/replace expressions.
- **Important symbols/config:** `ValidatorTests.common()` asserts exact `AssertionError` strings; uses `SearchAndReplace(pattern, AlgebraicPass("test", []))`.
- **Dependencies:** Python `unittest`; local `nir_algebraic` module via `sys.path` manipulation.
- **Integration role:** Locks parser diagnostics and rejection behavior for malformed algebraic rules (source count, variable bit-size conflicts, fixed-size op constraints, ambiguous replacement size).
- **Risks/study notes:** String-equality assertions are brittle to wording changes; tests intentionally document user-facing internal diagnostics.

### `sources/graphics/mesa/src/compiler/nir/tests/algebraic_tests.cpp`
- **Purpose:** Verifies correctness of algebraic/IDIV/MSAD/MQSAD optimization passes by comparing optimized and reference constant-folded results.
- **Important symbols/config:** `algebraic_test_base::test_op`, `require_one_alu`; derived fixtures run `nir_opt_algebraic`, `nir_opt_idiv_const`, `nir_opt_mqsad`; options toggles like `has_msad`, `has_shfr32`.
- **Dependencies:** `nir_test.h`, NIR builder helpers, pass pipeline (`nir_opt_constant_folding`, `nir_opt_dce`, `nir_opt_copy_prop`).
- **Integration role:** Regression coverage for arithmetic rewrites and hardware-ish pattern recognition (`nir_op_msad_4x8`, `nir_op_mqsad_4x8`).
- **Risks/study notes:** Heavy reliance on constant folding and 32-bit conversion in checks; semantic drift in helper passes can change expected shapes.

### `sources/graphics/mesa/src/compiler/nir/tests/builder_tests.cpp`
- **Purpose:** Tests `nir_extract_bits` behavior across unaligned and mixed-bit-width source packs.
- **Important symbols/config:** `nir_builder_test::store_test_val`, `type_for_def`; test class `nir_extract_bits_test`; one vec8-related case disabled.
- **Dependencies:** `nir_test.h`, NIR constant folding pass.
- **Integration role:** Ensures builder-generated bit extraction lowers to foldable constants with correct byte/bit assembly.
- **Risks/study notes:** Coverage is narrow and constant-data focused; disabled test marks known vector-width support gap.

### `sources/graphics/mesa/src/compiler/nir/tests/comparison_pre_tests.cpp`
- **Purpose:** Validates `nir_opt_comparison_pre_impl` transformations that canonicalize compare+arithmetic patterns across control-flow.
- **Important symbols/config:** Many hand-built `flt` + `fadd/fneg` patterns; explicit swizzle cases (`xxxx`, `wwww`); positive and negative (`EXPECT_TRUE`/`EXPECT_FALSE`) tests.
- **Dependencies:** `gtest`, `nir.h`, `nir_builder.h`.
- **Integration role:** Protects PRE-like comparison rewrites and legality conditions (scalar-only, swizzle compatibility, multi-component load constraints).
- **Risks/study notes:** Mostly shape/progress assertions, not full IR equality; comments contain before/after sketches useful for pass intent.

### `sources/graphics/mesa/src/compiler/nir/tests/control_flow_tests.cpp`
- **Purpose:** Exercises CFG correctness under mutation (jump removal) and loop-LCSSA conversion around deref rematerialization.
- **Important symbols/config:** `delete_break_in_loop` checks successor/pred maps before/after `nir_instr_remove`; `lcssa_iter_safety_during_deref_remat` guards iterator/remat bug.
- **Dependencies:** `nir_test.h`, metadata validation (`nir_metadata_require`, `nir_validate_shader`, `nir_validate_ssa_dominance`).
- **Integration role:** Prevents subtle CFG and SSA breakage in core control-flow utilities.
- **Risks/study notes:** Very structural tests; sensitive to CFG invariants and block placement assumptions.

### `sources/graphics/mesa/src/compiler/nir/tests/core_tests.cpp`
- **Purpose:** Tests `nir_instr_free_and_dce` deletion semantics and cursor behavior.
- **Important symbols/config:** `shader_contains_def` helper with `nir_foreach_def`; verifies cascade DCE and returned cursor (`nir_before_def`, `nir_before_impl`).
- **Dependencies:** `nir_test.h`.
- **Integration role:** Guards core instruction-removal API used by many transforms.
- **Risks/study notes:** Targets prior multi-source double-removal/segfault risk; useful reference for expected cursor contracts.

### `sources/graphics/mesa/src/compiler/nir/tests/dce_tests.cpp`
- **Purpose:** Regression tests for `nir_opt_dce` and `nir_opt_dead_cf` in tricky CFG shapes.
- **Important symbols/config:** `create_one_source_phi`; cases include return-before-loop, jump-before-constant-if, unreachable phi cleanup.
- **Dependencies:** `nir_test.h`.
- **Integration role:** Ensures dead-code and dead-control-flow passes preserve correctness with jumps, loops, and phi placement.
- **Risks/study notes:** Focuses on historical corner cases; limited breadth beyond targeted bugs.

### `sources/graphics/mesa/src/compiler/nir/tests/format_convert_tests.cpp`
- **Purpose:** Parameterized conformance tests for `nir_format_pack_rgba` / `nir_format_unpack_rgba` against CPU `util_format_*`.
- **Important symbols/config:** `TEST_P(rgba, pack/unpack)`, deterministic `rand_u16` dataset, large `INSTANTIATE_TEST_SUITE_P` format list; little-endian guard (`#if UTIL_ARCH_LITTLE_ENDIAN`).
- **Dependencies:** `nir_format_convert.h`, Gallium format utils (`u_formats.h`, `format_srgb.h`, `half_float.h`, endian/math helpers), gtest params.
- **Integration role:** Cross-validates NIR format conversion lowering with canonical util-format behavior across many packed formats/types/colorspaces.
- **Risks/study notes:** Excludes formats known to differ bit-for-bit (commented); endian-specific assumptions are explicit.

### `sources/graphics/mesa/src/compiler/nir/tests/fp_class_tests.cpp`
- **Purpose:** Verifies floating-point class analysis is conservative/correct versus actual constant-folded results.
- **Important symbols/config:** `SRC_VAL_COUNT=17` edge-heavy corpus (NaN, infinities, min/max, signed zero); `test_op1/2/3`; macro-generated tests for many ops.
- **Dependencies:** `nir_range_analysis.h`, `nir_try_constant_fold_alu`, gtest.
- **Integration role:** Protects optimizer reasoning that relies on FP class masks.
- **Risks/study notes:** Combinatorial cost is high (esp. ternary ops); failure diagnostics print raw/value forms for debugging.

### `sources/graphics/mesa/src/compiler/nir/tests/load_store_vectorizer_tests.cpp`
- **Purpose:** Extensive behavioral suite for `nir_opt_load_store_vectorize` across UBO/SSBO/push-const/shared, aliasing, barriers, mixed widths, robust modes, offset shifts, and overfetch/hole policies.
- **Important symbols/config:** Fixture helpers (`create_*load/store`, `run_vectorizer`, `mem_vectorize_callback`, `shared_type_info`), maps tracking rewritten mov/load uses, many bug-regression cases and disabled TODO tests.
- **Dependencies:** `nir.h`, `nir_test.h`, many NIR intrinsics/passes.
- **Integration role:** Primary contract testbed for vectorizer legality and rewrite quality.
- **Risks/study notes:** Large and policy-sensitive; behavior depends on callback knobs (`max_components`, `overfetch`, `max_hole_size`) and pass ordering (`cse`, copy-prop, algebraic, const-fold).

### `sources/graphics/mesa/src/compiler/nir/tests/loop_analyze_tests.cpp`
- **Purpose:** Massive matrix testing for `nir_loop_analyze_impl` trip-count inference and induction-variable discovery.
- **Important symbols/config:** IR builders (`loop_builder`, `loop_builder_invert`, `loop_builder_two_terminators`), many macro-generated tests for known/inexact/unknown/infinite counts, reversed comparators and transformed predicates.
- **Dependencies:** `nir.h`, `nir_builder.h`, `util/hash_table.h`, gtest.
- **Integration role:** Core validation of loop metadata used by unrolling and other loop optimizations.
- **Risks/study notes:** Heavy macro indirection can hinder readability; coverage is broad but tightly coupled to analysis heuristics.

### `sources/graphics/mesa/src/compiler/nir/tests/loop_unroll_tests.cpp`
- **Purpose:** Tests `nir_opt_loop_unroll` decisions/results across arithmetic progressions, unknown init values, and partial-unroll OOB scenarios.
- **Important symbols/config:** Macros `UNROLL_TEST_INSERT` / `_UNKNOWN_INIT_...`; helpers for building loops and counting used/unused ops/loops.
- **Dependencies:** `gtest`, `nir.h`, `nir_builder.h`, `nir_phi_builder.h`.
- **Integration role:** Confirms unroll pass obeys loop-analysis output and handles residual loops safely.
- **Risks/study notes:** Assertions use instruction/loop counts (shape-based, brittle to unrelated optimizer changes); float-mul tests are explicitly disabled.

### `sources/graphics/mesa/src/compiler/nir/tests/lower_alu_width_tests.cpp`
- **Purpose:** Regression test for operation-order correctness when lowering ALU width (`fdot` exact-math case).
- **Important symbols/config:** `b->fp_math_ctrl = nir_fp_exact`; checks constant result after `nir_lower_alu_width` + constant folding.
- **Dependencies:** `nir_test.h`.
- **Integration role:** Prevents precision/overflow regressions from reassociation/order changes in lowering.
- **Risks/study notes:** Single targeted test; high value but narrow coverage.

### `sources/graphics/mesa/src/compiler/nir/tests/lower_discard_if_tests.cpp`
- **Purpose:** Verifies `nir_lower_discard_if(..., nir_move_terminate_out_of_loops)` hoists/consolidates terminate operations out of loops (including nested loops).
- **Important symbols/config:** Fragment-shader fixture; tests use `check_nir_string(NIR_REFERENCE_SHADER(...))` with full expected IR.
- **Dependencies:** `nir.h`, `nir_builder.h`, `nir_test.h`.
- **Integration role:** Locks exact structural lowering for discard/terminate control-flow semantics.
- **Risks/study notes:** Stringified IR matching is very strict and can be maintenance-heavy after benign IR formatting/order changes.

### `sources/graphics/mesa/src/compiler/nir/tests/minimize_call_live_states_test.cpp`
- **Purpose:** Tests `nir_minimize_call_live_states` around indirect calls, ensuring post-call recomputation minimizes live state.
- **Important symbols/config:** Fixture creates `indirect_decl`; scenarios include no-live-state, intrinsic/ALU liveness, call inside `if`, call inside loop; verified via full `check_nir_string`.
- **Dependencies:** `nir_test.h`.
- **Integration role:** Validates call-liveness shrinking pass used to reduce register/live-range pressure around calls.
- **Risks/study notes:** Exact-IR expected strings can be brittle; good coverage of CFG contexts where liveness restoration is tricky.

