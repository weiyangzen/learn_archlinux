# Research: sources/base-system/btrfs-progs/tests/mkfs-tests/016-rootdir-bad-symbolic-link/test.sh

Source group: `group-001109-7b41e23f0199`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/btrfs-progs/tests/mkfs-tests/016-rootdir-bad-symbolic-link/test.sh`

### Purpose
Regression test validating `mkfs.btrfs --rootdir` behavior when source tree contains a dangling symlink. It ensures mkfs stores the symlink as-is instead of resolving/following it, and that resulting filesystem metadata remains valid.

### Important symbols / configuration
- `source "$TEST_TOP/common"`: imports shared test harness helpers and env (`TOP`, `TEST_DEV`, helper funcs).
- `check_prereq mkfs.btrfs`: skips/fails early if tool unavailable.
- `prepare_test_dev`: provisions test block device target.
- `tmp=$(_mktemp_dir mkfs-rootdir)`: isolated rootdir fixture.
- `non_existing="/no/such/file$RANDOM$RANDOM"`: randomized dangling target path to avoid accidental collisions.
- Safety gate:
  - `if [ -f "$non_existing" ]; then _not_run ...; fi`
- Key actions:
  - `ln -sf "$non_existing" "$tmp/foobar"` creates dangling symlink in rootdir.
  - `mkfs.btrfs -f --rootdir "$tmp" "$TEST_DEV"` builds filesystem from fixture.
  - `btrfs check "$TEST_DEV"` validates filesystem consistency.
- Cleanup: `rm -rf -- "$tmp"`.

### Dependencies
- External binaries: `mkfs.btrfs`, `btrfs`, `ln`, `rm`.
- Test framework functions from `common`: `run_check`, `_not_run`, `_mktemp_dir`, etc.
- Writable test device exposed via framework (`$TEST_DEV`).

### Integration role
Part of mkfs rootdir test matrix in `btrfs-progs`; specifically guards against regressions where symlinks inside `--rootdir` might be incorrectly dereferenced, causing failures or unintended host-path access.

### Risks / edge cases
- Cleanup is not trap-guarded; interruption can leave temp dirs.
- Existence check uses `-f`; if target path exists but is not a regular file, guard won’t catch it (low probability due to randomized path).
- Relies on framework correctness for test device isolation and command wrapping.

### Study notes
- Encodes core semantic rule: `--rootdir` should copy directory entries, not traverse symlink targets.
- `btrfs check` acts as postcondition that mkfs output is structurally sound, not just command-success-based.
- Useful reference when auditing symlink handling/security boundaries in filesystem image construction.

