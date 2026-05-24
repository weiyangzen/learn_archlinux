# Research: sources/graphics/mesa/src/intel/compiler/elk/elk_test_fs_saturate_propagation.cpp

Source group: `group-021501-ede5a218855f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/intel/compiler/elk/elk_simd_selection.cpp`

- **Purpose**: Decides which SIMD widths (8/16/32) should be compiled and selected for ELK compute shaders, including runtime selection for variable workgroup sizes.
- **Important symbols/config**:
  - `elk_required_dispatch_width()` returns fixed subgroup size when min=max, else `0`.
  - `elk_simd_should_compile()` applies filters: spill status, required width, workgroup/thread limits, SIMD32 gating, and `INTEL_DEBUG` bitmask control.
  - `elk_simd_mark_compiled()` updates `compiled[]`, `spilled[]`, `prog_mask`, `prog_spilled`.
  - `elk_simd_select()` prefers largest compiled non-spilled variant.
  - `elk_simd_select_for_workgroup_size()` re-evaluates recorded variants against an alternate workgroup size without recompiling.
- **Dependencies**: `shader_info`, `intel_device_info`, debug flags (`INTEL_DEBUG`, `intel_simd`), `elk_cs_prog_data`, `elk_simd_selection_state`.
- **Integration role**: Core policy layer between compile-time variant generation and dispatch/runtime variant choice.
- **Risks**:
  - Hardcoded stage switch only handles compute; non-compute in this path hits `UNREACHABLE`.
  - SIMD32 rule is heuristic (`DEBUG_DO32` override) and may hide performance wins.
  - Correctness depends on `prog_mask/prog_spilled` faithfully reflecting all compiled variants.
- **Study notes**:
  - Trace where `intel_simd`/`DEBUG_CS_SIMD8` are initialized.
  - Compare this policy with any later perf-analysis-based selection TODO.

---

## FILE: `sources/graphics/mesa/src/intel/compiler/elk/elk_test_eu_compact.cpp`

- **Purpose**: Validates instruction compaction/uncompaction round-trip behavior and robustness under bit-level fuzzing.
- **Important symbols/config**:
  - `test_compact_instruction()` checks compact→uncompact equality and “no mutation on failed compact”.
  - `clear_pad_bits()` and `skip_bit()` encode arch-specific pad/reserved-bit handling for fuzzing.
  - `test_fuzz_compact_instruction()` flips bit pairs, validates instruction legality, then retests compaction.
  - Parameterized fixture spans `verx10` and `ELK_ALIGN_1/16`; special pre-IvyBridge subset.
- **Dependencies**: `elk_eu` encode/decode APIs, `elk_validate_instruction`, disassembler/debug helpers, GoogleTest.
- **Integration role**: Regression net for ISA encoding correctness across gens and access modes.
- **Risks**:
  - Pad-bit rules are subtle and generation-specific; wrong masks can create false negatives/positives.
  - Fuzz coverage is broad but bounded by skip/clear heuristics.
- **Study notes**:
  - Map `skip_bit` conditions back to PRM bit layouts.
  - Check whether newer gens require extra padding exceptions.

---

## FILE: `sources/graphics/mesa/src/intel/compiler/elk/elk_test_eu_validate.cpp`

- **Purpose**: Exhaustive validation-suite for EU instruction legality rules across many Intel generations/platforms.
- **Important symbols/config**:
  - Parameterized by device name (`brw`…`chv`) via PCI lookup.
  - `validate()` wrapper runs `elk_validate_instructions()` and optional disassembly (`TEST_DEBUG`).
  - Massive rule coverage: exec-size encodings, file/type encodings, regioning constraints, align1/align16 rules, mixed-float constraints, qword low-power restrictions, indirect addressing, depctrl restrictions, accumulator/ARF constraints, immediate vector alignment/stride.
- **Dependencies**: ISA/device-info init, validator, disasm infra, bitset utilities.
- **Integration role**: Main conformance contract for validator behavior; protects backend legality checks used before code emission.
- **Risks**:
  - Very high complexity and platform branching; easy to regress niche gen-specific cases.
  - Some expectations depend on evolving hardware generations (`verx10 >= 125`, platform-specific forks).
- **Study notes**:
  - Group tests by rule family when reading (regioning, type encoding, mixed float, low-power qword).
  - Cross-reference failing cases with validator implementation tables/macros first.

---

## FILE: `sources/graphics/mesa/src/intel/compiler/elk/elk_test_fs_cmod_propagation.cpp`

- **Purpose**: Verifies FS optimization `opt_cmod_propagation()` that folds/removes compare/mov/not patterns into producer instruction conditional mods.
- **Important symbols/config**:
  - Test fixture builds synthetic FS IR and checks CFG/IP changes.
  - Helper methods:
    - `test_mov_prop()` exercises MOV-to-ALU cmod transfer across type combinations.
    - `test_saturate_prop()` checks cmod propagation with saturated producers.
  - Covers hazards: flag subreg mismatches, intervening flag writes/reads, predication, type-conversion semantics, signed/unsigned mismatch, negation inversion, sel/minmax generation-specific behavior, NOT-to-AND/OR flips.
- **Dependencies**: `elk_fs_visitor`, `fs_builder`, CFG dumps, conditional mod/predicate helpers.
- **Integration role**: Guards optimizer correctness and prevents silent control-flow/flag semantic changes.
- **Risks**:
  - Extremely sensitive to flag semantics and type reinterpretation; small optimizer changes can invalidate many corner assumptions.
  - Gen-dependent behavior (e.g., gfx5 sel/minmax lowering) can cause brittle expectations.
- **Study notes**:
  - Read alongside optimizer implementation path order (reverse block walk impacts chosen transform).
  - Track tests that assert “no change” due to subtle numeric conversion corner cases.

---

## FILE: `sources/graphics/mesa/src/intel/compiler/elk/elk_test_fs_combine_constants.cpp`

- **Purpose**: Tests `opt_combine_constants()` FS pass, including control-flow safety around nested `DO/WHILE`.
- **Important symbols/config**:
  - `Simple`: expects transformation progress on `SEL` with two immediates and resulting `MOV`+`SEL` structure.
  - `DoContainingDo`: regression-style test ensuring nested loops are not broken/emptied by the pass.
  - Uses compute shader visitor on Gen9 setup.
- **Dependencies**: FS visitor, CFG, builder loop constructs (`DO`, `WHILE`), validator.
- **Integration role**: Lightweight safety net for a newer constants-combination optimization.
- **Risks**:
  - Test currently checks coarse structural properties (“MOV and SEL”, non-empty CFG), so it may miss subtler miscompiles.
- **Study notes**:
  - Strengthen with semantic checks on exact source rewrites and dominance placement of inserted MOVs.

---

## FILE: `sources/graphics/mesa/src/intel/compiler/elk/elk_test_fs_copy_propagation.cpp`

- **Purpose**: Validates `opt_copy_propagation()` behavior in FS IR, including saturate/SEL interaction constraints.
- **Important symbols/config**:
  - `basic` ensures simple MOV source propagation into later ALU source.
  - `maxmax_sat_imm` matrix explores when saturated MOV can be propagated into conditional SEL with immediate values; all listed cases currently expect no propagation.
  - Gen4 fixture baseline.
- **Dependencies**: FS optimizer, CFG, IR instruction inspection.
- **Integration role**: Protects correctness of source substitution under condition-mod and saturate semantics.
- **Risks**:
  - Alias/liveness and saturate semantics are easy to over-optimize; false-positive propagation can alter clamping behavior.
- **Study notes**:
  - Investigate comment vs expectation in `maxmax_sat_imm` if future pass grows smarter (“can do better” hints intended evolution).

---

## FILE: `sources/graphics/mesa/src/intel/compiler/elk/elk_test_fs_saturate_propagation.cpp`

- **Purpose**: Tests `opt_saturate_propagation()` that pushes `.sat` from consumer MOV into producer ALU when safe.
- **Important symbols/config**:
  - Covers positive cases (`ADD/MUL/MAD` including negated dest rewrite) and many blockers:
    - extra unsaturated uses,
    - predicated producer,
    - abs source, exec-size mismatch,
    - partial/offset uses,
    - intervening writes,
    - conflicting saturating consumers.
- **Dependencies**: FS IR, builder modifiers (`set_saturate`, neg/abs), CFG.
- **Integration role**: Ensures algebraic/SSA-like transform preserves value/flag semantics and lane coverage.
- **Risks**:
  - Negation folding through ops is opcode-specific; mistakes can flip meaning.
  - Multi-use and subregister/component interactions are high-risk for latent miscompile.
- **Study notes**:
  - Compare allowed opcodes in pass with tested opcodes to find untested transform paths.
  - Pay attention to region/component barriers (`component(dst0, 8)` case).

---

## FILE: `sources/graphics/mesa/src/intel/compiler/elk/elk_test_predicated_break.cpp`

- **Purpose**: Validates `elk_opt_predicated_break()` loop-control optimization removing `IF` wrappers around `BREAK/CONTINUE` by predicate transfer.
- **Important symbols/config**:
  - Two shaders are built (`shader_a` optimized, `shader_b` expected form) and compared via CFG dump string (`ASSERT_SHADERS_MATCH`).
  - Scenarios: top break, top break + continue, bottom break + continue, two breaks; one bottom-break case disabled.
- **Dependencies**: FS loop/control-flow builder (`DO/WHILE/IF/BREAK/CONTINUE`), CFG dumper, predication fields.
- **Integration role**: Guards CFG-preserving control-flow canonicalization before later passes/codegen.
- **Risks**:
  - String-based CFG equivalence is convenient but brittle to benign formatting/order changes.
  - Disabled test indicates unfinished/fragile transform space for bottom-break canonicalization.
- **Study notes**:
  - Revisit disabled `BottomBreakWithoutContinue` to understand missing safety conditions.
  - Consider semantic equivalence checks beyond textual CFG dumps.

