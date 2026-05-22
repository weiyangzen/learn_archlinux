# Research: `sources/base-system/btrfs-progs/tests/fsck-tests/069-unknown-fs-tree-key/test.sh`

## Purpose
This shell test validates that `btrfs check` treats unknown key types in subvolume (FS tree) metadata as an error condition. It is a negative test: success means the command fails.

## Important Symbols / Config
- `source "$TEST_TOP/common"`: imports shared test harness helpers and environment.
- `check_prereq btrfs`: skips/fails early unless the `btrfs` tool prerequisite is available.
- `check_image()`: per-image callback used by the harness.
- `run_mustfail "unknown keys in subvolume trees not reported as error" "$TOP/btrfs" check "$1"`: asserts `btrfs check <image>` must fail; emits the message if it does not.
- `check_all_images`: harness iterator that feeds discovered image fixtures (here, `unknown_key_empty.img.xz`) into `check_image`.

## Dependencies
- Shared test framework from `tests/common` (resolved via `$TEST_TOP/common`).
- Runtime `btrfs` binary path via `$TOP/btrfs`.
- Local fixture image(s) in the same directory.
- Bash (`#!/bin/bash`).

## Integration Role
- Part of `btrfs-progs` fsck test suite under `tests/fsck-tests`.
- Encodes regression coverage for parser/validator behavior when tree items include unknown key types.
- Fits suite convention of tiny wrapper scripts plus prepared image fixtures.

## Risks
- If harness semantics change (`run_mustfail`/`check_all_images`), this test can pass/fail for framework reasons rather than checker behavior.
- The assertion is broad (expects non-zero exit), so it does not verify exact diagnostic text or error class.
- Depends on fixture integrity; accidental fixture replacement may silently change what is tested.

## Study Notes
- Core logic is intentionally minimal: almost all behavior is delegated to shared test helpers.
- Message string documents intent clearly: unknown keys in subvolume trees must be reported as an error.
- Test is useful as a guard against permissive fsck behavior that might accept corrupted metadata.
