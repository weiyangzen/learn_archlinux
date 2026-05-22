# Research: sources/base-system/btrfs-progs/tests/fsck-tests/040-compressed-nodatasum/test.sh

## Purpose
Defines fsck regression test `040-compressed-nodatasum`, asserting that `btrfs check` fails when an image contains a compressed extent without checksums.

## Important Symbols/Config
- Shebang: `#!/bin/bash`
- `source "$TEST_TOP/common" || exit`: imports test harness helpers/environment.
- `check_prereq btrfs`: skips/fails early unless `btrfs` tool is available.
- Function `check_image()`:
- Calls `run_mustfail "compressed extent with csum not detected" "$TOP/btrfs" check "$1"`.
- Encodes expected behavior: command must fail on each test image.
- `check_all_images`: harness iterator that runs `check_image` over fixture images in the test directory.

## Dependencies
- External harness vars/functions from `tests/common`: `TEST_TOP`, `TOP`, `run_mustfail`, `check_all_images`, `check_prereq`.
- Binary under test: `btrfs` executable at `$TOP/btrfs`.
- Fixture file(s): notably `compressed_extent_without_csum.raw.xz` in same directory.

## Integration Role
This script is the entrypoint for one numbered fsck test case in `btrfs-progs/tests/fsck-tests`. It links human rationale (comments) to executable assertion logic in the shared test framework.

## Risks
- Assertion is coarse-grained: it verifies failure status, not specific diagnostics, so certain false-negative semantics could slip if exit behavior remains failing for another reason.
- Message text in `run_mustfail` says "with csum not detected" while the scenario is "without csum"; minor wording mismatch may confuse failure triage.
- Reliance on shared harness behavior means upstream helper changes can alter test meaning without local script edits.

## Study Notes
- Comments capture historical context: kernel once allowed incompatible `nodatasum` + compression combination.
- Test is safety-oriented: it ensures offline checker catches a corruption-prone state before runtime decompression path can cause broader damage.
- The pattern matches other fsck-tests cases: small shell wrapper plus crafted on-disk image fixtures.
