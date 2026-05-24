# Research: sources/base-system/e2fsprogs/tests/f_uninit_bad_free_inodes/expect.1

Source group: `group-001794-a1b82a99544c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/tests/f_uninit_bad_free_inodes/expect.1`
- **Purpose:** Golden output for the first `fsck`/`e2fsck` run where metadata is inconsistent and must be repaired.
- **Important symbols/config:** Interactive fix prompts (`Fix? yes`), per-group inode mismatch checks, full 5-pass check flow, final `Exit status is 1` (filesystem modified).
- **Dependencies:** Depends on deterministic checker output format (`Pass 1..5`, `test_filesys:` summary) and a test harness that auto-answers prompts.
- **Integration role:** Validates that bad free-inode counters are detected and corrected, including group descriptor “unused inode” fields and aggregate free inode totals.
- **Risks:** Highly brittle to message wording/format changes, locale differences, or fsck output changes across versions.
- **Study notes:** Key invariants are specific mismatches (`group #1/#2/#3` and global total) and the “FILE SYSTEM WAS MODIFIED” marker.

### `sources/base-system/e2fsprogs/tests/f_uninit_bad_free_inodes/expect.2`
- **Purpose:** Golden output for the second run after repairs, proving clean-state idempotence.
- **Important symbols/config:** Same pass sequence, no fix prompts, no modification banner, `Exit status is 0`.
- **Dependencies:** Same checker output contract as `expect.1`, plus prior successful repair.
- **Integration role:** Confirms remediation completeness: rerun should be clean and non-modifying.
- **Risks:** Also brittle to formatting/version shifts; false failures if summary text changes but behavior is correct.
- **Study notes:** The pair (`expect.1` then `expect.2`) encodes a “repair then verify clean” two-phase test pattern.

### `sources/base-system/e2fsprogs/tests/f_uninit_bad_free_inodes/image.gz`
- **Purpose:** Compressed filesystem fixture that reproduces the inode-count inconsistency scenario.
- **Important symbols/config:** Binary gzip payload (`image.gz`); no human-readable metadata in this snippet.
- **Dependencies:** Requires gzip decompression and whatever test runner invokes fsck against the extracted image.
- **Integration role:** Serves as the concrete corrupted-on-purpose input that drives `expect.1`/`expect.2` behavior.
- **Risks:** Opaque binary fixture can drift from expectations if regenerated with different tool versions/options; hard to review in diffs.
- **Study notes:** To deepen analysis, inspect with `file`, decompress, and examine superblock/group descriptors (e.g., via `dumpe2fs`/`debugfs`) to map exact corruption to expected messages.

### `sources/base-system/e2fsprogs/tests/f_uninit_bad_free_inodes/name`
- **Purpose:** Human-readable test description.
- **Important symbols/config:** `bad free inode count, but good checksum`.
- **Dependencies:** Likely consumed by test listing/reporting in harness scripts.
- **Integration role:** Clarifies intent: counters are bad while checksum validity avoids checksum-failure code paths.
- **Risks:** If fixture no longer matches this description, test intent becomes misleading.
- **Study notes:** This label explains why output focuses on free-inode repairs rather than checksum repair diagnostics.

