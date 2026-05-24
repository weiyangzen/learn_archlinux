# Research: sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/int-average/test_msa_aver_u_h.c

Source group: `group-036940-d310690286b7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `test_msa_ave_s_b.c`
- **Purpose:** Validates MIPS MSA `AVE_S.B` (signed byte average, non-rounding variant) in TCG user-mode tests.
- **Key symbols/config:** `TEST_COUNT_TOTAL`; `instruction_name="AVE_S.B"`; calls `do_msa_AVE_S_B`; compares `b128_result` vs hardcoded `b128_expect`.
- **Dependencies:** `wrappers_msa.h` (instruction wrapper), `test_inputs_128.h` (`b128_pattern`, `b128_random`, input counts), `test_utils_128.h` (`check_results_128`, reset helpers).
- **Integration role:** One leaf test binary in `int-average` suite; same harness shape as sibling AVE/AVER tests.
- **Risks:** Golden vectors are opaque/manual; no mixed `pattern x random` coverage (only pattern² + random²); relies on wrapper correctness for true ISA behavior.
- **Study notes:** Early vectors (`0xff..` with `0x00..` => `0xff..`) reflect signed non-rounding behavior (toward lower value on odd sums).

### `test_msa_ave_s_d.c`
- **Purpose:** Tests `AVE_S.D` (signed 64-bit lane average).
- **Key symbols/config:** `instruction_name="AVE_S.D"`; `do_msa_AVE_S_D`; 128-bit vectors represented as two `uint64_t`.
- **Dependencies:** Same shared MSA wrapper/input/check framework.
- **Integration role:** Width-specific signed AVE coverage for D-lanes.
- **Risks:** Hardcoded expected table is large and hard to audit; potential endianness confusion when reading lane halves.
- **Study notes:** First odd-case pair gives `0x7fff..`/`0xffff..` style floor behavior consistent with AVE (not AVER).

### `test_msa_ave_s_h.c`
- **Purpose:** Verifies `AVE_S.H` (signed 16-bit lane average).
- **Key symbols/config:** `instruction_name="AVE_S.H"`; wrapper `do_msa_AVE_S_H`; `TEST_COUNT_TOTAL` macro cross-products.
- **Dependencies:** Same three include headers; `gettimeofday` for elapsed ms.
- **Integration role:** Signed AVE halfword variant in same regression family.
- **Risks:** Timing captured but not used for pass/fail, so performance regressions are not enforced.
- **Study notes:** Expected vectors show per-lane signed averaging with truncation behavior on odd sums.

### `test_msa_ave_s_w.c`
- **Purpose:** Verifies `AVE_S.W` (signed 32-bit lane average).
- **Key symbols/config:** `instruction_name="AVE_S.W"`; wrapper `do_msa_AVE_S_W`.
- **Dependencies:** Shared test harness and input datasets.
- **Integration role:** Completes signed AVE width matrix (B/H/W/D).
- **Risks:** No direct property checks (commutativity/idempotence); only fixed vector oracle comparison.
- **Study notes:** Useful as reference to compare signed W-lane AVE vs AVER rounding deltas.

### `test_msa_ave_u_b.c`
- **Purpose:** Tests `AVE_U.B` (unsigned byte average, truncating).
- **Key symbols/config:** `instruction_name="AVE_U.B"`; `do_msa_AVE_U_B`; expected includes `0x7f..` for `0xff`/`0x00`.
- **Dependencies:** Shared MSA wrapper/input/check headers.
- **Integration role:** Unsigned AVE byte coverage.
- **Risks:** Inputs are finite static sets; may miss pathological carry/borrow patterns across all bytes.
- **Study notes:** `0xff + 0x00 -> 0x7f` distinguishes AVE_U from AVER_U.

### `test_msa_ave_u_d.c`
- **Purpose:** Validates `AVE_U.D` (unsigned 64-bit average, non-rounding).
- **Key symbols/config:** `instruction_name="AVE_U.D"`; `do_msa_AVE_U_D`.
- **Dependencies:** Same framework.
- **Integration role:** D-lane unsigned AVE test.
- **Risks:** Lane-boundary interpretation can be misread due to packed 128-bit storage in `[2]` words.
- **Study notes:** `0xffff..` with `0x0` yielding `0x7fff..` confirms truncating unsigned average.

### `test_msa_ave_u_h.c`
- **Purpose:** Tests `AVE_U.H` for unsigned halfword lanes.
- **Key symbols/config:** `instruction_name="AVE_U.H"`; wrapper `do_msa_AVE_U_H`.
- **Dependencies:** Common wrappers, input vectors, checker.
- **Integration role:** Mid-width unsigned AVE coverage.
- **Risks:** No randomized seed variability; “random” vectors are fixed fixtures.
- **Study notes:** Compare with `AVER_U.H` to isolate +1 rounding effect on odd lane sums.

### `test_msa_ave_u_w.c`
- **Purpose:** Verifies `AVE_U.W` behavior on 32-bit unsigned lanes.
- **Key symbols/config:** `instruction_name="AVE_U.W"`; wrapper `do_msa_AVE_U_W`.
- **Dependencies:** Shared include stack and utility functions.
- **Integration role:** Completes unsigned AVE B/H/W/D matrix.
- **Risks:** Oracle drift risk if wrappers or input fixtures change without regenerating expectations.
- **Study notes:** Contains many near-boundary constants (`0x7fffffff`, `0x91111110`) useful for signed/unsigned contrast.

### `test_msa_aver_s_b.c`
- **Purpose:** Validates `AVER_S.B` (signed byte average with rounding).
- **Key symbols/config:** `instruction_name="AVER_S.B"`; wrapper `do_msa_AVER_S_B`; expected has `0x00..` for `0xff`/`0x00`.
- **Dependencies:** Same wrappers/input/check infra.
- **Integration role:** Signed rounded-average byte regression.
- **Risks:** Semantics encoded only in static vectors; no inline formula documenting expected rule.
- **Study notes:** This file is the clearest paired contrast with `AVE_S.B` (rounded vs truncating odd sums).

### `test_msa_aver_s_d.c`
- **Purpose:** Tests `AVER_S.D` for signed 64-bit lanes.
- **Key symbols/config:** `instruction_name="AVER_S.D"`; `do_msa_AVER_S_D`.
- **Dependencies:** Shared harness.
- **Integration role:** D-lane signed rounded average test.
- **Risks:** Large expectation matrix increases maintenance burden and review difficulty.
- **Study notes:** Odd-sum cases increment relative to `AVE_S.D`, showing rounding-up behavior.

### `test_msa_aver_s_h.c`
- **Purpose:** Verifies `AVER_S.H` signed halfword rounded averaging.
- **Key symbols/config:** `instruction_name="AVER_S.H"`; wrapper `do_msa_AVER_S_H`.
- **Dependencies:** Common MSA test headers.
- **Integration role:** Halfword member of signed AVER set.
- **Risks:** Coverage still pairwise over fixed corpus; not exhaustive over all 16-bit patterns.
- **Study notes:** Good artifact for lane-granularity checks because halfword lane effects are visually traceable in hex patterns.

### `test_msa_aver_s_w.c`
- **Purpose:** Tests `AVER_S.W` (signed word rounded average).
- **Key symbols/config:** `instruction_name="AVER_S.W"`; wrapper `do_msa_AVER_S_W`.
- **Dependencies:** Same shared framework.
- **Integration role:** Signed AVER W-lane coverage in regression suite.
- **Risks:** No differential assertion against AVE counterpart; comparison is implicit/manual.
- **Study notes:** Expected values frequently differ by `+1` lane from AVE on odd sums.

### `test_msa_aver_u_b.c`
- **Purpose:** Validates `AVER_U.B` (unsigned byte rounded average).
- **Key symbols/config:** `instruction_name="AVER_U.B"`; `do_msa_AVER_U_B`; expected includes `0x80..` for `0xff`/`0x00`.
- **Dependencies:** Same wrappers/input/checker.
- **Integration role:** Unsigned rounded average byte test.
- **Risks:** Hardcoded vectors may hide systemic bug if generated by same flawed model as implementation.
- **Study notes:** Direct AVE_U vs AVER_U discriminator: `0x7f` vs `0x80` in odd midpoint cases.

### `test_msa_aver_u_d.c`
- **Purpose:** Tests `AVER_U.D` (unsigned 64-bit rounded average).
- **Key symbols/config:** `instruction_name="AVER_U.D"`; wrapper `do_msa_AVER_U_D`.
- **Dependencies:** Common test infrastructure.
- **Integration role:** D-lane unsigned rounded average coverage.
- **Risks:** Numeric intent not commented; understanding depends on ISA knowledge plus expected table inspection.
- **Study notes:** `0xffff..` + `0x0` => `0x8000..` confirms round-up midpoint behavior.

### `test_msa_aver_u_h.c`
- **Purpose:** Verifies `AVER_U.H` for unsigned 16-bit lanes with rounding.
- **Key symbols/config:** `instruction_name="AVER_U.H"`; `do_msa_AVER_U_H`.
- **Dependencies:** Same includes and utilities.
- **Integration role:** Halfword member of unsigned AVER suite.
- **Risks:** Only deterministic fixtures; no fuzzing/property-based expansion.
- **Study notes:** Expected patterns (`0x8000...`) make midpoint rounding explicit at halfword granularity.

### `test_msa_aver_u_w.c`
- **Purpose:** Tests `AVER_U.W` (unsigned 32-bit rounded average).
- **Key symbols/config:** `instruction_name="AVER_U.W"`; wrapper `do_msa_AVER_U_W`; shared `TEST_COUNT_TOTAL` loop structure.
- **Dependencies:** `wrappers_msa.h`, `test_inputs_128.h`, `test_utils_128.h`.
- **Integration role:** Completes rounded unsigned width matrix and overall `int-average` family.
- **Risks:** Repeated boilerplate across 16 files can allow copy/paste mistakes to persist unnoticed.
- **Study notes:** This file plus `AVE_U.W` is a strong pair for validating exact rounding bit behavior on odd 32-bit sums.

