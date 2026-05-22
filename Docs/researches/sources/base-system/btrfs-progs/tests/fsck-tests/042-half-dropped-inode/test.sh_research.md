# Research: sources/base-system/btrfs-progs/tests/fsck-tests/042-half-dropped-inode/test.sh

## Purpose
Defines the fsck regression test runner for scenario `042-half-dropped-inode`, validating that `btrfs check` handles partially evicted orphan inodes without false alerts.

## Important Symbols and Config
- Shebang: `#!/bin/bash`
- External harness import: `source "$TEST_TOP/common" || exit`
- Prerequisite gate: `check_prereq btrfs`
- Local test adapter:
  - `check_image() { run_check "$TOP/btrfs" check "$1"; }`
- Test execution entrypoint: `check_all_images`

## Embedded Scenario Documentation
The script comments describe how the fixture image was produced:
- Create many regular file extents for one inode (direct I/O + small block size).
- Patch kernel behavior to force aggressive transaction commits in:
  - `btrfs_unlink()` to persist ORPHAN items quickly.
  - `btrfs_evict_inode()` after `btrfs_truncate_inode_items()` to capture incremental file item deletion states.
- Use `dm-log-writes` to capture commit boundaries.
- Delete inode, sync filesystem, replay log.

This context explains why inode `nbytes` may appear stale during orphan cleanup and why checker tolerance is needed.

## Dependencies
- Depends on btrfs test framework variables/functions from `common` (`TEST_TOP`, `TOP`, `run_check`, `check_all_images`, `check_prereq`).
- Depends on the adjacent image fixture (`default.raw.xz`) discovered by `check_all_images` convention.
- Runtime dependency on `btrfs-progs` executable referenced as `"$TOP/btrfs"`.

## Integration Role
- Thin glue script connecting generic test harness with this specific corruption/regression fixture.
- Delegates image iteration and pass/fail policy to shared framework, keeping scenario-specific logic minimal.
- Serves as executable documentation for the underlying filesystem edge case.

## Risks
- Heavy reliance on shared harness contracts; changes in `common` APIs or environment variables can break test execution.
- Comment/docs include historical typo (`btrfs_trncate_inode_items`) that may reduce searchability when mapping to kernel symbol names.
- No local assertions beyond invoking `btrfs check`; correctness depends on `run_check` behavior in upstream harness.

## Study Notes
- This script intentionally avoids bespoke parsing and uses standard fsck-test idioms.
- For deeper debugging, inspect `tests/common` implementations of `run_check` and image discovery used by `check_all_images`.
- Maintain comment block; it is key provenance for understanding fixture intent.
