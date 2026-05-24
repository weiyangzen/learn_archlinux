# Research: sources/virtualization-containers/qemu/tests/tcg/mips/user/isa/mips64r6/logic/test_mips64r6_nor.c

Source group: `group-036957-43013fad0443`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/tests/tcg/mips/user/isa/mips64r6/logic/test_mips64r6_and.c`
- **Purpose**: TCG user-mode ISA test for MIPS64R6 `AND`, validating wrapper-executed instruction results against a fixed 64-bit oracle array across pattern and random input grids.
- **Important symbols/config**: `TEST_COUNT_TOTAL`, `PATTERN_INPUTS_64_SHORT_COUNT`, `RANDOM_INPUTS_64_SHORT_COUNT`, `b64_pattern`, `b64_random`, `do_mips64r6_AND`, `check_results_64`; timing via `gettimeofday`.
- **Dependencies**: `wrappers_mips64r6.h` (instruction wrapper), `test_inputs_64.h` (input vectors/counts), `test_utils_64.h` (result checker/reporting), libc time/stdint headers.
- **Integration role**: One leaf test binary in QEMU’s MIPS64R6 logic test matrix; returns checker status for harness pass/fail aggregation.
- **Risks**: `isa_ase_name` and `group_name` are defined but unused; oracle maintenance is manual and error-prone; correctness depends on count macro consistency between `*_COUNT` and `*_SHORT_COUNT` square-based indexing.
- **Study notes**: Execution layout is deterministic: first pattern×pattern block, then random×random block with offset indexing; elapsed time is measured but only passed to checker.

### `sources/virtualization-containers/qemu/tests/tcg/mips/user/isa/mips64r6/logic/test_mips64r6_nor.c`
- **Purpose**: Same harness shape as above, targeting MIPS64R6 `NOR` through `do_mips64r6_NOR`.
- **Important symbols/config**: Same loop/indexing structure and `TEST_COUNT_TOTAL`; instruction identity driven by `instruction_name = "NOR"` and wrapper call.
- **Dependencies**: Same three local test headers and libc headers.
- **Integration role**: Parallel logic-op conformance test, expected to isolate `NOR` behavior under TCG/user emulation.
- **Risks**: `b64_expect` appears byte-for-byte identical to the `AND` test despite different opcode semantics, strongly suggesting copied oracle data or another fixture issue; likely to cause false failures or mask issues depending on harness behavior.
- **Study notes**: Good candidate for cross-check against generated/reference truth table, since `NOR` should not generally match `AND` outputs on shared inputs.

### `sources/virtualization-containers/qemu/tests/tcg/mips/user/isa/mips64r6/logic/test_mips64r6_or.c`
- **Purpose**: MIPS64R6 `OR` instruction validation using the same two-phase input sweep and fixed expected outputs.
- **Important symbols/config**: `do_mips64r6_OR`, `instruction_name = "OR"`, `check_results_64(...)`; same macro-driven sizing/indexing.
- **Dependencies**: Same wrapper/input/util headers; relies on shared test framework conventions.
- **Integration role**: Part of logic instruction regression coverage for MIPS64R6 in TCG tests.
- **Risks**: Expected vector is again identical to other logic-op files shown; this is implausible across `AND/OR/NOR/XOR` and indicates likely oracle duplication debt.
- **Study notes**: Because harness structure is standardized, substantive validation quality is dominated by correctness of `b64_expect`.

### `sources/virtualization-containers/qemu/tests/tcg/mips/user/isa/mips64r6/logic/test_mips64r6_xor.c`
- **Purpose**: Tests MIPS64R6 `XOR` via wrapper execution over shared pattern/random 64-bit operand sets.
- **Important symbols/config**: `do_mips64r6_XOR`, identical `TEST_COUNT_TOTAL` definition and block-offset indexing, time measurement around full test loop.
- **Dependencies**: Same as sibling files (`wrappers_mips64r6.h`, `test_inputs_64.h`, `test_utils_64.h`).
- **Integration role**: Completes the basic 64-bit logic-op test quartet in this directory (`AND/NOR/OR/XOR`).
- **Risks**: Shares the same expected array content as other three files in this work item, which is a high-risk signal of copy/paste oracle reuse; unused metadata variables persist.
- **Study notes**: If investigating failures, verify wrapper implementations first, then regenerate per-op expected vectors from a trusted software model to de-duplicate manual constants.

