# Research: sources/base-system/btrfs-progs/tests/README.md

## Purpose
Primary test framework documentation for btrfs-progs test architecture, runtime requirements, conventions, and authoring guidance.

## Important symbols/config
- Core selection vars: `TEST`, `TEST_FROM`.
- Logging vars: `TEST_LOG=tty|dump`.
- Build flavor var: `TEST_FLAVOR=dynamic|static`.
- Override gate + args: `TEST_ENABLE_OVERRIDE`, `TEST_ARGS_CHECK`, `TEST_ARGS_MKFS`, `TEST_ARGS_CONVERT`.
- Instrumentation var: `INSTRUMENT` (for selected btrfs binaries).
- Cleanup helper: `clean-tests.sh`.

## Dependencies
- Kernel support: `CONFIG_BTRFS_FS`; optional feature support per test image.
- Root capabilities via sudo (mount/loop/ioctl flows).
- Userland tools: baseline Unix tools plus `acl`, `attr`, `e2fsprogs`, `reiserfsprogs` for full coverage.

## Integration role
Defines the contract shared by all test runners and per-case `test.sh` scripts. It is the canonical source for suite behavior, expected environment, and test image policy.

## Risks
- If readers skip override/instrumentation caveats, they may misinterpret failures or mutate behavior unexpectedly.
- Exported testsuite assumptions (write access, `/tmp`, bundled internal tools) can fail in constrained CI/container setups.

## Study notes
- Directory taxonomy is explicit (`fsck-tests`, `convert-tests`, `fuzz-tests`, `cli-tests`, `misc-tests`, `mkfs-tests`).
- Strong bisectability guidance: fix commits should precede tests proving the fix.
