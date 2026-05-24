# Research: sources/base-system/btrfs-progs/tests/mkfs-tests/015-fstree-uuid-otime/test.sh

Source group: `group-001108-628d760b3ac1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/btrfs-progs/tests/mkfs-tests/015-fstree-uuid-otime/test.sh`

### Purpose
Validates that `mkfs.btrfs` initializes `FS_TREE ROOT_ITEM 0` metadata with:
- a non-null `uuid`
- an `otime` field present in the root tree item dump

This is a regression/consistency test for on-disk root item initialization.

### Important symbols / configuration
- `source "$TEST_TOP/common"`: pulls shared test harness helpers.
- `check_prereq mkfs.btrfs` and `check_prereq btrfs`: hard prerequisite gates.
- `setup_root_helper`, `prepare_test_dev`: prepare privileged execution and a test block device.
- `run_check_mkfs_test_dev`: formats test device using standard harness behavior.
- `run_check_stdout ... btrfs inspect-internal dump-tree -t root "$TEST_DEV"`: primary introspection command.
- `grep -A 5 "FS_TREE ROOT_ITEM 0" | grep 'uuid '`: extracts UUID vicinity.
- `grep -A 10 "FS_TREE ROOT_ITEM 0" | grep -q 'otime '`: checks for `otime` presence.
- `_fail "..."`: unified failure path.

### Dependencies
- Runtime tools: `mkfs.btrfs`, `btrfs`, `grep`, shell pipeline behavior.
- Test framework state from `common` (`$TEST_TOP`, `$TOP`, `$TEST_DEV`, `$SUDO_HELPER`, helper funcs).
- Requires privileges via sudo/root helper for device formatting and metadata inspection.

### Integration role
- Part of `mkfs-tests`, focused on FS_TREE root item fields after fresh mkfs.
- Acts as a low-level metadata assertion using `inspect-internal dump-tree`, complementing higher-level functional filesystem tests.

### Risks / fragility
- Text parsing is format-sensitive; output changes in `btrfs inspect-internal dump-tree` can break test even if behavior is correct.
- UUID null check compares only to a bare UUID string; if extracted line includes prefix text (`uuid ...`), comparison may not detect null UUID correctly.
- Uses `if [ $? != 0 ]` after command substitution; works here but is easy to misuse in refactors.
- Fixed `grep -A` windows assume nearby field placement.

### Study notes
- The comment block documents expected root item shape and sample values; useful for manual triage when test fails.
- This test checks existence/non-nullness, not semantic correctness of timestamp value.
- Investigate harness helper definitions (`run_check_stdout`, `run_check_mkfs_test_dev`) to confirm exact mkfs options and failure semantics.

