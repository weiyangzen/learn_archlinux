# Research: sources/base-system/e2fsprogs/tests/f_special_ea/expect.1

Source group: `group-001789-5348dde698b9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/tests/f_special_ea/expect.1`
- **Purpose**: Golden expected output for this test’s `e2fsck` run.
- **Important symbols/config**: Encodes the expected 5-pass `e2fsck` flow, “FILE SYSTEM WAS MODIFIED”, inode/block counts, and **expected exit status `1`**.
- **Dependencies**: `e2fsck` output format and counters; test harness comparison logic.
- **Integration role**: Acts as assertion data for regression testing of fsck behavior on the paired test image.
- **Risks**: Brittle against wording/count changes across `e2fsprogs` versions or locale/output-format drift.
- **Study notes**: Treat exit code + key semantic lines as the core contract; exact text matching may need maintenance when upstream output changes.

### `sources/base-system/e2fsprogs/tests/f_special_ea/image.gz`
- **Purpose**: Binary fixture (gzip-compressed filesystem image) used as fsck input.
- **Important symbols/config**: Opaque binary payload; test name/context indicates it exercises **special files + extended attributes**.
- **Dependencies**: `gzip` handling and whatever `run_e2fsck` expects as input image format/layout.
- **Integration role**: Provides the concrete filesystem state that should trigger the expected repair/modification path in `expect.1`.
- **Risks**: Binary fixtures are hard to diff/review; corruption or accidental regeneration can silently alter test semantics.
- **Study notes**: For deeper analysis, decompress and inspect with filesystem tools (`file`, `dumpe2fs`, `debugfs`, xattr tools) to map exactly which on-disk structures are being exercised.

### `sources/base-system/e2fsprogs/tests/f_special_ea/name`
- **Purpose**: Human-readable test label: “special files with extended attributes”.
- **Important symbols/config**: Single-line descriptor only.
- **Dependencies**: Test runner metadata conventions.
- **Integration role**: Identifies this case in listings/logs.
- **Risks**: Minimal technical risk; possible naming drift if scenario changes but label does not.
- **Study notes**: Useful as intent signal when triaging failures across many tests.

### `sources/base-system/e2fsprogs/tests/f_special_ea/script`
- **Purpose**: Test driver script for this case.
- **Important symbols/config**: Sets `ONE_PASS_ONLY="true"` then sources `. $cmd_dir/run_e2fsck`.
- **Dependencies**: `cmd_dir` environment setup and shared helper `run_e2fsck`.
- **Integration role**: Delegates most behavior to common harness while applying a per-test mode flag.
- **Risks**: Key behavior is implicit in sourced helper; changes in helper semantics or `ONE_PASS_ONLY` handling can alter this test without local diff.
- **Study notes**: To fully understand execution path, inspect `run_e2fsck` and how it interprets `ONE_PASS_ONLY`, expected files, and exit-code checks.

