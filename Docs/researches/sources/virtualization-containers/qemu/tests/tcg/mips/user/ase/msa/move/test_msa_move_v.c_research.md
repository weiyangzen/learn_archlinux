# Research: sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/move/test_msa_move_v.c

Source group: `group-036950-16f55eaeb46a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/move/test_msa_move_v.c`

### Purpose
Validates MIPS MSA `MOVE.V` behavior in QEMU TCG user-mode tests by running fixed 128-bit vector inputs and comparing produced vectors against precomputed expected outputs.

### Important symbols / configuration
- `TEST_COUNT_TOTAL`: `PATTERN_INPUTS_COUNT + RANDOM_INPUTS_COUNT`; drives loop bounds and result array sizing.
- Metadata strings:
  - `isa_ase_name = "MSA"`
  - `group_name = "Move"`
  - `instruction_name = "MOVE.V"`
  Used in result reporting.
- `b128_result[TEST_COUNT_TOTAL][2]`: actual outputs (128-bit as two `uint64_t` words).
- `b128_expect[TEST_COUNT_TOTAL][2]`: golden outputs for all pattern + random cases.
- `reset_msa_registers()`: initializes vector state before execution.
- `do_msa_MOVE_V(...)`: wrapper invoking the instruction-under-test.
- `check_results_128(...)`: compares actual vs expected and returns test status.
- `gettimeofday(...)` + `elapsed_time`: benchmark-style timing included in report.

### Dependencies
- Standard headers: `<sys/time.h>`, `<stdint.h>`.
- Test framework headers:
  - `wrappers_msa.h` (instruction wrappers / register reset)
  - `test_inputs_128.h` (input vectors, pattern/random counts)
  - `test_utils_128.h` (result checking/reporting)

### Integration role
Part of QEMU’s MIPS MSA TCG validation suite (`tests/tcg/.../msa/...`). It provides instruction-level conformance coverage for `MOVE.V` using shared harness conventions (common input tables, wrapper calls, and unified checker).

### Risks / limitations
- Expected vectors are hardcoded; updating generators or lane conventions can silently desync this file unless regenerated carefully.
- Coverage is data-driven but finite; no property-based or edge-condition generation beyond provided pattern/random tables.
- Timing via `gettimeofday` is environment-dependent and not suitable for strict performance assertions (used here for reporting only).

### Study notes
- The test structure is a template reused across MSA instruction tests: reset state → run all vectors → compute elapsed time → call `check_results_128`.
- Understanding `do_msa_MOVE_V` macro/function definition in `wrappers_msa.h` is key to confirming operand/result lane ordering.
- Input provenance (`b128_pattern`, `b128_random`) lives in `test_inputs_128.h`; reviewing those helps interpret why specific expected bit patterns appear.

