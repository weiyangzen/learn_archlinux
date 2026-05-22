# Research: sources/base-system/btrfs-progs/tests/array-test.c

## Purpose
Small C test binary for `common/array.h` dynamic array helpers.

## Important symbols/config
- Test cases:
- `test_simple_create()` validates init/append/free lifecycle.
- `test_simple_alloc_elems()` stress-appends 1,000,000 heap strings, then `array_free_elements()`.
- `main()` prints available test count when run without args; numeric arg selects 1-based test index.

## Dependencies
- Internal headers: `common/utils.h`, `common/array.h`.
- libc allocation/stdio.

## Integration role
Provides a focused non-shell unit/stress check for reusable array utility code used by other tools.

## Risks
- Heavy allocation test can be memory-expensive on low-resource machines.
- Output-based style; no structured assertions beyond range checks and process exit behavior.

## Study notes
- Test selector pattern matches several other test binaries in this tree.
