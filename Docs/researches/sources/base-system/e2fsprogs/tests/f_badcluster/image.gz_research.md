# Research: sources/base-system/e2fsprogs/tests/f_badcluster/image.gz

Source group: `group-001610-6e8379c55ceb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/e2fsprogs/tests/f_badcluster/expect`
- **Purpose:** Golden output for a regression test validating `e2fsck` repair behavior on a damaged bigalloc/extents filesystem.
- **Important symbols/configuration:** Tracks specific inode cases (`12`–`18`), logical/physical block mappings, cluster-allocation violations, multiply-claimed blocks, and metadata corrections (`i_blocks`, `i_size`, free-block counters, bitmap diffs).
- **Dependencies:** Exact `e2fsck`/`debugfs` message flow after `-fy` auto-fixes, plus `filter.sed` normalization in the harness.
- **Integration role:** Final `cmp` target used by the test script; encodes expected multi-run convergence (1st run heavy repair, 2nd cleanup fixes, 3rd clean pass) and final `debugfs stat` state for `/a`..`/g`.
- **Risks:** Very output-format-sensitive; changes in upstream tool wording/order, allocator behavior, or filter rules can break test without functional regression.
- **Study notes:** Key invariant is repair convergence and final extents/blockcounts, not specific prose; if failures appear, diff by pass boundary (`Pass 1B/1D/5`) first.

## `sources/base-system/e2fsprogs/tests/f_badcluster/image.gz`
- **Purpose:** Compressed filesystem image fixture containing the crafted bad-cluster/misalignment conditions.
- **Important symbols/configuration:** Binary test artifact (gzip stream) referenced by script as `../f_badcluster/image.gz`.
- **Dependencies:** `gzip -d`, then compatibility with `e2fsck` and `debugfs`.
- **Integration role:** Seed input that gets decompressed to `$TMPFILE`, repaired in-place, then inspected; all expected output in `expect` derives from this image’s initial corruption pattern.
- **Risks:** Opaque binary provenance; hard to review in code diff, and accidental regeneration/tool-version drift can silently change expected behavior.
- **Study notes:** For deeper analysis, inspect with `file`, `dumpe2fs`, `debugfs`, and extent maps before/after each fsck pass.

## `sources/base-system/e2fsprogs/tests/f_badcluster/name`
- **Purpose:** Human-readable test description: “test alignment problems with bigalloc clusters”.
- **Important symbols/configuration:** Single-line metadata consumed by the test harness as `$test_description`.
- **Dependencies:** Harness conventions for reading per-test `name` files.
- **Integration role:** Included in pass/fail/skipped status lines for reporting.
- **Risks:** Low technical risk; only stale/misleading wording risk if test intent evolves.

## `sources/base-system/e2fsprogs/tests/f_badcluster/script`
- **Purpose:** End-to-end test driver that reproduces and verifies fsck repair of bad bigalloc cluster mappings.
- **Important symbols/configuration:** Guard on `$DEBUGFS_EXE`; uses `$FSCK -fy` three times; `IMAGE`, `OUT`, `EXP`, `$TMPFILE`; generates `debugfs` command file for `stat /a`..`/g`; normalizes with `sed -f $cmd_dir/filter.sed`; compares with `cmp -s`.
- **Dependencies:** `gzip`, `e2fsck` (`$FSCK`), `debugfs` (`$DEBUGFS`), `sed`, `cmp`, `diff`, and harness-provided env vars/paths.
- **Integration role:** Canonical regression check for this fixture; writes `.ok` on success or `.failed` diff artifact on mismatch.
- **Risks:** Fragile against nondeterministic output and tool text drift; requires `debugfs` executable or test is skipped; triple-fsck assumption encodes expected convergence depth.
- **Study notes:** The three fsck runs are intentional: first major repair, second metadata/bitmap reconciliation, third clean verification; this pattern is central to understanding failures.

