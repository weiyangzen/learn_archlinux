# Research: sources/base-system/btrfs-progs/tests/fsck-tests/029-valid-orphan-item/test.sh

## Purpose
Shell test driver for fsck test case `029-valid-orphan-item`; verifies that `btrfs check` accepts images containing valid orphan items without flagging false errors.

## Important Symbols and Config
- Shebang: `#!/bin/bash`
- Harness import: `source "$TEST_TOP/common" || exit`
- Prerequisite gate: `check_prereq btrfs`
- Local function:
- `check_image() { run_check "$TOP/btrfs" check "$1"; }`
- Execution entrypoint: `check_all_images`

## Dependencies
- External harness variables/functions from `$TEST_TOP/common`, including at least:
- `check_prereq`
- `run_check`
- `check_all_images`
- Btrfs executable path from `$TOP/btrfs`.
- Local fixture file(s), especially `orphan_inode.img.xz`, discovered by harness image scanning.

## Integration Role
- Acts as thin glue between generic btrfs-progs test framework and this case-specific intent.
- Delegates image iteration and pass/fail semantics to shared helpers, keeping test logic focused and uniform with sibling fsck tests.

## Risks
- Behavior relies heavily on implicit harness contracts (`$TEST_TOP`, `$TOP`, image discovery rules), making standalone execution fragile.
- No explicit assertions in this file; correctness depends on `run_check` exit handling and harness defaults.
- Comment line 4 includes duplicated marker text (`# ... # Orphan inode/root ...`), which is harmless but can reduce readability.

## Study Notes
- This test is a pattern example for minimal fsck-case wrappers in btrfs-progs.
- To understand exact verdict logic, inspect shared implementation in `common` for `run_check` and `check_all_images` (outside this file’s scope).
