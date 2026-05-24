# Research: sources/virtualization-containers/qemu/tests/tcg/mips/user/isa/mips64r6/bit-count/test_mips64r6_dclo.c

Source group: `group-036953-36249283cd9e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/tests/tcg/mips/user/isa/mips64r6/bit-count/test_mips64r6_clo.c`
- **Purpose**: Validates MIPS64R6 `CLO` (count leading ones) behavior over a fixed corpus (`pattern` + `random`) and reports pass/fail via shared test utility.
- **Important symbols/config**:
  - `TEST_COUNT_TOTAL = PATTERN_INPUTS_64_COUNT + RANDOM_INPUTS_64_COUNT`.
  - `b64_expect[]` hardcodes expected `CLO` counts (first block is structured edge patterns, tail appears random corpus expectations).
  - Calls `do_mips64r6_CLO(...)` and `check_results_64(...)`.
  - Measures runtime with `gettimeofday`.
- **Dependencies**:
  - `wrappers_mips64r6.h` for instruction wrapper.
  - `test_inputs_64.h` for `b64_pattern_se` / `b64_random_se`.
  - `test_utils_64.h` for result checking/reporting.
- **Integration role**: One instruction-specific TCG user-mode regression in QEMU’s MIPS64R6 bit-count suite.
- **Risks**:
  - Expected table is tightly coupled to input vectors; any input-set update requires synchronized expected updates.
  - Uses sign-extended input arrays (`*_se`), so this test targets specific operand shaping, not all possible raw 64-bit encodings.
  - `isa_ase_name` and `group_name` are set but unused (potential warning noise).
- **Study notes**: `CLO` here behaves as 32-bit-style leading-one count on provided sign-extended operands (e.g., all-ones case expects `0x20`).

### FILE: `sources/virtualization-containers/qemu/tests/tcg/mips/user/isa/mips64r6/bit-count/test_mips64r6_clz.c`
- **Purpose**: Tests MIPS64R6 `CLZ` (count leading zeros) across the same shared 64-bit test corpus format.
- **Important symbols/config**:
  - Same harness pattern as `CLO`.
  - `b64_expect[]` mirrors complementary expectations to `CLO` for many pattern entries (e.g., where `CLO` is high, `CLZ` is low).
  - Uses `do_mips64r6_CLZ(...)`.
- **Dependencies**:
  - Same three shared headers; inputs from `b64_pattern_se` / `b64_random_se`.
- **Integration role**: Companion regression to `CLO`, ensuring both leading-bit count directions are validated under TCG.
- **Risks**:
  - Hardcoded expected values are maintenance-sensitive.
  - Same unused metadata locals.
  - Semantics may be misread as 64-bit count unless one notices `0x20` ceiling in pattern expectations.
- **Study notes**: Pattern block strongly indicates 32-bit counting semantics on sign-extended operands (e.g., all-zero-like case expects `32`).

### FILE: `sources/virtualization-containers/qemu/tests/tcg/mips/user/isa/mips64r6/bit-count/test_mips64r6_dclo.c`
- **Purpose**: Verifies `DCLO` (doubleword count leading ones) for MIPS64R6.
- **Important symbols/config**:
  - Same loop/timing/check harness.
  - `b64_expect[]` starts with `0x40` for full-leading-ones case, showing 64-bit count width.
  - Wrapper call uses explicit casts: `do_mips64r6_DCLO((void *)&b64_pattern[i], (void *)&b64_result[i])`.
- **Dependencies**:
  - `wrappers_mips64r6.h` (`DCLO` wrapper likely pointer-typed, hence `void *` casts).
  - `test_inputs_64.h` uses non-`_se` arrays: `b64_pattern`, `b64_random`.
- **Integration role**: 64-bit counterpart to `CLO`; checks that QEMU differentiates word vs doubleword leading-one operations.
- **Risks**:
  - `void *` casting hides type mismatches at compile time.
  - Same hardcoded-vector coupling and unused metadata locals.
- **Study notes**: Key discriminator vs `CLO` is width (`64` max vs `32`), visible immediately in first expected entry.

### FILE: `sources/virtualization-containers/qemu/tests/tcg/mips/user/isa/mips64r6/bit-count/test_mips64r6_dclz.c`
- **Purpose**: Verifies `DCLZ` (doubleword count leading zeros) for MIPS64R6.
- **Important symbols/config**:
  - Same shared test harness pattern.
  - `b64_expect[]` includes `0x40` for all-zero-style leading-zero case, confirming 64-bit width.
  - Calls `do_mips64r6_DCLZ(b64_pattern + i, b64_result + i)` without `void *` cast.
- **Dependencies**:
  - Shared wrappers/inputs/utils headers.
  - Inputs come from raw 64-bit arrays (`b64_pattern`, `b64_random`), not sign-extended variants.
- **Integration role**: Completes the bit-count matrix (`CLO/CLZ/DCLO/DCLZ`) for MIPS64R6 user-mode TCG validation.
- **Risks**:
  - Drift risk if shared input arrays change.
  - Same unused `isa_ase_name` / `group_name` locals.
  - Inconsistent wrapper call style vs `DCLO` suggests API inconsistency that can confuse maintenance.
- **Study notes**: Compare with `CLZ` to understand ISA width split: `CLZ` expectations top out at `32`, `DCLZ` at `64`.

