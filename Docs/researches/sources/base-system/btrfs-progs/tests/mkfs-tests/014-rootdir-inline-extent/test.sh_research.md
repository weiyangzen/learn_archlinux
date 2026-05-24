# Research: sources/base-system/btrfs-progs/tests/mkfs-tests/014-rootdir-inline-extent/test.sh

Source group: `group-001107-ddb3355945a9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/btrfs-progs/tests/mkfs-tests/014-rootdir-inline-extent/test.sh`

### Purpose
Regression test for `mkfs.btrfs --rootdir` handling of inline file extents near size boundaries. It verifies that files around inline-extent overhead thresholds do not produce filesystem inconsistencies detectable by `btrfs check`.

### Important symbols and configuration
- `source "$TEST_TOP/common"`: pulls in shared test harness functions/vars.
- `check_prereq mkfs.btrfs`: skips/fails early if mkfs tool is unavailable.
- `setup_root_helper`, `prepare_test_dev`: initialize privileged helper and test block device.
- `tmp=$(_mktemp_dir mkfs-rootdir)`: temp rootdir content source for mkfs.
- `pagesize=$(getconf PAGESIZE)`: used to gate valid node sizes.
- `create_file(size)`: creates file named by size, filled with `x` bytes (exact length == size).
- `test_mkfs_rootdir(nodesize)`:
  - `run_check_mkfs_test_dev --nodesize "$nodesize" --rootdir "$tmp"`
  - `run_check $SUDO_HELPER "$TOP/btrfs" check "$TEST_DEV"`

### Test data strategy
For each base size in powers of two `512..32768`, it creates files at:
- `i-102`, `i-101`, `i-100` (explicitly targeting overhead boundary; comment says 101 bytes overhead for max inline extent),
- `i-1`, `i`, `i+1` (general boundary-adjacent cases).

Then it tests node sizes `4096, 8192, 16384, 32768, 65536`, but only if `nodesize >= pagesize`.

### Dependencies
- External binaries/tools: `mkfs.btrfs`, `btrfs`, `getconf`, shell `printf`.
- Harness-provided functions/vars from `common`: `_mktemp_dir`, `run_check*`, `TEST_DEV`, `TOP`, `SUDO_HELPER`, etc.
- Requires root-capable execution path via helper for device formatting/check.

### Integration role
Part of `mkfs-tests` regression suite: guards against historical/known inline-extent encoding issues when populating filesystem from `--rootdir`, across multiple node sizes. It couples mkfs output validation with `btrfs check` integrity verification.

### Risks and limitations
- Assumes overhead constant (`101`) remains valid; format/layout changes could reduce relevance or create false confidence.
- Coverage is size-focused, not content-pattern-focused (all files are repeated `x`).
- Page-size gate may skip larger-node-size cases on unusual systems if constraints differ.
- Relies on `btrfs check` as oracle; may miss issues not detected by checker.

### Study notes
- Key regression intent is encoded in the boundary set, not in complex logic.
- File naming-by-size is intentional for traceability when debugging failures.
- Good candidate to cross-reference with mkfs inline-extent calculation code and any historical bug report tied to `--rootdir` + inline extents.

