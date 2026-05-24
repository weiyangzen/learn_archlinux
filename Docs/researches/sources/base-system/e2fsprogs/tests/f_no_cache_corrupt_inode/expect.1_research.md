# Research: sources/base-system/e2fsprogs/tests/f_no_cache_corrupt_inode/expect.1

Source group: `group-001757-be08e4c3ffcf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/e2fsprogs/tests/f_no_cache_corrupt_inode/expect.1`

- **Purpose**
  - Golden output for the first `e2fsck` pass in this regression case.
  - Confirms detection and repair prompt for a bad inode checksum (`Inode 12 ... checksum does not match inode. Fix? yes`), plus expected non-zero exit (`Exit status is 1`) when modifications are made.

- **Important symbols/configuration**
  - References fsck phase flow (`Pass 1` ... `Pass 5`), which acts as a behavioral signature.
  - Encodes expected device label `test_filesys` and post-run summary line.
  - Exit code `1` is semantically important: filesystem errors were found and fixed.

- **Dependencies**
  - Consumed by shared harness `tests/run_e2fsck` as `EXP1` (via `cmp`/`diff` against first run log).
  - Depends on `filter.sed` normalization in harness before comparison.

- **Integration role**
  - First-half oracle in a two-pass regression: first run should repair corruption and report modification.
  - Works with `image.gz` fixture and `expect.2` to validate idempotent repair behavior.

- **Risks**
  - Brittle to output text changes in `e2fsck` (wording/order/format).
  - Could fail across versions/locales if filter rules do not normalize enough.

- **Study notes**
  - Key invariant: checksum failure must be detected on pass 1 and repaired, not silently ignored.

---

### FILE: `sources/base-system/e2fsprogs/tests/f_no_cache_corrupt_inode/expect.2`

- **Purpose**
  - Golden output for second `e2fsck` run after repair.
  - Verifies clean follow-up run with `Exit status is 0` and no repeated inode-checksum complaint.

- **Important symbols/configuration**
  - Same pass sequence and summary footprint as first run, but without modification banner and without checksum mismatch line.
  - Exit code `0` is the critical post-repair invariant.

- **Dependencies**
  - Loaded by `tests/run_e2fsck` as `EXP2` and compared with second run output.

- **Integration role**
  - Completes regression assertion: first run repairs; second run is clean.
  - Ensures “do not cache bad inode state” behavior is effectively validated by absence of recurring corruption report.

- **Risks**
  - Also sensitive to diagnostic text drift.
  - If harness options change (interactive/fix flags), expected transcript may desync.

- **Study notes**
  - This file is the idempotence check; together with `expect.1`, it proves repair persistence across runs.

---

### FILE: `sources/base-system/e2fsprogs/tests/f_no_cache_corrupt_inode/image.gz`

- **Purpose**
  - Compressed test fixture containing a deliberately corrupted ext filesystem image used as fsck input.

- **Important symbols/configuration**
  - Gzip metadata indicates original size `2097152` bytes (2 MiB).
  - Decompressed content identifies as `Linux rev 1.0 ext2 filesystem` (with large/huge file features).

- **Dependencies**
  - Default input image for `tests/run_e2fsck` (`IMAGE=$test_dir/image.gz` when unset).
  - Requires `gunzip` in harness path.

- **Integration role**
  - Provides reproducible corruption state that triggers inode checksum verification path targeted by this regression.
  - Foundation artifact that makes `expect.1`/`expect.2` meaningful.

- **Risks**
  - Binary fixture opacity: corruption intent is not self-documenting unless paired with `name` and expected logs.
  - Regeneration with different mkfs/fs feature defaults could alter fsck transcript and break expectations.

- **Study notes**
  - Treat as canonical corpus input; avoid modifying unless intentionally rebaselining expected outputs with `testend` workflow.

---

### FILE: `sources/base-system/e2fsprogs/tests/f_no_cache_corrupt_inode/name`

- **Purpose**
  - Human-readable test description: `don't cache inodes that fail checksum verification`.

- **Important symbols/configuration**
  - Serves as concise requirement statement for the regression scenario.

- **Dependencies**
  - Used by test harness/reporting tooling to label the testcase in output summaries.

- **Integration role**
  - Connects opaque fixture and transcript files to the intended bug class (inode checksum failure caching behavior).

- **Risks**
  - Minimal technical detail; alone it does not explain mechanism or reproduction steps.

- **Study notes**
  - Use this line as the semantic anchor when mapping this testcase to historical bug fixes around inode cache invalidation after checksum failure.

