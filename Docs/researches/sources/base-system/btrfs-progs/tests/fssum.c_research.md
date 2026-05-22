# Research: sources/base-system/btrfs-progs/tests/fssum.c

## Purpose
Filesystem tree checksum/manifest utility that hashes metadata, data, xattrs, and optional sparse-layout structure for comparison/verification workflows.

## Important symbols/config
- SHA-256 based accumulator type `sum_t` and helpers (`sum_add_*`, `sum_to_string`).
- Flag system (`flchar="ugoamcdtes"`) controls inclusion of uid/gid/mode/times/data/xattrs/open-errors/structure.
- Modes:
- plain checksum output;
- full manifest generation (`-f`);
- checksum/manifest verification against `-r <file>` input.
- Data readers: permissive sequential read vs strict sparse-aware `SEEK_DATA` mode.
- Recursive traversal function `sum()` sorts entries and xattr names for deterministic results.

## Dependencies
- Internal SHA implementation `crypto/sha.h`.
- POSIX filesystem APIs (`openat`, `fstat`, xattr APIs, directory iteration).

## Integration role
Used by tests to compare filesystem states/content deterministically across operations like conversion/send/restore.

## Risks
- Behavior depends on filesystem support for `SEEK_DATA` and xattrs.
- Manifest comparison assumes ordered traversal and path normalization rules; malformed input aborts.

## Study notes
- Traversal intentionally skips crossing into different `st_dev` to avoid crossing into other subvolumes/filesystems.
