# Research: sources/base-system/util-linux/tests/ts/fallocate/collapse-range

Source group: `group-009420-e7b9fdb6abb5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/util-linux/tests/ts/fallocate/collapse-range`
- **Purpose**: Validates `fallocate --collapse-range` removes one aligned filesystem block from the middle of a file and shifts later data left.
- **Important symbols/configuration**: `TS_TOPDIR`, `TS_DESC`, `TS_OUTDIR`, `TS_TESTNAME`, `TS_CMD_FALLOCATE`, `TS_CMD_FINDMNT`, `TS_CMD_HEXDUMP`, `BLKSIZE` from `stat --file-system --format=%s`. Filesystem gate: only `xfs|ext4`.
- **Dependencies**: util-linux test harness (`functions.sh`, `ts_*` helpers), `fallocate`, `findmnt`, `hexdump`, `stat`, `sed`, `tr`, `printf`.
- **Integration role**: Adds regression coverage for range-collapse semantics: size reduction check plus byte-pattern boundary inspection in output log.
- **Risks**: Assumes filesystem block size alignment and that `findmnt --target "$TS_OUTDIR"` correctly reflects tested mount. Hexdump verification is human-readable output, not strict machine assertion of exact bytes.
- **Study notes**: Good example of deterministic pattern-based block tests; demonstrates why range ops must be block-aligned (`EINVAL` otherwise).

## `sources/base-system/util-linux/tests/ts/fallocate/fallocate`
- **Purpose**: Multi-subtest smoke/regression suite for core `fallocate` behavior: allocation, reporting holes, digging holes, and reporting again.
- **Important symbols/configuration**: `IMAGE=${TS_OUTDIR}/${TS_TESTNAME}.file`; subtests via `ts_init_subtest/ts_finalize_subtest`; support detection via stderr grep for “not supported”.
- **Dependencies**: `functions.sh`, `fallocate`, `findmnt`, `dd`, `tr`, `stat`, `grep`, `sed`.
- **Integration role**: Broad baseline test for command modes (`--offset/--length`, `--report-holes`, `--dig-holes --verbose`) and output normalization (`<testfile>` masking).
- **Risks**: Support detection relies on specific localized error text; could be brittle across message wording/locales. Minimal strict assertions beyond command success and emitted reports.
- **Study notes**: This is the foundational fallocate TS script; later specialized scripts (`punch-hole`, `zero-range`, etc.) deepen semantic coverage.

## `sources/base-system/util-linux/tests/ts/fallocate/insert-range`
- **Purpose**: Verifies `fallocate --insert-range` inserts an aligned hole block and shifts trailing data right.
- **Important symbols/configuration**: `BLKSIZE` from filesystem stats; test file with two block patterns (`0xAA`, `0xFF`); postcondition size must become `3 * BLKSIZE`. Filesystem gate: `xfs|ext4`.
- **Dependencies**: `functions.sh`, `fallocate`, `hexdump`, `findmnt`, `stat`, `tr`, `printf`, `sed`.
- **Integration role**: Complements collapse-range by testing inverse operation (space insertion) and capturing full hexdump for expected transition.
- **Risks**: No explicit automated assertion on inserted zeros/shift correctness beyond size and dumped output; correctness mostly validated by golden output comparison.
- **Study notes**: Useful paired reading with `collapse-range` to understand extent-shift behavior in both directions.

## `sources/base-system/util-linux/tests/ts/fallocate/punch-hole`
- **Purpose**: Tests `--punch-hole` with intentionally misaligned range spanning partial+full blocks; ensures size unchanged and one file hole reported.
- **Important symbols/configuration**: FS allowlist `xfs|ext4|btrfs|tmpfs|gfs2`; five-block synthetic file with distinct byte patterns; punch offset `((2*BLKSIZE)-(BLKSIZE/2))`, length `2*BLKSIZE`; checks `size_before == size_after`; grep for `file holes: 1 holes`.
- **Dependencies**: `functions.sh`, `fallocate`, `findmnt`, `hexdump`, `stat`, `grep`, `sed`, shell arithmetic.
- **Integration role**: Exercises deallocation semantics distinct from collapse/insert/zero operations; validates extent-map hole creation and partial-block zeroing visibility.
- **Risks**: Hole-count assertion depends on exact textual output; extent accounting may vary by filesystem/kernel behavior nuances.
- **Study notes**: Clear inline diagrams make this script a strong reference for understanding punched-hole effects on data vs logical holes.

## `sources/base-system/util-linux/tests/ts/fallocate/zero-range`
- **Purpose**: Validates `--zero-range --keep-size` on misaligned region: preserves file length, creates one logical data hole, and shows zeroed partial blocks.
- **Important symbols/configuration**: Requires root (`ts_skip_nonroot`) and writable `/proc/sys/vm/drop_caches`; FS gate `xfs|ext4`; drop caches (`echo 3 > /proc/sys/vm/drop_caches`) to avoid stale hole mapping; grep for `data holes: 1 holes`.
- **Dependencies**: `functions.sh`, `fallocate`, `findmnt`, `hexdump`, `stat`, `grep`, `sed`, `/proc/sys/vm/drop_caches`.
- **Integration role**: Covers zero-range semantics and cache-coherency-sensitive hole reporting path, which is a higher-fidelity kernel/filesystem interaction test.
- **Risks**: Privileged/environment-sensitive; can be flaky in constrained CI or containers where cache dropping is restricted. Output-text matching remains brittle.
- **Study notes**: Important distinction: “logical zeroes” from unwritten extents vs physically written zeroes in partial blocks; script documents this well.

