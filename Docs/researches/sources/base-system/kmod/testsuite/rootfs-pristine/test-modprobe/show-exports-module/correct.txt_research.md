# Research: sources/base-system/kmod/testsuite/rootfs-pristine/test-modprobe/show-exports-module/correct.txt

Source group: `group-003573-74577d0e84b9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/kmod/testsuite/rootfs-pristine/test-modprobe/show-exports-module/correct.txt`

- **Purpose**: Golden/expected-output pattern file for the `kmod` testsuite case `test-modprobe/show-exports-module`.
- **What it asserts**: Output must contain one exported symbol line matching:
  - `0x[0-9a-fA-F]+	printB`
- **Important symbols/configuration**:
  - `printB`: expected exported symbol name.
  - `0x[0-9a-fA-F]+`: regex for a hex address (variable at runtime, so pattern-based match instead of fixed value).
  - Tab separator between address and symbol is significant in this fixture.
- **Dependencies**:
  - Test harness must interpret this file as a regex/expected pattern (not strict literal text).
  - Depends on module/export listing behavior from `modprobe`/`kmod` test target.
- **Integration role**:
  - Used as a correctness oracle to validate “show exports” behavior for a test module in the pristine rootfs tests.
  - Confirms both address formatting and symbol visibility for `printB`.
- **Risks / fragility**:
  - If formatting changes (spaces vs tab, uppercase/lowercase hex prefix, extra columns), test may fail despite functional correctness.
  - If symbol names change in the backing test module, this fixture must be updated in lockstep.
- **Study notes**:
  - Treat this file as a regex contract, not a static output snapshot.
  - When debugging failures, compare actual output tokenization (whitespace, prefixes) before assuming export logic is broken.

