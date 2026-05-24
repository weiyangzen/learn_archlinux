# Research: sources/graphics/mesa/src/intel/compiler/brw/test_opt_saturate_propagation.cpp

Source group: `group-021484-93194187d2b4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/intel/compiler/brw/test_opt_cmod_propagation.cpp`
- **Purpose:** Exhaustive unit coverage for `brw_opt_cmod_propagation` (and a few interactions with `brw_opt_algebraic`) to ensure compare/flag logic can be folded into producer ALU ops without semantic drift.
- **Important symbols/config:**
  - Fixture: `cmod_propagation_test : brw_shader_pass_test`.
  - Helper methods: `test_mov_prop`, `test_saturate_prop`, `test_cmp_to_add_sat`, `test_subtract_merge`.
  - Core knobs: `conditional_mod`, `flag_subreg`, predicate state, negation/retype, saturate bit, exec group (`group(...)`), and platform gate `set_gfx_verx10(125)` for `BFN`.
- **Dependencies:** `test_helpers.h`, `brw_builder.h`, pass entry points (`brw_opt_cmod_propagation`, `brw_opt_algebraic`), and IR builders (`ADD/CMP/MOV/SEL/AND/OR/NOT/BFN/...`).
- **Integration role:** Acts as semantic contract for flag-producing optimizations across type domains (`F/D/UD/W`), flag lanes, saturation, and pass ordering; catches regressions in backend flag behavior.
- **Risks covered/exposed:**
  - Signed/unsigned reinterpretation hazards, float-int conversion hazards, NaN/clamp behavior under saturate.
  - Incorrect propagation across flag reads/writes, mixed flag subregisters, and exec-group half-flag issues.
  - Ordering-sensitive behavior (comments explicitly note reverse block walk assumptions).
- **Study notes:** Best read by scenario families: basic fold, interference barriers, subtract/CMP equivalence, NOT-to-logic via algebraic pass, saturate-aware folds, BFN-specific rules, and repeated-MOV dedup patterns.

## `sources/graphics/mesa/src/intel/compiler/brw/test_opt_combine_constants.cpp`
- **Purpose:** Validates `brw_opt_combine_constants` rewrites that reduce duplicate immediates by materializing shared constants in temporary registers.
- **Important symbols/config:**
  - Fixture: `CombineConstantsTest`.
  - Cases: simple `SEL` immediate sharing, nested `DO/WHILE` control-flow handling, integer-negation pairing across float-typed SELs, and accumulator destination constraints.
  - Uses `exp.uniform().MOV(...)` to pin expected constant materialization pattern.
- **Dependencies:** `test_helpers.h`, `brw_builder.h`, control-flow opcodes (`DO/WHILE/SHADER_OPCODE_FLOW`), and predicate-driven `SEL`.
- **Integration role:** Guards a code-size/register-pressure optimization that must preserve type correctness and CFG structure.
- **Risks covered/exposed:**
  - Misplacement across control-flow boundaries.
  - Illegal type-changing when destination is accumulator.
  - Incorrect negation sharing when bit-level reinterpretation is required.
- **Study notes:** Compare `sel_f_integer_negation` vs `sel_to_accumulator` to see where the pass is allowed to change instruction type and where it must not.

## `sources/graphics/mesa/src/intel/compiler/brw/test_opt_copy_propagation.cpp`
- **Purpose:** Checks `brw_opt_copy_propagation` replaces move-copied sources with originals only when safe.
- **Important symbols/config:**
  - Fixture: `copy_propagation_test`.
  - `basic` verifies straightforward MOV→use substitution.
  - `maxmax_sat_imm` is a matrix asserting many `SEL`+sat+cmod combinations should *not* propagate.
  - Mixed-sign tests cover `D/UD/UW/W` reinterpretation edge cases.
- **Dependencies:** `test_helpers.h`, `brw_builder.h`, ops like `MOV`, `ADD`, `SEL`, `BFE`.
- **Integration role:** Protects correctness of copy-prop in backend IR where type reinterpretation and saturation can make naïve substitution invalid.
- **Risks covered/exposed:** Sign/width reinterpretation bugs, vector-immediate aliasing issues, and cmod/saturate interaction mistakes.
- **Study notes:** The negative tests are the key signal: this file mostly documents propagation barriers rather than aggressive folding.

## `sources/graphics/mesa/src/intel/compiler/brw/test_opt_cse.cpp`
- **Purpose:** Minimal guard for CSE-def pass (`brw_opt_cse_defs`) around invalid `ADD3` equivalence.
- **Important symbols/config:**
  - Fixture: `cse_test`.
  - `set_gfx_verx10(125)` enables `ADD3` environment.
  - Two `ADD3` writes with different third source (`src2` vs `src3`) both setting `cmod NZ`.
- **Dependencies:** `test_helpers.h`, `brw_builder.h`.
- **Integration role:** Ensures CSE does not merge non-identical null-dst flag-producing expressions.
- **Risks covered/exposed:** Over-aggressive CSE on flag-only defs can silently corrupt control flow.
- **Study notes:** Single test, but high value: it nails a correctness boundary for “looks similar” arithmetic ops.

## `sources/graphics/mesa/src/intel/compiler/brw/test_opt_register_coalesce.cpp`
- **Purpose:** Validates `brw_opt_register_coalesce` move elimination/coalescing under liveness and side-effect constraints.
- **Important symbols/config:**
  - Fixture: `RegisterCoalesceTest`.
  - Scenarios: basic coalesce, interference rejection, containment-allowing coalesce, compound-register alias safety, and MOV carrying flag write (`conditional_mod`) handling.
- **Dependencies:** `test_helpers.h`, `brw_builder.h`, predicate/cmod semantics.
- **Integration role:** Protects register-pressure/perf optimization while ensuring no value lifetime or flag semantic breakage.
- **Risks covered/exposed:**
  - Hidden interference when source/dest both remain live.
  - Partial/offset compound register corruption.
  - Dropping required flag-generation behavior while removing MOV.
- **Study notes:** `MovWithFlagRegisterWrite` shows a subtle but important transform: data move can be removed while preserving flag side effect via `null` destination MOV.

## `sources/graphics/mesa/src/intel/compiler/brw/test_opt_saturate_propagation.cpp`
- **Purpose:** Tests `brw_opt_saturate_propagation` that pushes `sat` from consumer MOV back into producer arithmetic when provably equivalent.
- **Important symbols/config:**
  - Fixture: `saturate_propagation_test`.
  - Covered producers: `ADD`, `MUL`, `MAD`, including negate and immediate-negation rewrites.
  - Barrier conditions: extra unsaturated uses, predicated producer, abs source, multiple sat consumers, exec-size mismatch, and offset/partial uses.
- **Dependencies:** `test_helpers.h`, `brw_builder.h`, `LOAD_REG`, predicate and grouping controls.
- **Integration role:** Ensures backend can reduce extra saturation MOVs while preserving dataflow and lane semantics.
- **Risks covered/exposed:** Incorrect negate/imm sign rewrite, invalid propagation across partial-region consumers, and semantic changes under predicate or multi-use.
- **Study notes:** Positive tests define exact algebraic rewrite shape; negative tests define legality envelope (especially exec-size and regioning constraints).

## `sources/graphics/mesa/src/intel/compiler/brw/test_simd_selection.cpp`
- **Purpose:** Verifies SIMD compile/selection policy for compute shaders (`SIMD8/16/32`) based on workgroup size, spills, required width, and debug overrides.
- **Important symbols/config:**
  - Fixtures: `SIMDSelectionTest`, `SIMDSelectionCS`.
  - State objects: `intel_device_info`, `brw_cs_prog_data`, `brw_simd_selection_state`.
  - Key APIs: `brw_simd_should_compile`, `brw_simd_mark_compiled`, `brw_simd_select`, `brw_simd_select_for_workgroup_size`, `brw_simd_first_compiled`, `brw_simd_any_compiled`.
  - Debug control: `intel_debug` / `DEBUG_DO32`.
- **Dependencies:** `brw_private.h`, shader/devinfo headers, `ralloc`, `gtest`.
- **Integration role:** Encodes policy contract for multi-variant CS compilation and runtime variant selection.
- **Risks covered/exposed:** Choosing spilled wider modes when narrower viable modes exist, invalid selection when required width not compiled, and variable local-size edge behavior.
- **Study notes:** The “variable workgroup size” tests are central: they separate compile-time mask building from per-dispatch runtime SIMD choice.

## `sources/graphics/mesa/src/intel/compiler/brw/test_vf_float_conversions.cpp`
- **Purpose:** Validates bidirectional conversion between Intel VF encoded float format and IEEE float (`brw_vf_to_float`, `brw_float_to_vf`).
- **Important symbols/config:**
  - Fixture precomputes decode table in `SetUp()` using exponent/mantissa decomposition and `ldexpf`.
  - Helper `f2u` compares float bit patterns exactly.
  - Tests: full domain roundtrip (`0..255` with sign bit), zero special casing, and nonrepresentable rejection.
- **Dependencies:** `gtest`, `math.h`, `brw_reg.h`.
- **Integration role:** Guards correctness of low-level immediate encoding/decoding used by backend instruction emission.
- **Risks covered/exposed:** Signed zero preservation, collision with VF values that normally map to ±0.125, and proper `-1` signaling for unrepresentable floats.
- **Study notes:** This file is effectively a spec for VF numeric domain boundaries and special-case behavior.

