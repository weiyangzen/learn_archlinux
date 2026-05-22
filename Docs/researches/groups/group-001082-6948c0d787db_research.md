# Group Research Trace: group-001082-6948c0d787db

## Scope
Worker slot: `18`

Manifest files processed in order:
1. `sources/base-system/btrfs-progs/tests/misc-tests/060-ino-cache-clean/ino-cache-enabled.raw.xz`
2. `sources/base-system/btrfs-progs/tests/misc-tests/060-ino-cache-clean/test.sh`

## Group Summary
This group covers one focused Btrfs misc test case (`060-ino-cache-clean`) consisting of:
- A compressed golden raw image fixture with inode cache state enabled.
- A shell test that clears inode cache data and verifies metadata removal in multiple trees (`fs`, `256`, `257`, and `csum`).

The test’s integration value is high for regression detection around `btrfs rescue clear-ino-cache`, but it is somewhat brittle due to dependence on `inspect-internal dump-tree` textual output and fixture-specific tree layout.

## Per-File Research Docs Written
1. `Docs/researches/sources/base-system/btrfs-progs/tests/misc-tests/060-ino-cache-clean/ino-cache-enabled.raw.xz_research.md`
2. `Docs/researches/sources/base-system/btrfs-progs/tests/misc-tests/060-ino-cache-clean/test.sh_research.md`
