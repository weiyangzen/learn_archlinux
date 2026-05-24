# Research: sources/base-system/kmod/testsuite/rootfs-pristine/test-loaded/correct.txt

Source group: `group-003512-765ebf83ac01`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/kmod/testsuite/rootfs-pristine/test-loaded/correct.txt`

### Purpose
Golden/expected output fixture for a `kmod` testsuite case (`test-loaded`), representing the expected loaded-module table.

### Important symbols/configuration
- Header line: `Module  Size  Used by`
- Single expected module row: `btusb 11216 0`
- Formatting (column layout, spacing, trailing blank line) is likely part of what the test validates.

### Dependencies
- Implies Linux module-list output format (similar to `lsmod`/`kmod` tooling output).
- Depends on test harness comparison logic using this file as canonical expected text.

### Integration role
- Used as an assertion target in tests under `rootfs-pristine/test-loaded`.
- Helps verify module listing behavior in a controlled rootfs fixture state.

### Risks
- Brittle if kernel/module metadata changes (e.g., module size differences across builds/architectures).
- Whitespace-sensitive comparisons may fail on harmless formatting drift.

### Study notes
- Treat this as a strict fixture, not documentation.
- When debugging failures, compare exact bytes/spacing/newlines, not just visible text.

