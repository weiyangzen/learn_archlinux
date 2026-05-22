# Research: sources/base-system/btrfs-progs/tests/export-testsuite.sh

## Purpose
Builds a standalone testsuite tarball (`btrfs-progs-tests.tar.gz`) from controlled file lists.

## Important symbols/config
- Requires `testsuite-files` spec with record types:
- `F <path>` direct file copy entry.
- `G <path>` git-tree expansion entry.
- Generates `testsuite-id` metadata (`VERSION`, `GIT_VERSION`, UTC timestamp).
- Uses `git ls-tree` for reproducible tracked-file expansion.

## Dependencies
- `git`, `tar`, `date`, shell utilities.
- Must run in tests dir with access to `../VERSION` and repository history.

## Integration role
Packaging step for decoupled test execution outside full git worktree.

## Risks
- Depends on git metadata availability; detached or partial checkouts may fail.
- Path rewriting assumptions (`tests/`, `Documentation`) are hard-coded.

## Study notes
- Explicitly avoids blindly tarring directories to exclude transient artifacts.
