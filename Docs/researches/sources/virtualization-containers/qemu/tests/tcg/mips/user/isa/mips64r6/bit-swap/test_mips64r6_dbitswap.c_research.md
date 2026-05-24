# Research: sources/virtualization-containers/qemu/tests/tcg/mips/user/isa/mips64r6/bit-swap/test_mips64r6_dbitswap.c

Source group: `group-036954-5e696fc3abf0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/tests/tcg/mips/user/isa/mips64r6/bit-swap/test_mips64r6_bitswap.c`

**Purpose**  
Validates MIPS64R6 `BITSWAP` behavior in QEMU TCG user-mode tests by comparing computed outputs against a fixed 64-bit expected vector set.

**Important symbols / configuration**  
- `TEST_COUNT_TOTAL`: `PATTERN_INPUTS_64_COUNT + RANDOM_INPUTS_64_COUNT`; drives array sizes and loop bounds.
- `b64_expect[TEST_COUNT_TOTAL]`: golden outputs for all pattern and random inputs.
- `do_mips64r6_BITSWAP(...)`: instruction wrapper under test.
- `check_results_64(...)`: result validator/reporter.
- `instruction_name = "BITSWAP"`: ties this test to reporting identity.
- `isa_ase_name` and `group_name` are defined but unused in this file (likely template consistency).

**Dependencies**  
- `wrappers_mips64r6.h`: instruction invocation helpers.
- `test_inputs_64.h`: provides `b64_pattern`, `b64_random`, and input counts.
- `test_utils_64.h`: provides `check_results_64`.
- `sys/time.h`: timing via `gettimeofday`.

**Integration role**  
Acts as one leaf test binary in the MIPS64R6 bit-manipulation test suite; feeds pass/fail plus elapsed time to the common test utility path used by TCG regression runs.

**Risks / limitations**  
- Correctness is only as strong as `b64_expect`; if expectations were generated incorrectly, test can encode wrong behavior.
- Mixed patterned/random vectors are static here; no runtime randomization or property-based checking.
- Unused locals (`isa_ase_name`, `group_name`) may trigger warnings under stricter build flags.
- `gettimeofday` timing is non-monotonic and informational, not robust benchmarking.

**Study notes**  
- The expected outputs show 32-bit-style transformed payloads with sign-extended upper 32 bits in many cases, helpful for inferring `BITSWAP` width semantics versus `DBITSWAP`.
- Loop split (`i < PATTERN_INPUTS_64_COUNT`) is the key control path shared across many TCG instruction tests.

---

### `sources/virtualization-containers/qemu/tests/tcg/mips/user/isa/mips64r6/bit-swap/test_mips64r6_dbitswap.c`

**Purpose**  
Validates MIPS64R6 `DBITSWAP` instruction semantics over 64-bit inputs using fixed golden outputs.

**Important symbols / configuration**  
- `TEST_COUNT_TOTAL`: same combined pattern/random count model.
- `b64_expect[TEST_COUNT_TOTAL]`: golden 64-bit swapped results for `DBITSWAP`.
- `do_mips64r6_DBITSWAP(...)`: wrapper for the instruction under test.
- `check_results_64(...)`: centralized assertion/reporting function.
- `instruction_name = "DBITSWAP"`: used for test identification in output.
- `isa_ase_name` and `group_name`: present but unused in file scope.

**Dependencies**  
- Same shared harness headers as the `BITSWAP` test:
- `wrappers_mips64r6.h`
- `test_inputs_64.h`
- `test_utils_64.h`
- `sys/time.h` for elapsed-time capture.

**Integration role**  
Companion test to `BITSWAP`; specifically covers doubleword bit-swap semantics and helps prevent regressions in MIPS64R6 TCG translation/execution for 64-bit bit-manip ops.

**Risks / limitations**  
- Static expected table is a single source of truth and a single point of silent error.
- No boundary-focused decomposition in code comments, so maintainers must infer vector intent from constants.
- Unused variables may matter under warning-as-error policies.
- Timing values are coarse and not suitable for performance claims.

**Study notes**  
- Compared with `BITSWAP`, outputs preserve fully transformed 64-bit structure, useful for distinguishing word vs doubleword swap behavior.
- File structure is nearly identical to the `BITSWAP` test; only wrapper and expectation table differ, indicating a reusable per-instruction test template pattern in this suite.

