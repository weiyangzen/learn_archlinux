# Research: sources/base-system/e2fsprogs/tests/f_deleted_inode_bad_csum/expect.1

Source group: `group-001645-816d469e7c04`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/e2fsprogs/tests/f_deleted_inode_bad_csum/expect.1`

- **Purpose:** Golden output for the first fsck run on a crafted filesystem with a bad inode checksum on a deleted inode.
- **Important symbols/configuration:**  
  - `Inode 12 ... checksum does not match inode.  Fix? yes` is the key assertion.  
  - `***** FILE SYSTEM WAS MODIFIED *****` indicates repair happened.  
  - `Exit status is 1` encodes “errors fixed” behavior.  
  - Pass sequence `Pass 1`..`Pass 5` and final usage stats (`12/128 files`, `18/512 blocks`) are part of exact-match expectations.
- **Dependencies:** Depends on e2fsck output format and test harness diffing against expected text.
- **Integration role:** Validates that first pass detects and fixes the checksum issue rather than ignoring it.
- **Risks:** Brittle to wording/prompt/format changes in e2fsck output; even harmless text changes can fail test.
- **Study notes:** This file captures the regression’s “repair required” state.

## FILE: `sources/base-system/e2fsprogs/tests/f_deleted_inode_bad_csum/expect.2`

- **Purpose:** Golden output for a follow-up fsck run after repair.
- **Important symbols/configuration:**  
  - No checksum error line appears.  
  - No “FILE SYSTEM WAS MODIFIED” banner.  
  - `Exit status is 0` indicates clean filesystem.  
  - Same pass flow and file/block counts as stable post-fix state.
- **Dependencies:** Same e2fsck textual contract + harness output comparison.
- **Integration role:** Confirms idempotence: once fixed, rerun should be clean.
- **Risks:** Same output-fragility risk; also depends on deterministic post-repair image state.
- **Study notes:** Paired with `expect.1` to enforce two-step regression behavior (fix, then clean).

## FILE: `sources/base-system/e2fsprogs/tests/f_deleted_inode_bad_csum/image.gz`

- **Purpose:** Compressed filesystem fixture that reproduces the bug scenario.
- **Important symbols/configuration:**  
  - Gzip payload expands to a Linux ext2 filesystem image.  
  - Reported features include `extents`, `64bit`, `large files`, `huge files`.  
  - Embedded UUID: `c4389443-f271-4b13-8c21-60178db068dd`.  
  - Original size modulo 2^32 reported as `2097152` bytes.
- **Dependencies:** Requires tooling in test flow to decompress and run fsck against raw image.
- **Integration role:** Provides deterministic corrupted input for this regression.
- **Risks:** Binary fixture is opaque in text review; corruption intent is hard to audit without specialized debug tools. Legacy fixture timestamp (2014) may hide historical assumptions.
- **Study notes:** If behavior changes, inspect with ext filesystem debugging tools to verify inode 12 checksum condition still exists pre-fsck.

## FILE: `sources/base-system/e2fsprogs/tests/f_deleted_inode_bad_csum/name`

- **Purpose:** Human-readable test description.
- **Important symbols/configuration:** Text: `deleted inode with bad metadata_csum wasn't fixed`.
- **Dependencies:** Consumed by test indexing/reporting scripts (naming/summary layer).
- **Integration role:** Documents regression intent in one line: deleted-inode `metadata_csum` must be fixed.
- **Risks:** Grammar suggests historical bug wording; ambiguous tense can be misread without `expect.*`.
- **Study notes:** Use this as semantic anchor when triaging failures from `expect.1`/`expect.2`.

