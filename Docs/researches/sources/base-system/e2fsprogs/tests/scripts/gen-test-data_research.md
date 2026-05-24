# Research: sources/base-system/e2fsprogs/tests/scripts/gen-test-data

Source group: `group-001926-0a232647e428`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/e2fsprogs/tests/scripts/gen-test-data`
- Purpose: Generates deterministic text output of fixed total size (`c=131072`, 128 KiB) for test fixtures.
- Important symbols/configuration: `t1/t2/t3` are concatenated into `t`; `len=${#t}` drives chunked emission; `LANG=C` and `LC_ALL=C` force byte/locale-stable behavior.
- Dependencies: POSIX shell, `echo`, `cut`; relies on `echo -n` behavior (implementation-sensitive across some shells).
- Integration role: Feeds repeatable content into filesystem tests that need known-size, non-random payloads.
- Risks: Off-by-one behavior in `cut -c -$(($c - 1))` can truncate one extra character when `c <= len`; portability risk from `echo -n`.
- Study notes: Script prioritizes reproducibility over entropy; good candidate to compare with `printf`-based implementations for stricter portability.

## `sources/base-system/e2fsprogs/tests/scripts/mkdup`
- Purpose: Builds an ext4 image and intentionally manipulates block allocation/freeing to create duplication/corruption scenarios, then runs fsck repair.
- Important symbols/configuration: `OPTS="-O bigalloc -C 8192"`, `SIZE=4096`, image path `IMG=/tmp/foo.img`, payload sizes `SIZE_A/B/C`; tools pinned to in-tree binaries (`./debugfs/debugfs`, `./misc/mke2fs`, `./e2fsck/e2fsck`).
- Dependencies: `dd`, `mktemp`, `cp`, shell redirection, `debugfs`, `mke2fs`, `e2fsck`.
- Integration role: Produces targeted on-disk states for regression testing allocator/fsck handling of reused/freed extents and inode metadata updates (`set_inode_field ... mtime ...`).
- Risks: Hardcoded `/tmp/foo.img` may collide across runs; minimal error handling (continues after failed subcommands); potential leftover artifacts if interrupted.
- Study notes: Core mechanism is `debugfs blocks <file>` + scripted `freeb` calls, then re-write another file into potentially overlapping space.

## `sources/base-system/e2fsprogs/tests/scripts/repair-test`
- Purpose: Fast “repair” helper to refresh expected outputs for failing tests and rerun them.
- Important symbols/configuration: Iterates `for T in "$*"`; requires both `$T.failed` file and `$T` directory; copies `$T.1.log`/`$T.2.log` into `$T/expect.1`/`expect.2`; invokes `./test_one $T`.
- Dependencies: `cp`, test harness layout conventions, `./test_one`.
- Integration role: Maintainer workflow utility for updating golden files after intentional behavior changes.
- Risks: Can bless incorrect outputs if used without review; only handles two expected logs (`expect.1`, `expect.2`), so format assumptions are rigid.
- Study notes: Guard clause doubles as usage check; no quoting around `./test_one $T` output handling, but input itself is quoted in loop source.

## `sources/base-system/e2fsprogs/tests/scripts/resize_test`
- Purpose: Defines `resize_test()` that validates ext filesystem resize/shrink behavior while preserving file contents across repeated resize/fsck cycles.
- Important symbols/configuration: `DBG_FLAGS=63`; fallback `do_truncate()` emulates `truncate -s` via `dd`; key env vars expected from harness include `LOG`, `TMPFILE`, `TMP`, `test_name`, `SIZE_1`, `SIZE_2`, `MKE2FS`, `FEATURES`, `FSCK`, `RESIZE2FS`, `RESIZE2FS_OPTS`, `DEBUGFS`, `DUMPE2FS`, `CRCSUM`, `E2FSCK`.
- Dependencies: `truncate` or `dd`, `mktemp`, `date`, `cat`, e2fsprogs tools (`mke2fs`, `e2fsck/fsck`, `resize2fs`, `debugfs`, `dumpe2fs`), checksum utility command in `$CRCSUM`.
- Integration role: High-value regression routine for `resize2fs` correctness, especially repeated `-M` minimization plus post-resize integrity (`fsck`) and data retention (`debugfs dump` + checksum compare).
- Risks: Heavy reliance on external env setup; limited cleanup on early return (possible temp file leakage); repeated blocks are verbose and harder to maintain; permission toggling (`chmod u-w/u+w`) assumes filesystem supports mode changes on image file.
- Study notes: Test strategy is strong: seed file inside FS, compute baseline checksum, perform multiple resize+fsck passes, and re-verify payload each round. Return code `111` is used as special setup failure signal (likely “skip/error” semantics in harness).

