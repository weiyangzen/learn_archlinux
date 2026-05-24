# Research: sources/base-system/e2fsprogs/tests/f_ea_inode/expect.2

Source group: `group-001668-c78936891c6f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/e2fsprogs/tests/f_ea_inode/expect.1`

- **Purpose:** Golden output for the **first** `e2fsck` pass on a deliberately corrupted EA-inode test image; validates detection + repair behavior.
- **Important symbols/configuration:** Mentions EA-related corruption cases and fixes for inodes `17/18/20/19/16/21`, including:
  - illegal EA value inode references,
  - invalid EA hash,
  - missing `EA_INODE` flag on an EA inode,
  - incorrect `i_blocks` for EA value inodes (`8 -> 0`),
  - wrong EA inode refcounts.
  - Ends with `FILE SYSTEM WAS MODIFIED` and `Exit status is 1`.
- **Dependencies:** Compared by the `tests/run_e2fsck` harness as `expect.1` against first-run log (`FSCK_OPT` defaults to `-yf`; output filtered via `filter.sed`).
- **Integration role:** Encodes expected pass-1 and pass-4 repair prompts/results for EA inode logic (`EXT4_EA_INODE_FL` handling and EA refcount reconciliation) in e2fsck regression tests.
- **Risks:** Highly string-sensitive golden log; wording/order/inode-number changes in e2fsck output can fail the test even if behavior is still correct.
- **Study notes:** Output strings align with EA problem families in `e2fsck/problem.c`/`problem.h` (notably EA value inode validation, EA flag correction, EA refcount correction).

## FILE: `sources/base-system/e2fsprogs/tests/f_ea_inode/expect.2`

- **Purpose:** Golden output for the **second** `e2fsck` run after repairs; verifies idempotent clean state.
- **Important symbols/configuration:** Only pass banners + summary remain; no fixes; `Exit status is 0`.
- **Dependencies:** Compared by `tests/run_e2fsck` as `expect.2` against second-run log (`SECOND_FSCK_OPT` defaults to `-yf`).
- **Integration role:** Confirms first run repaired all intended EA inode inconsistencies and no follow-up corruption remains.
- **Risks:** Same brittleness as other golden outputs (exact formatting, counters, and summary text must match).
- **Study notes:** Pairing `expect.1` (repair needed) + `expect.2` (clean) is the core regression pattern used across many e2fsck tests.

## FILE: `sources/base-system/e2fsprogs/tests/f_ea_inode/image.gz`

- **Purpose:** Compressed seed filesystem image that reproduces EA inode corruption scenario consumed by `run_e2fsck`.
- **Important symbols/configuration:**  
  - gzip member original name: `sdb-image3`  
  - compressed size: `1389` bytes  
  - uncompressed size: `262144` bytes  
  - detected FS type: `Linux rev 1.0 ext2 filesystem` with `extents` and `large files` flags (from `file`).
- **Dependencies:** Decompressed by harness (`gunzip < image.gz > $TMPFILE`) before e2fsck runs; behavior depends on current e2fsck/libext2fs EA-inode logic.
- **Integration role:** Fixture artifact for this testcase; together with `expect.1/.2` forms a complete regression spec.
- **Risks:** Binary fixture is opaque in review/diff workflows; corruption intent is implicit, so future maintainers must infer scenario from expected logs.
- **Study notes:** Nearby sibling tests (`f_ea_inode_*`) indicate a broader EA-inode scenario matrix (disconnected, no-feature, self-ref, dir-ref, spurious flag), with this image covering mixed EA value/flag/refcount repairs.

