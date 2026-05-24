# Research: sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/bit-count/test_msa_nloc_b.c

Source group: `group-036934-f68f7c636f51`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `test_msa_nloc_b.c`
- **Purpose:** Validates MSA `NLOC.B` (byte lanes), i.e., per-byte leading-one count behavior across pattern + random 128-bit vectors.
- **Important symbols/config:** `TEST_COUNT_TOTAL`, `b128_expect[...][2]`, `do_msa_NLOC_B(...)`, metadata strings (`"MSA"`, `"Bit Count"`, `"NLOC.B"`).
- **Dependencies:** `wrappers_msa.h` (instruction wrapper), `test_inputs_128.h` (`b128_pattern`, `b128_random`, count macros), `test_utils_128.h` (`check_results_128`, register reset helper).
- **Integration role:** Standalone TCG test binary in QEMU MIPS MSA suite; feeds fixed vectors and compares exact lane results.
- **Risks:** Hardcoded expected table is brittle; lane ordering mistakes (64-bit halves vs byte lanes) can cause false failures; relies on external wrapper correctness.
- **Study notes:** Execution path is: reset regs → timed loop over pattern/random inputs → `check_results_128`. Expected values show byte-granular leading-one counts in range `0..8`.

### `test_msa_nloc_d.c`
- **Purpose:** Tests `NLOC.D` on 64-bit lanes (2 lanes in 128-bit vector), checking leading-one count semantics.
- **Important symbols/config:** `do_msa_NLOC_D(...)`, expected counts up to `0x40` (64), same harness constants/metadata.
- **Dependencies:** Same shared MSA test harness headers as above.
- **Integration role:** D-lane variant of the NLOC family, complementing B/H/W coverage.
- **Risks:** 64-bit lane interpretation and lane order are easy to misread from packed `uint64_t[2]`; wrapper mismatch would invalidate results.
- **Study notes:** Pattern block includes canonical values (all ones, all zeros, transitions), then random vectors for broader emulator validation.

### `test_msa_nloc_h.c`
- **Purpose:** Verifies `NLOC.H` (16-bit lanes) leading-one counts.
- **Important symbols/config:** `do_msa_NLOC_H(...)`, expected lane counts up to `0x10` (16 bits per halfword).
- **Dependencies:** Same three shared headers and timing/check pipeline.
- **Integration role:** Mid-width NLOC coverage between byte and word/dword tests.
- **Risks:** Dense expected table makes manual maintenance error-prone; halfword packing/endian interpretation can confuse debugging.
- **Study notes:** Structure is identical to sibling tests, enabling easy cross-file comparison for lane-width-specific behavior.

### `test_msa_nloc_w.c`
- **Purpose:** Tests `NLOC.W` for 32-bit lane leading-one counts.
- **Important symbols/config:** `do_msa_NLOC_W(...)`, expected counts up to `0x20` (32).
- **Dependencies:** Same MSA wrapper/input/util modules.
- **Integration role:** Word-lane member of NLOC regression set; helps catch width-specific decode/execute bugs in TCG.
- **Risks:** If test input corpus changes (`PATTERN_INPUTS_COUNT`/`RANDOM_INPUTS_COUNT`), table size assumptions must stay synchronized.
- **Study notes:** Uses deterministic expected outputs and one pass/fail comparator (`check_results_128`), no tolerance-based logic.

### `test_msa_nlzc_b.c`
- **Purpose:** Validates `NLZC.B` (byte leading-zero count).
- **Important symbols/config:** `do_msa_NLZC_B(...)`, expected byte counts in `0..8`.
- **Dependencies:** Same shared MSA test harness.
- **Integration role:** Byte-lane NLZC validation; pairs conceptually with `NLOC.B`.
- **Risks:** Similarity with `NLOC.B` can hide copy/paste mistakes; only catches cases represented by provided vector corpus.
- **Study notes:** Pattern results reflect leading-zero semantics (e.g., all-zero byte gives 8, all-one byte gives 0).

### `test_msa_nlzc_d.c`
- **Purpose:** Checks `NLZC.D` on 64-bit lanes.
- **Important symbols/config:** `do_msa_NLZC_D(...)`, expected values up to `0x40`.
- **Dependencies:** Same wrappers/input utilities and timing.
- **Integration role:** D-lane NLZC member in bit-count instruction regression.
- **Risks:** Bit-end interpretation errors are hard to diagnose from packed hex constants alone.
- **Study notes:** Same run pattern as all files; test labels are passed into `check_results_128` for reporting consistency.

### `test_msa_nlzc_h.c`
- **Purpose:** Verifies `NLZC.H` (16-bit leading-zero counts).
- **Important symbols/config:** `do_msa_NLZC_H(...)`, expected halfword counts up to `0x10`.
- **Dependencies:** Shared MSA test headers.
- **Integration role:** Halfword NLZC coverage; helps ensure width-dependent execution is correct.
- **Risks:** Manual expected tables are long and repetitive, increasing risk of transcription errors.
- **Study notes:** Same harness abstraction keeps per-instruction tests uniform; only wrapper call and expectation table differ.

### `test_msa_nlzc_w.c`
- **Purpose:** Tests `NLZC.W` (32-bit lanes).
- **Important symbols/config:** `do_msa_NLZC_W(...)`, expected counts up to `0x20`.
- **Dependencies:** Same MSA wrapper/input/check utility stack.
- **Integration role:** Completes NLZC width matrix (B/H/W/D).
- **Risks:** Potential hidden coupling to input vector ordering; any change in source vectors requires regenerating expected data.
- **Study notes:** Uses elapsed-time capture for benchmark/report context, but correctness is exact-value comparison.

### `test_msa_pcnt_b.c`
- **Purpose:** Validates `PCNT.B` (population count per byte).
- **Important symbols/config:** `do_msa_PCNT_B(...)`, expected per-byte popcounts `0..8`.
- **Dependencies:** Same shared MSA test infrastructure.
- **Integration role:** Byte-lane popcount regression for MSA bit-count group.
- **Risks:** Popcount values in packed hex are difficult to audit manually; failures may be from wrapper, emulator, or expectations.
- **Study notes:** Pattern vectors exercise structured bit distributions; random vectors increase behavioral coverage.

### `test_msa_pcnt_d.c`
- **Purpose:** Tests `PCNT.D` popcount on 64-bit lanes.
- **Important symbols/config:** `do_msa_PCNT_D(...)`, expected counts up to `0x40`.
- **Dependencies:** Same includes and utility flow.
- **Integration role:** 64-bit popcount verification in MSA TCG user tests.
- **Risks:** If host/compiler behavior around vector wrapper asm changes, this test will surface mismatches but not root cause.
- **Study notes:** Expected values cluster around ~32 for random data, matching intuition for 64-bit random popcount distribution.

### `test_msa_pcnt_h.c`
- **Purpose:** Verifies `PCNT.H` (16-bit popcount).
- **Important symbols/config:** `do_msa_PCNT_H(...)`, expected halfword popcounts `0..16`.
- **Dependencies:** Same MSA wrapper + shared input/check headers.
- **Integration role:** Halfword-width popcount coverage.
- **Risks:** Dense table and similar sibling files increase copy/edit error risk during maintenance.
- **Study notes:** Same strict deterministic comparator path; no per-lane masking or tolerance.

### `test_msa_pcnt_w.c`
- **Purpose:** Tests `PCNT.W` popcount on 32-bit lanes.
- **Important symbols/config:** `do_msa_PCNT_W(...)`, expected word popcounts `0..32`.
- **Dependencies:** Same standard test harness headers and helpers.
- **Integration role:** Final width variant completing PCNT B/H/W/D suite.
- **Risks:** Entire test’s trust depends on external input arrays and wrapper correctness; local file has no independent oracle logic.
- **Study notes:** All files in this group share one reusable pattern: fixed metadata + expected table + loop over pattern/random inputs + `check_results_128` result return.

