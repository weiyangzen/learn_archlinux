# Research: sources/base-system/btrfs-progs/tests/mkfs-tests/009-special-files-for-rootdir/test.sh

Source group: `group-001102-40f36c98a6ea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/btrfs-progs/tests/mkfs-tests/009-special-files-for-rootdir/test.sh`

**Purpose**
- Validates that `mkfs.btrfs --rootdir` correctly records special file types in filesystem metadata.
- Targets a historical bug where directory items/indexes got wrong type values, later detected by `btrfs check`.
- Explicitly excludes socket (`SOCK`) coverage.

**Important symbols / configuration**
- `source "$TEST_TOP/common"`: pulls in shared test framework helpers and environment.
- `check_prereq mkfs.btrfs`, `check_prereq btrfs`: requires core btrfs tooling in test env.
- `setup_root_helper`: prepares privileged command path (`$SUDO_HELPER`) for `mknod`.
- `prepare_test_dev`: allocates/initializes `$TEST_DEV` backing device for mkfs test.
- `check_global_prereq mknod`, `check_global_prereq dd`: ensures external utilities exist.
- Temporary tree via `tmp=$(_mktemp_dir mkfs-rootdir)`:
  - creates nested dirs
  - creates FIFO (`mknod ... p`)
  - creates char/block devices (`mknod ... c 1 1`, `... b 1 1`) with root helper
  - creates regular file (`dd if=/dev/zero ...`)
- `run_check_mkfs_test_dev -r "$tmp"`: runs mkfs using rootdir population from prepared tree.
- Final validation: `"$TOP/btrfs" check "$TEST_DEV"` must pass.

**Dependencies**
- Internal test harness functions/macros from `common`: `run_check`, `run_check_mkfs_test_dev`, prereq checks, temp-dir helper, test device setup.
- External binaries: `mkfs.btrfs`, `btrfs`, `mknod`, `dd`.
- Privilege path for device node creation (`$SUDO_HELPER`).

**Integration role**
- Part of `mkfs-tests` coverage focused on `--rootdir` behavior.
- Acts as regression protection for metadata type correctness after image creation from host directory trees containing special files.
- Complements general mkfs correctness by post-creation offline consistency check (`btrfs check`).

**Risks / limitations**
- Socket type not tested; known gap acknowledged in comments.
- Uses major/minor `1:1` for char/block nodes; behavior depends on permission model and test environment policy.
- Relies on `btrfs check` as oracle; may miss issues not surfaced by checker.
- Requires privileged operations; can fail in restricted CI/container contexts.

**Study notes**
- Key test idea: create mixed file-type rootdir input, mkfs with `-r`, then verify on-disk metadata sanity.
- Good follow-up target for expanded coverage: add socket creation path (likely helper script/program) to close the documented gap.


