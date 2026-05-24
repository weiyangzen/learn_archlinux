# Research: sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/logic/test_msa_nor_v.c

Source group: `group-036949-207c9541a08b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/logic/test_msa_and_v.c`

- **Purpose**: Validates MIPS MSA `AND.V` (bitwise AND on 128-bit vectors) in QEMU TCG user-mode tests.
- **Important symbols/config**:
  - `TEST_COUNT_TOTAL`: `(PATTERN_INPUTS_SHORT_COUNT^2) + (RANDOM_INPUTS_SHORT_COUNT^2)`.
  - `instruction_name = "AND.V"` plus `isa_ase_name = "MSA"` / `group_name = "Logic"` for result reporting.
  - `b128_expect[TEST_COUNT_TOTAL][2]`: golden outputs (two `uint64_t` halves per 128-bit vector).
  - `do_msa_AND_V(...)`: instruction wrapper under test.
- **Dependencies**:
  - `wrappers_msa.h`: `reset_msa_registers`, `do_msa_AND_V`.
  - `test_inputs_128.h`: `b128_pattern`, `b128_random`, and their `*_COUNT` constants.
  - `test_utils_128.h`: `check_results_128(...)`.
  - `sys/time.h`: elapsed-time measurement via `gettimeofday`.
- **Integration role**: Standalone test binary; computes all pairwise pattern and random combinations, then returns checker result as process exit status for harness pass/fail.
- **Risks / caveats**:
  - Hardcoded expected table is brittle if input fixtures or ordering change.
  - Uses wall-clock `gettimeofday` (not monotonic), so timing is informational only.
  - Indexing math must stay consistent with `check_results_128` flattening (`&b128_result[0][0]`).
- **Study notes**:
  - Pattern block exercises canonical masks (all-ones, all-zeros, alternating bits, structured bit patterns) to stress truth-table behavior.
  - Random block extends coverage to less regular bit interactions.

## `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/logic/test_msa_nor_v.c`

- **Purpose**: Validates MIPS MSA `NOR.V` semantics (`~(a | b)` lane-wise on 128-bit vectors).
- **Important symbols/config**:
  - Same harness structure and `TEST_COUNT_TOTAL` formula as other logic tests.
  - `instruction_name = "NOR.V"`.
  - `do_msa_NOR_V(...)` and `b128_expect` golden table.
- **Dependencies**: Same three local MSA test headers plus `sys/time.h`/`stdint.h`.
- **Integration role**: Part of the logic-instruction conformance suite; result code from `check_results_128` feeds automated regression outcomes.
- **Risks / caveats**:
  - Expectation table maintenance overhead is high; any fixture drift invalidates many rows.
  - Correctness depends on stable vector half ordering (`[2]` 64-bit chunks).
- **Study notes**:
  - Many values are complementary to OR behavior, which is a useful cross-check when reviewing failures.
  - Preserves identical loop/index strategy as sibling tests, making diffs mostly instruction-specific.

## `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/logic/test_msa_or_v.c`

- **Purpose**: Tests MIPS MSA `OR.V` bitwise OR over 128-bit vectors.
- **Important symbols/config**:
  - `instruction_name = "OR.V"`.
  - `do_msa_OR_V(...)` wrapper called over full pairwise pattern/random grids.
  - `b128_expect` encodes expected OR truth-table outcomes plus random-case outputs.
- **Dependencies**: `wrappers_msa.h`, `test_inputs_128.h`, `test_utils_128.h`, `gettimeofday`.
- **Integration role**: Core boolean-logic validation within `tests/tcg/mips/user/ase/msa/logic`; same reporting path via `check_results_128`.
- **Risks / caveats**:
  - Large literal table can hide transcription mistakes; failures require careful index mapping back to `(i, j)`.
  - Timing capture around full loops may vary across hosts and is not a strict performance benchmark.
- **Study notes**:
  - Early rows visibly confirm OR identities (`x | 0 = x`, `x | ~0 = ~0`), helpful for sanity-checking table alignment.
  - Structure is intentionally parallel to AND/NOR/XOR tests for maintainability.

## `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/logic/test_msa_xor_v.c`

- **Purpose**: Verifies MIPS MSA `XOR.V` behavior on 128-bit vectors.
- **Important symbols/config**:
  - `instruction_name = "XOR.V"`.
  - `do_msa_XOR_V(...)` executes instruction via wrapper.
  - `b128_expect` includes identity/inverse cases (`x ^ x = 0`, `x ^ 0 = x`, `x ^ ~0 = ~x`) and random pairs.
- **Dependencies**: Same shared MSA test infrastructure headers and time utilities as peer files.
- **Integration role**: Completes boolean-logic quartet coverage (AND/OR/NOR/XOR) in the MSA TCG test set; exit code integrates directly with test harness verdicts.
- **Risks / caveats**:
  - Hardcoded expectations and fixed dataset reduce flexibility but improve determinism.
  - Any change in fixture count constants impacts array sizing and index arithmetic globally.
- **Study notes**:
  - This file is especially useful for detecting bit-lane inversion/mix-up bugs because XOR amplifies mismatch patterns.
  - Consistent harness template across files suggests these are partly generated or tightly standardized tests.

