# Research: sources/base-system/btrfs-progs/tests/testsuite-files

## Purpose
Manifest spec consumed by `export-testsuite.sh` to decide which files/directories are packaged into standalone testsuite tarballs.

## Important symbols/config
- Record format:
- `F <path>` explicit file entries (scripts, helpers, built binaries, metadata).
- `G <path>` git-tree recursive entries (test case directories, docs).
- Includes both framework scripts and category directories.

## Dependencies
- Parsed by `export-testsuite.sh` with git-tree expansion for `G` entries.

## Integration role
Single source of packaging scope for exported testsuite distributions.

## Risks
- Missing entries can silently omit required artifacts from tarball.
- Includes references to built binaries (e.g., `../fssum`) that must exist at export time.

## Study notes
- Keeps export deterministic and avoids accidental inclusion of transient files.
