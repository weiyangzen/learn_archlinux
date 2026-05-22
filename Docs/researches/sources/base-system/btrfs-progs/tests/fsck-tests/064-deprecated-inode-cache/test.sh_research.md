# Research: sources/base-system/btrfs-progs/tests/fsck-tests/064-deprecated-inode-cache/test.sh

## Purpose
Minimal fsck regression test script that asserts `btrfs check` fails on images containing deprecated inode-cache metadata.

## Important Symbols / Config
- `source "$TEST_TOP/common" || exit`
- `check_prereq btrfs`: gates execution on availability of `btrfs` tool.
- `check_image() { ... }`: per-image validation callback used by the test harness.
- `run_mustfail "deprecated inode cache not reported as an error" "$TOP/btrfs" check "$1"`: core assertion; command must fail.
- `check_all_images`: harness helper that iterates image fixtures in the test directory.

## Dependencies
- Shared fsck test harness variables/functions from `tests/.../common` (`TEST_TOP`, `TOP`, `check_prereq`, `run_mustfail`, `check_all_images`).
- `btrfs` executable under test (typically from built tree via `$TOP/btrfs`).
- Fixture file in same directory: `4k_nodesize.img.xz`.

## Integration Role
- Plug-in test case in `btrfs-progs/tests/fsck-tests` suite.
- Encodes a negative-path contract: deprecated inode cache must be reported as an error condition rather than accepted.
- Contributes to regression safety for metadata validation paths.

## Risks
- Assertion checks failure status, not exact stderr wording or error code; behavior regressions with unchanged nonzero exit could pass unnoticed.
- Relies on harness semantics for image discovery and decompression; harness changes can alter coverage.

## Study Notes
- Pattern matches many sibling fsck tests: define `check_image` and delegate iteration to `check_all_images`.
- If extending this test, consider adding message/code checks if harness supports richer assertions.
