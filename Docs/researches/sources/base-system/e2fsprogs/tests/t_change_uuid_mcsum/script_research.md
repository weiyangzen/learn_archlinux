# Research: sources/base-system/e2fsprogs/tests/t_change_uuid_mcsum/script

Source group: `group-001928-2510583ab5a1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/e2fsprogs/tests/t_change_uuid_mcsum/expect`
- **Purpose:** Golden output for the `t_change_uuid_mcsum` test; defines exactly what log content is considered a pass.
- **Important symbols/configuration:** Hardcoded initial UUID `6b33f586-a183-4383-921d-30da3fef2e5c`, target UUID `a61be2e0-b3b8-4fbc-b2cd-d84b306b9731`, and expected `fsck returns 0`.
- **Dependencies:** Implicitly tied to output format produced by `dumpe2fs`-filtered lines and the test script’s logging text.
- **Integration role:** Used by `cmp -s $OUT $EXP` in the script as the pass/fail oracle.
- **Risks:** Brittle against output wording/format drift, localization, or tool-version changes; any extra/missing filtered line breaks exact match.
- **Study notes:** Although script filters for `Checksum seed:` or `UUID`, this expected file contains only `UUID` lines, implying checksum-seed output is not expected in this configuration.

## `sources/base-system/e2fsprogs/tests/t_change_uuid_mcsum/script`
- **Purpose:** End-to-end regression test validating UUID change on an ext filesystem created with `metadata_csum` (and explicitly without `metadata_csum_seed`), then verifying fsck cleanliness.
- **Important symbols/configuration:**  
  - `test_description="change uuid on a metadata-csum"`  
  - Creates 512 KiB image: `dd ... bs=1k count=512`  
  - Filesystem creation: `$MKE2FS -O metadata_csum,^metadata_csum_seed -U <old-uuid> -F $TMPFILE`  
  - UUID mutation: `$TUNE2FS -U <new-uuid> $TMPFILE`  
  - Verification filter: `$DUMPE2FS ... | $EGREP '(Checksum seed:|UUID)'`  
  - Health check: `$FSCK $FSCK_OPT -fy $TMPFILE`, records exit code.
- **Dependencies:** Shell test harness variables/tools (`$TMPFILE`, `$test_name`, `$test_dir`, `$MKE2FS`, `$DUMPE2FS`, `$EGREP`, `$TUNE2FS`, `$FSCK`, `$FSCK_OPT`, `$DIFF_OPTS`), plus `cmp`/`diff`.
- **Integration role:** Produces `$OUT`, compares with `expect`, then emits harness-style success/failure markers (`$test_name.ok` or `$test_name.failed`).
- **Risks:**  
  - Exact-text comparison is fragile to benign output changes.  
  - Script suppresses command stdout/stderr, so root-cause signals are reduced on failure.  
  - Relies on environment-provided tool paths/options; misconfiguration can cause false failures.
- **Study notes:** Trap cleanup (`TMPFILE` and config) prevents residue; pass criterion is strict byte-for-byte log match, not individual command exit checks except fsck logging.

