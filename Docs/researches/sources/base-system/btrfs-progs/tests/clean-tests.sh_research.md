# Research: sources/base-system/btrfs-progs/tests/clean-tests.sh

## Purpose
Manual cleanup utility for leftover mounts, loop devices, and generated artifacts after failed/incomplete test runs.

## Important symbols/config
- Resolves repo/internal binaries similarly to other runners (`TOP`, `TEST_TOP`, `INTERNAL_BIN`).
- Sources `common` and calls `setup_root_helper`.
- Unmounts `TEST_MNT` recursively, removes `*.restored` fsck artifacts, detaches loop devices tied to script path, truncates `test.img`.

## Dependencies
- `common` helpers, sudo/root access, `losetup`, `umount`, `find`.

## Integration role
Recovery tool to restore a runnable baseline between test sessions.

## Risks
- Loop detach filtering is path-based and could detach unintended local loop devices if path patterns overlap.
- Assumes `losetup` output format compatibility.

## Study notes
- Intentionally truncates `test.img` instead of deleting (preserves permissions/location constraints).
