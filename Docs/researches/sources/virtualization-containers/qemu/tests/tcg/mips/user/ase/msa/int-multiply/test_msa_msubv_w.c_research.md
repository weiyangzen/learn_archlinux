# Research: sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/int-multiply/test_msa_msubv_w.c

Source group: `group-036946-513017db48bd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `test_msa_maddv_b.c`
- **Purpose:** Golden-vector regression test for MIPS MSA `MADDV.B` (byte lanes) in QEMU TCG user-mode tests.
- **Important symbols/config:** `TEST_COUNT_TOTAL = pattern^2 + 3*random^2`; instruction metadata strings (`"MSA"`, `"Int Multiply"`, `"MADDV.B"`); large `b128_expect` table with 128-bit expected outputs.
- **Execution path:** Resets MSA state (`reset_msa_registers()`), runs 4 loop blocks: pattern/pattern with `do_msa_MADDV_B`, random/random with `do_msa_MADDV_B`, plus alias/variant wrappers `do_msa_MADDV_B__DDT` and `do_msa_MADDV_B__DSD`.
- **Dependencies:** `wrappers_msa.h` (instruction wrappers), `test_inputs_128.h` (`b128_pattern`, `b128_random`, input counts), `test_utils_128.h` (`check_results_128`), libc time/types.
- **Integration role:** One executable in `tests/tcg/mips/.../msa/int-multiply`; pass/fail is returned by `check_results_128` for CI/regression gating.
- **Risks/study notes:** Heavy reliance on hardcoded vectors (good reproducibility, weaker extensibility); byte-lane wraparound behavior is implicitly covered by many nontrivial constants; `gettimeofday` timing is informational, not robust benchmarking.

## `test_msa_maddv_d.c`
- **Purpose:** Functional verification for `MADDV.D` (64-bit lanes).
- **Important symbols/config:** Same harness shape as other MADDV tests; `TEST_COUNT_TOTAL` includes extra `2*random^2` for `__DDT`/`__DSD` phases; `b128_expect` encodes 128-bit results for all cases.
- **Execution path:** Pattern matrix, random matrix, then DDT and DSD variant runs, all indexed into contiguous `b128_result`.
- **Dependencies:** Same trio of internal headers plus `sys/time.h`/`stdint.h`.
- **Integration role:** Complements B/H/W/D coverage so MADDV behavior is validated across element widths.
- **Risks/study notes:** 64-bit lane cases catch different overflow/bit-mixing behavior than narrower lanes; correctness depends on wrapper semantics matching assembler encoding exactly.

## `test_msa_maddv_h.c`
- **Purpose:** Golden test for `MADDV.H` (16-bit lanes).
- **Important symbols/config:** Standard metadata strings and `TEST_COUNT_TOTAL` with 3 random blocks; explicit expected table indexed to loop ordering.
- **Execution path:** Calls `do_msa_MADDV_H`, then `_H__DDT`, `_H__DSD` after baseline pattern/random runs.
- **Dependencies:** Shared MSA wrapper/input/utility headers; fixed test-vector counts from `test_inputs_128.h`.
- **Integration role:** Mid-width lane coverage, useful for catching sign/packing mistakes that may not appear in byte/word/dword cases.
- **Risks/study notes:** Manual expected tables are hard to regenerate/audit; test is deterministic and broad but not exhaustive of all operand patterns.

## `test_msa_maddv_w.c`
- **Purpose:** Verification for `MADDV.W` (32-bit lanes).
- **Important symbols/config:** Same macro formula and harness layout; `instruction_name = "MADDV.W"` controls reporting.
- **Execution path:** Baseline wrapper `do_msa_MADDV_W` plus DDT/DSD alias-sensitive wrappers over random inputs.
- **Dependencies:** Same common MSA test framework headers.
- **Integration role:** Ensures word-lane semantics align with QEMU’s MSA implementation and backend codegen.
- **Risks/study notes:** Good at catching regression deltas in translator/helpers; does not independently validate performance despite collecting elapsed time.

## `test_msa_msubv_b.c`
- **Purpose:** Golden-vector test for `MSUBV.B`.
- **Important symbols/config:** `TEST_COUNT_TOTAL = pattern^2 + 3*random^2`; expected outputs include many `0xff..`/wrapped values characteristic of byte-lane arithmetic.
- **Execution path:** Runs `do_msa_MSUBV_B` baseline plus `__DDT` and `__DSD` variants on random pairs.
- **Dependencies:** Same wrapper/input/result-check infrastructure.
- **Integration role:** Regression guard for subtractive vector multiply instruction family in byte mode.
- **Risks/study notes:** Alias variants likely target destination/source overlap hazards; fixed vectors improve reproducibility but may miss rare corner combinations.

## `test_msa_msubv_d.c`
- **Purpose:** Functional test for `MSUBV.D` (64-bit lanes).
- **Important symbols/config:** Same structured harness and metadata; large dword-oriented expected table.
- **Execution path:** Pattern/random baseline + random DDT + random DSD, stored in one flattened result matrix.
- **Dependencies:** Shared MSA test headers and libc.
- **Integration role:** D-lane coverage for MSUBV to catch width-specific arithmetic/overflow translation bugs.
- **Risks/study notes:** Golden vectors are authoritative but opaque; any wrapper bug can invalidate many cases simultaneously.

## `test_msa_msubv_h.c`
- **Purpose:** Regression test for `MSUBV.H`.
- **Important symbols/config:** Same macro sizing and reporting labels; expected table mapped to deterministic nested-loop index order.
- **Execution path:** Calls `_H`, `_H__DDT`, `_H__DSD` wrappers after reset/timing setup.
- **Dependencies:** `wrappers_msa.h`, `test_inputs_128.h`, `test_utils_128.h`.
- **Integration role:** Halfword-lane member of the MSUBV test quartet.
- **Risks/study notes:** Good signal for lane packing/order issues; still depends on precomputed vectors rather than property-based checks.

## `test_msa_msubv_w.c`
- **Purpose:** Golden test for `MSUBV.W`.
- **Important symbols/config:** Identical scaffold to other MSUBV files with instruction-specific wrapper names and expected vectors.
- **Execution path:** Baseline word-lane run, then DDT/DSD random blocks, final `check_results_128(...)`.
- **Dependencies:** Shared MSA test framework.
- **Integration role:** Word-lane coverage for subtract-multiply operations in TCG MIPS MSA.
- **Risks/study notes:** Detects regressions in arithmetic and register-overlap paths; elapsed-time collection is ancillary and non-monotonic (`gettimeofday`).

## `test_msa_mulv_b.c`
- **Purpose:** Functional test for `MULV.B`.
- **Important symbols/config:** `TEST_COUNT_TOTAL = pattern^2 + random^2` (no DDT/DSD phases here); expected table sized accordingly.
- **Execution path:** Only two nested-loop phases: pattern/pattern and random/random via `do_msa_MULV_B`.
- **Dependencies:** Same common headers; additional copyright lines from RT-RK contributors.
- **Integration role:** Baseline multiply-only byte-lane validation; simpler harness than MADDV/MSUBV files.
- **Risks/study notes:** No explicit alias-variant coverage in this file; relies on fixed inputs for determinism.

## `test_msa_mulv_d.c`
- **Purpose:** Golden-vector verification for `MULV.D`.
- **Important symbols/config:** Same reduced `TEST_COUNT_TOTAL` as other MULV tests; dword expected outputs include high-entropy random-case results.
- **Execution path:** Pattern/random loops using `do_msa_MULV_D`, then result comparison.
- **Dependencies:** Same wrapper/input/utils headers.
- **Integration role:** 64-bit-lane multiply coverage, complementing B/H/W variants.
- **Risks/study notes:** Strong regression detector for arithmetic correctness; lacks extra destination-overlap variants present in MADDV/MSUBV tests.

## `test_msa_mulv_h.c`
- **Purpose:** `MULV.H` correctness test.
- **Important symbols/config:** Standard metadata and 128-bit expected vector table for halfword lane multiplication cases.
- **Execution path:** Two-phase loop structure only (`do_msa_MULV_H` on pattern then random sets).
- **Dependencies:** Shared MSA test support headers and libc timing/types.
- **Integration role:** Halfword-lane multiply coverage in int-multiply suite.
- **Risks/study notes:** Good deterministic breadth; limited to predefined vectors and does not probe dynamic/randomized edge-case generation.

## `test_msa_mulv_w.c`
- **Purpose:** Regression test for `MULV.W`.
- **Important symbols/config:** Same MULV-style `TEST_COUNT_TOTAL` (pattern^2 + random^2), instruction tag `"MULV.W"`, fixed expected output matrix.
- **Execution path:** Runs `do_msa_MULV_W` for all pattern and random combinations, then `check_results_128`.
- **Dependencies:** Same three internal MSA test headers plus `sys/time.h` and `stdint.h`.
- **Integration role:** Word-lane multiply test executable in QEMU MIPS MSA TCG suite.
- **Risks/study notes:** Deterministic and CI-friendly; if input corpus changes in `test_inputs_128.h`, expected tables must be regenerated consistently across all related files.

