# Research: sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/fixed-multiply/test_msa_msubr_q_h.c

Source group: `group-036937-582aae25a804`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `test_msa_madd_q_h.c`
- **Purpose:** Golden-vector test for MSA `MADD_Q.H` (fixed-point multiply-add on halfword lanes) in QEMU TCG MIPS user-mode tests.
- **Important symbols/config:** `TEST_COUNT_TOTAL = pattern^2 + 3*random^2`; metadata strings (`"MSA"`, `"Fixed Multiply"`, `"MADD_Q.H"`); large `b128_expect` oracle table.
- **Dependencies:** `wrappers_msa.h` (`do_msa_MADD_Q_H`, `__DDT`, `__DSD`, `reset_msa_registers`), `test_inputs_128.h` (`b128_pattern`, `b128_random`, counts), `test_utils_128.h` (`check_results_128`).
- **Integration role:** Exercises base op plus two destination-overlap forms (`__DDT`, `__DSD`) and reports via shared 128-bit result checker.
- **Risks:** Static expected vectors are fragile to spec/rounding interpretation changes; no local ISA capability guard (assumes harness/runtime handles MSA availability).
- **Study notes:** Loop indexing partitions result buffer into 4 contiguous regions (pattern, random, DDT, DSD), which is the canonical layout for these fixed-multiply add/sub tests.

### `test_msa_madd_q_w.c`
- **Purpose:** Same harness pattern as above, for `MADD_Q.W` (word-lane variant).
- **Important symbols/config:** Same `TEST_COUNT_TOTAL` structure with 3 random passes; oracle values reflect 32-bit lane semantics.
- **Dependencies:** `do_msa_MADD_Q_W`, `do_msa_MADD_Q_W__DDT`, `do_msa_MADD_Q_W__DSD`, shared input/check utilities.
- **Integration role:** Validates QEMU’s lane-width-specific implementation differences between `.H` and `.W` for multiply-add.
- **Risks:** High copy-paste similarity with neighboring tests can hide wrong wrapper calls; correctness depends entirely on precomputed table quality.
- **Study notes:** Compare entries around saturation-looking values (`0x7fffffff...`) with `.H` file to understand width-dependent clipping/rounding behavior.

### `test_msa_maddr_q_h.c`
- **Purpose:** Tests `MADDR_Q.H` (rounded multiply-add variant).
- **Important symbols/config:** Same 4-block execution pattern; instruction label `"MADDR_Q.H"`; expected table includes many +1 deltas vs non-rounded variants.
- **Dependencies:** `do_msa_MADDR_Q_H` plus `__DDT`/`__DSD`; shared 128-bit fixtures/checker.
- **Integration role:** Confirms rounding-path behavior and aliasing variants, not just arithmetic core.
- **Risks:** Rounding-edge cases are easy to regress and hard to eyeball in hex oracle blobs.
- **Study notes:** Diffing `MADD_Q.H` vs `MADDR_Q.H` expected tables is useful to isolate rounding contribution.

### `test_msa_maddr_q_w.c`
- **Purpose:** Word-lane rounded multiply-add test for `MADDR_Q.W`.
- **Important symbols/config:** `TEST_COUNT_TOTAL` includes base random + DDT + DSD; instruction metadata string drives reporting.
- **Dependencies:** `do_msa_MADDR_Q_W` family, shared test vectors/checker.
- **Integration role:** Coverage for `.W` rounded behavior plus destination/register overlap code paths in translator/executor.
- **Risks:** Dense hardcoded expectations make review difficult; potential silent drift if wrappers/spec change without regenerating vectors.
- **Study notes:** Structural template matches all `MADDR` files; only wrapper names and expected table differ.

### `test_msa_msub_q_h.c`
- **Purpose:** Golden test for `MSUB_Q.H` (multiply-subtract on halfword lanes).
- **Important symbols/config:** Same 3 random-pass formula and result partitioning; instruction name `"MSUB_Q.H"`.
- **Dependencies:** `do_msa_MSUB_Q_H`, `__DDT`, `__DSD`; shared pattern/random inputs and `check_results_128`.
- **Integration role:** Verifies subtraction direction/sign handling, including overlap variants.
- **Risks:** Signedness/subtraction-order bugs can be masked unless vectors intentionally stress mixed-sign lanes.
- **Study notes:** Early table region is dominated by decrement-style patterns (`fffd`, `fffc`, etc.), useful for sanity-checking subtract direction.

### `test_msa_msub_q_w.c`
- **Purpose:** Word-lane counterpart for `MSUB_Q.W`.
- **Important symbols/config:** Same execution scaffold as other add/sub tests; expected table contains many `0x80000000`-adjacent stress cases.
- **Dependencies:** `do_msa_MSUB_Q_W` + overlap variants; common headers.
- **Integration role:** Ensures `.W` subtraction path matches MSA spec in normal and aliasing forms.
- **Risks:** Width-specific overflow/saturation behavior is subtle; table maintenance burden is high.
- **Study notes:** Mid/late random vectors appear targeted at extreme-value behavior, good anchor points when debugging translator arithmetic.

### `test_msa_msubr_q_h.c`
- **Purpose:** Tests `MSUBR_Q.H` (rounded multiply-subtract).
- **Important symbols/config:** Instruction metadata set to `"MSUBR_Q.H"`; includes base/random/DDT/DSD execution pattern.
- **Dependencies:** `do_msa_MSUBR_Q_H`, `__DDT`, `__DSD`; shared inputs/checker/time measurement.
- **Integration role:** Adds rounding-plus-subtraction coverage for halfword lanes, including destination overlap cases.
- **Risks:** Similar naming among `MSUB`, `MSUBR`, `MADDR` increases chance of wrapper mix-ups.
- **Study notes:** Compare with `MSUB_Q.H` to identify rounding effect; compare with `MADDR_Q.H` to confirm subtraction-vs-add distinction.

### `test_msa_msubr_q_w.c`
- **Purpose:** Intended to test `MSUBR_Q.W`, but implementation does not match intent.
- **Important symbols/config:** `instruction_name` is `"MSUBR_Q.W"` and expected table mirrors `MADDR_Q.W`-style outputs.
- **Dependencies:** **Calls `do_msa_MADDR_Q_W`, `do_msa_MADDR_Q_W__DDT`, `do_msa_MADDR_Q_W__DSD`**, not `MSUBR` wrappers.
- **Integration role:** Currently acts like mislabeled duplicate of `MADDR_Q.W` path rather than `MSUBR_Q.W`.
- **Risks:** High-confidence copy/paste defect: false coverage for `MSUBR_Q.W` and redundant coverage for `MADDR_Q.W`; could let real `MSUBR_Q.W` regressions ship unnoticed.
- **Study notes:** First follow-up should be verifying intended wrapper symbols and regenerating `b128_expect` for true `MSUBR_Q.W`.

### `test_msa_mul_q_h.c`
- **Purpose:** Tests `MUL_Q.H` (fixed multiply) without add/sub accumulation variants.
- **Important symbols/config:** `TEST_COUNT_TOTAL = pattern^2 + random^2` (no DDT/DSD passes); instruction label `"MUL_Q.H"`.
- **Dependencies:** `do_msa_MUL_Q_H`, shared input arrays and `check_results_128`.
- **Integration role:** Baseline multiply correctness test; simpler than add/sub families and useful as arithmetic primitive check.
- **Risks:** Lacks overlap-variant coverage in this file; relies on other tests for register aliasing stress.
- **Study notes:** Random section is smaller and easier to reason about; good starting point when isolating fixed-multiply core issues.

### `test_msa_mul_q_w.c`
- **Purpose:** Word-lane multiply test for `MUL_Q.W`.
- **Important symbols/config:** Same reduced test-count formula as `.H`; `.W`-specific expected table.
- **Dependencies:** `do_msa_MUL_Q_W`, shared test framework headers.
- **Integration role:** Confirms 32-bit lane multiply behavior and edge handling independent of add/sub/round paths.
- **Risks:** Oracle-heavy design still prone to unnoticed data-entry mistakes.
- **Study notes:** Compare random block with `MUL_Q.H` to see lane-width effect clearly while control flow remains identical.

### `test_msa_mulr_q_h.c`
- **Purpose:** Tests `MULR_Q.H` (rounded fixed multiply, halfword lanes).
- **Important symbols/config:** Reduced `TEST_COUNT_TOTAL` (pattern^2 + random^2); instruction metadata `"MULR_Q.H"`.
- **Dependencies:** `do_msa_MULR_Q_H`, standard input/check utilities.
- **Integration role:** Verifies rounding behavior for pure multiply operation.
- **Risks:** Because control flow is identical to `MUL_Q.H`, subtle wrapper-name mistakes are plausible in maintenance.
- **Study notes:** Expected values often differ by 1 from `MUL_Q.H`; pairwise diff is a practical validation technique.

### `test_msa_mulr_q_w.c`
- **Purpose:** Word-lane rounded multiply test for `MULR_Q.W`.
- **Important symbols/config:** Same two-pass (pattern/random) structure and shared timing/check call.
- **Dependencies:** `do_msa_MULR_Q_W`, `b128_pattern`/`b128_random`, `check_results_128`.
- **Integration role:** Completes `.W` coverage for rounded multiply primitive in fixed-multiply group.
- **Risks:** No explicit runtime skip for non-MSA environments in-file; assumes external harness behavior.
- **Study notes:** Close structural parity with `MUL_Q_W` and `MULR_Q_H` makes it useful for automated consistency checks across instruction families.

