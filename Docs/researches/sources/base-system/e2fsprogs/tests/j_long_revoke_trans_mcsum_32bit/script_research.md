# Research: sources/base-system/e2fsprogs/tests/j_long_revoke_trans_mcsum_32bit/script

Source group: `group-001846-ee4e15a54d9b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/tests/j_long_revoke_trans_mcsum_32bit/expect`
- **Purpose:** Golden output for a journal/recovery regression test on an ext4 image built as **32-bit + metadata checksum** (`^64bit, metadata_csum`), validating long revoke transactions and clean recovery.
- **Important symbols/configuration:**  
  - Creation warning confirms `64bit` is disabled and checksum strength is reduced.  
  - Journal feature transition is validated: initially `(none)`, later `journal_incompat_revoke journal_checksum_v3`.  
  - `debugfs logdump -c` is expected to show a long run of sequence `1` descriptor blocks, then sequence `2` revoke-table blocks, then commit, then journal end.
  - Two `fsck` runs must end with `Exit status is 0`.
- **Dependencies:** Output format from `mke2fs`, `e2fsck`, `dumpe2fs`, and `debugfs` must match expected wording/order (after filtering).
- **Integration role:** Acts as strict comparator target for the test script’s generated log (`cmp -s`), so it defines pass/fail semantics.
- **Risks:** Highly brittle to tool output wording/ordering changes; large block-by-block expectations can fail on minor journal logging format changes even if behavior is correct.
- **Study notes:** The core behavioral assertion is not just “fsck succeeds,” but that revoke-table records are emitted in a long second transaction and replay still yields a clean filesystem.

### `sources/base-system/e2fsprogs/tests/j_long_revoke_trans_mcsum_32bit/name`
- **Purpose:** Human-readable test descriptor: “revoked trans nuking free space 32bit,mcsum”.
- **Important symbols/configuration:** Encodes scenario tags in plain text: revoke transaction behavior, free-space overwrite pattern, 32-bit filesystem, metadata checksums.
- **Dependencies:** Consumed by the test harness as `$test_description` for reporting.
- **Integration role:** Improves diagnosability in batch test output (`ok/failed` lines).
- **Risks:** Informal phrasing (“nuking”) is concise but ambiguous for newcomers.
- **Study notes:** Name aligns with script behavior (`jw -b 260-4356 /dev/zero` and revoke workflow).

### `sources/base-system/e2fsprogs/tests/j_long_revoke_trans_mcsum_32bit/script`
- **Purpose:** End-to-end harness to create a specific ext4 image, force journal writes/revokes via `debugfs`, run `fsck` before/after recovery, normalize output, and compare to expected log.
- **Important symbols/configuration:**  
  - `-O ^64bit,has_journal,metadata_csum` with `-b 1024` and 524288 blocks defines the test matrix.  
  - `FSCK_OPT=-fy` and explicit `$FSCK -fy -N test_filesys` enforce non-interactive repair/check.  
  - `debugfs` command script sequence (`jo -c`, `jw -b`, `jc`, `jo`, `jw -r`, `jc`) drives transaction + revoke behavior.  
  - `filter.sed` sanitizes volatile paths before compare.
- **Dependencies:** Requires `$DEBUGFS_EXE`, `$MKE2FS`, `$FSCK`, `$DUMPE2FS`, `sed`, `cmp`, `diff`, optional `gunzip`, optional `$JOURNAL_DUMP_DIR` write access.
- **Integration role:** Standard e2fsprogs test pattern: produce `$OUT`, compare against `expect`, emit `.ok` or `.failed` artifact.
- **Risks:**  
  - Possible variable bug: `gunzip ... > $EXP1` while `EXP=$test_name.tmp`; if `expect.gz` path is used, this looks inconsistent and may break comparison input.  
  - Hardcoded journal block range `260-4356` assumes specific layout from earlier mkfs parameters; changes in allocator behavior could invalidate expectations.
  - Strict text compare makes test sensitive to benign message changes.
- **Study notes:** This test validates journal semantics under constrained checksum mode (32-bit FS) and ensures revoke-heavy operations do not corrupt free-space accounting after replay.

