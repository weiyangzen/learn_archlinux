# Research: sources/base-system/e2fsprogs/tests/d_xattr_edits/script

Source group: `group-001591-042b0c6b1d7d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/e2fsprogs/tests/d_xattr_edits/expect`

### Purpose
Golden output for the `debugfs` extended-attribute edit test. It defines the exact command transcript and expected stderr/stdout/status behavior.

### Important Symbols / Configuration
- Verifies `debugfs` xattr commands on `/`:
  - `ea_set`, `ea_list`, `ea_get`, `ea_rm`
  - file-based forms: `ea_set -f`, `ea_get -f`
- Uses a 1 KiB block ext filesystem image (`mke2fs -b 1024 ... 512`).
- Confirms `e2fsck -yf -N` completes cleanly at end.

### Dependencies
- Output shape depends on `debugfs`, `mke2fs`, `e2fsck`, and the test harness filter behavior.
- Depends on exact wording for missing key errors (`Extended attribute key not found...`).

### Integration Role
- Final comparator target for `cmp -s $OUT $EXP` in the test script.
- Serves as regression oracle for xattr mutation/readback and post-mutation fsck integrity.

### Risks
- Brittle to wording/format changes in tool output or localization.
- Includes exact attribute lengths and printed formatting, so small behavioral/output changes can fail test without semantic breakage.

### Study Notes
- Missing-key operations (`ea_get / nosuchea`, `ea_rm / nosuchea`) are expected to still end with status 0 in this flow.
- Large attribute path validates both inline display and round-trip file export/import.

---

## FILE: `sources/base-system/e2fsprogs/tests/d_xattr_edits/name`

### Purpose
Human-readable test description string: “edit extended attributes in debugfs”.

### Important Symbols / Configuration
- Single-line metadata consumed by test harness (`$test_description`).

### Dependencies
- Depends on harness conventions for `name` files.

### Integration Role
- Used in pass/fail console lines (e.g., `...: ok` / `...: failed`) from the script.

### Risks
- Minimal; mainly consistency/readability concern.

### Study Notes
- Confirms test intent is specifically debugfs xattr edit coverage, not generic xattr API testing.

---

## FILE: `sources/base-system/e2fsprogs/tests/d_xattr_edits/script`

### Purpose
Executable test driver that creates a filesystem image, performs xattr operations via `debugfs`, validates output against `expect`, and checks filesystem consistency with `e2fsck`.

### Important Symbols / Configuration
- Guard:
  - `if ! test -x $DEBUGFS_EXE` → skip test cleanly.
- Key vars:
  - `OUT`, `EXP`, `TEST_DATA`, `VERIFY_DATA`, `VERIFY_FSCK_OPT=-yf`.
- Filesystem setup:
  - zeroed image via `dd`, then `$MKE2FS -Fq -b 1024 $TMPFILE 512`.
- Xattr operations:
  - set/list/get/remove both small and larger values.
  - file-backed set/get (`ea_set -f`, `ea_get -f`) plus `diff -u` data round-trip.
- Finalization:
  - `sed -f $cmd_dir/filter.sed` normalizes output.
  - `cmp -s $OUT $EXP` determines pass/fail.
  - cleanup and `.ok`/`.failed` artifact creation.

### Dependencies
- Tools: `dd`, `mke2fs`, `debugfs`, `e2fsck` (`$FSCK`), `sed`, `diff`, `cmp`.
- Harness-provided env: `$test_name`, `$test_description`, `$test_dir`, `$cmd_dir`, `$TMPFILE`, `$DIFF_OPTS`, tool path vars.

### Integration Role
- End-to-end regression test in e2fsprogs test suite for debugfs xattr editing semantics and filesystem health after edits.

### Risks
- Output-format sensitivity mitigated partly by `filter.sed`, but still susceptible to upstream message changes.
- Assumes consistent command exit statuses (notably missing-xattr cases returning 0 here).
- Hardcoded sizes/strings may miss edge conditions (very large xattrs, namespace restrictions, non-root inode targets).

### Study Notes
- Test is intentionally transcript-driven; behavior validation is mostly textual plus one binary content diff and fsck health check.
- Cleanup removes temp artifacts before compare result reporting, so diagnostics rely on saved `.failed` diff output.

