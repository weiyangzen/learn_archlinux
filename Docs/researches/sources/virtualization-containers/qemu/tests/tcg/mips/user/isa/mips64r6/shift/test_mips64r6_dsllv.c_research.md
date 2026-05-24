# Research: sources/virtualization-containers/qemu/tests/tcg/mips/user/isa/mips64r6/shift/test_mips64r6_dsllv.c

Source group: `group-036958-b69a9c488e3f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `test_mips64r6_dsllv.c`
- **Purpose**: Validates MIPS64R6 `DSLLV` (64-bit variable logical left shift) in TCG user-mode tests by comparing computed outputs against fixed golden vectors.
- **Important symbols/config**:
  - `TEST_COUNT_TOTAL` = `PATTERN_INPUTS_64_COUNT + RANDOM_INPUTS_64_COUNT`.
  - `do_mips64r6_DSLLV(src, sa, dst)` wrapper executes the instruction under test.
  - Two-phase coverage: pattern matrix then random matrix; indexing packs both into one `b64_result[]`.
  - `b64_expect[]` is the oracle (80 entries in this file).
- **Dependencies**:
  - `wrappers_mips64r6.h` for instruction invocation helper.
  - `test_inputs_64.h` for `b64_pattern`, `b64_random`, and count macros.
  - `test_utils_64.h` for `check_results_64(...)`.
  - `gettimeofday` for elapsed-time reporting.
- **Integration role**: One executable in QEMU’s MIPS64R6 shift test suite; returns pass/fail via `check_results_64` return code for harness consumption.
- **Risks**:
  - Hard-coded expected vectors tightly couple to current input tables; input-table edits require synchronized oracle updates.
  - `isa_ase_name`/`group_name` are assigned but unused (warning risk, possible stale metadata path).
  - Timing measurement is non-deterministic and should not be treated as performance truth.
- **Study notes**: This file is the baseline for 64-bit left shift behavior; useful for checking shift-count masking semantics (variable shift amount behavior encoded indirectly in vectors).

### `test_mips64r6_dsrav.c`
- **Purpose**: Tests `DSRAV` (64-bit variable arithmetic right shift), especially sign propagation on negative inputs.
- **Important symbols/config**:
  - Core flow mirrors DSLLV test structure.
  - `do_mips64r6_DSRAV(...)` is the instruction wrapper.
  - `b64_expect[]` shows arithmetic-right behavior (many `0xffff...` results for negative values).
- **Dependencies**: Same shared headers/utilities as other shift tests (`wrappers_mips64r6.h`, `test_inputs_64.h`, `test_utils_64.h`, `sys/time.h`).
- **Integration role**: Verifies signed-right-shift semantics in QEMU’s MIPS64R6 translation/execution path.
- **Risks**:
  - Oracle brittleness if operand datasets or ordering macros change.
  - Limited diagnosability from single aggregate check call unless harness prints detailed mismatches.
- **Study notes**: Compare directly with `DSRLV`; delta should isolate arithmetic sign-extension vs logical zero-fill.

### `test_mips64r6_dsrlv.c`
- **Purpose**: Validates `DSRLV` (64-bit variable logical right shift), i.e., zero-fill right shifts.
- **Important symbols/config**:
  - `do_mips64r6_DSRLV(...)` wrapper call in dual nested-loop structure.
  - Offset formula for random block appends after pattern block:  
    `PATTERN_SHORT*PATTERN_SHORT + RANDOM_SHORT*i + j`.
  - `b64_expect[]` explicitly differs from DSRAV where sign bits should not propagate.
- **Dependencies**: Same common test framework headers and time measurement.
- **Integration role**: Companion to DSRAV in the 64-bit right-shift validation set; catches incorrect sign handling in emulator/backend.
- **Risks**:
  - If wrappers or input arrays are shared-buggy, all related tests may fail similarly and reduce fault localization.
- **Study notes**: Use DSRAV/DSRLV pair for quick regression triage of signedness bugs in right-shift lowering.

### `test_mips64r6_sllv.c`
- **Purpose**: Tests `SLLV` (word-sized variable logical left shift) under MIPS64R6.
- **Important symbols/config**:
  - Uses 64-bit storage but instruction semantics are 32-bit word-oriented; expected values show upper 32-bit sign extension effects in many cases.
  - `do_mips64r6_SLLV(...)` wrapper executes the op.
  - Same pattern/random matrix structure and elapsed-time bookkeeping.
- **Dependencies**: Same shared wrapper/input/check framework.
- **Integration role**: Validates 32-bit shift op behavior in a 64-bit register environment, which is a common translation edge in MIPS64.
- **Risks**:
  - Easy to misread as pure 64-bit shift due to `uint64_t` arrays; semantic confusion can cause mistaken oracle edits.
- **Study notes**: Contrast with `DSLLV` to understand word-vs-doubleword semantics and sign-extension consequences in result encoding.

### `test_mips64r6_srav.c`
- **Purpose**: Verifies `SRAV` (word-sized variable arithmetic right shift) behavior, including sign extension from 32-bit domain.
- **Important symbols/config**:
  - `do_mips64r6_SRAV(...)` wrapper.
  - Expected vectors include `0xffffffff...` upper halves where 32-bit shifted result is negative, consistent with word op sign-extension in 64-bit GPR context.
- **Dependencies**: Same shared includes and check harness.
- **Integration role**: Ensures TCG/user emulation preserves MIPS64R6 `SRAV` signed word semantics, not just generic 64-bit arithmetic shift.
- **Risks**:
  - Semantics are subtle; future refactors may accidentally apply 64-bit arithmetic shift rules instead of 32-bit word rules.
- **Study notes**: Pair with `SRLV` to isolate arithmetic-vs-logical behavior at 32-bit width.

### `test_mips64r6_srlv.c`
- **Purpose**: Tests `SRLV` (word-sized variable logical right shift) for zero-fill right shifts on 32-bit words.
- **Important symbols/config**:
  - `do_mips64r6_SRLV(...)` wrapper.
  - Same harness skeleton; `b64_expect[]` patterns emphasize zero-fill and 32-bit-result interpretation.
- **Dependencies**: Shared MIPS64R6 wrapper/input/check utilities plus `gettimeofday`.
- **Integration role**: Completes the variable-shift matrix in this directory (`SLLV/SRAV/SRLV` + `DSLLV/DSRAV/DSRLV`) for both width classes.
- **Risks**:
  - Manual oracle maintenance across highly similar files can introduce copy/edit mistakes that look like emulator regressions.
- **Study notes**: Best reviewed alongside `SRAV` and `DSRLV` to separate width effects (32 vs 64) from fill policy effects (logical vs arithmetic).

