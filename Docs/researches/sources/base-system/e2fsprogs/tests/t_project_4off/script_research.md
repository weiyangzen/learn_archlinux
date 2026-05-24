# Research: sources/base-system/e2fsprogs/tests/t_project_4off/script

Source group: `group-001955-a21988c887f9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/e2fsprogs/tests/t_project_4off/name`

### Purpose
Human-readable test description: verifies disabling project quota via `tune2fs -Q` option.

### Important symbols/configuration
- Text: `disable project using tune2fs -Q option`
- Acts as metadata for test reporting/UI, not executable logic.

### Dependencies
- Consumed by the e2fsprogs test harness conventions (`name`/`script` pairing).

### Integration role
- Labels the paired `script` test case in output and logs.

### Risks
- Minimal; risk is only mismatch between description wording and script behavior if script changes over time.

### Study notes
- Confirms this test targets quota/project feature toggling specifically through `-Q` (quota controls), not generic feature-bit toggling.

---

## `sources/base-system/e2fsprogs/tests/t_project_4off/script`

### Purpose
End-to-end regression test:
1. Create ext filesystem with `quota,project` enabled.
2. Disable project quota via `tune2fs -Q ^prj`.
3. Run `e2fsck` and expect clean success.

### Important symbols/configuration
- `FSCK_OPT=-yf`: force check and auto-answer yes.
- `QUOTA` gate: skips test unless quota support is enabled (`QUOTA=y`).
- Harness-provided vars: `$MKE2FS`, `$TUNE2FS`, `$FSCK`, `$TMPFILE`, `$test_name`, `$test_description`.
- Filesystem creation args:
  - `-I 256`, `-b 4096`
  - `-O quota,project`
  - image size `100` (test blocks; exact unit depends on `mke2fs` defaults/harness usage).
- Logging:
  - stdout/stderr redirected to `$test_name.log`
  - failure marker in `$test_name.failed`
  - success marker `$test_name.ok`

### Dependencies
- External tools: `mke2fs`, `tune2fs`, `e2fsck`.
- Test framework semantics for skip/pass/fail and environment variables.
- Kernel/userspace support for quota/project features during image operations.

### Integration role
- Negative/transition coverage in quota test matrix: validates “project on at mkfs” then “project off via tune2fs” path still fsck-clean.
- Produces standardized artifacts (`.log`, `.ok`, `.failed`) used by automated test runners.

### Risks
- Message inconsistency: on tune2fs failure, text says `tune2fs -O ^project failed` though command uses `-Q ^prj`.
- Final failure message says `with project enabled failed` even though test disables project quota.
- Unquoted shell vars (`$TMPFILE`, `$test_name`) could break on spaces/special chars (usually controlled in harness).
- `rm -f $TMPFILE` only runs on success path; early returns leave temp image behind unless harness cleans up.

### Study notes
- Key behavior under test is quota subsystem state change (`-Q ^prj`) plus post-change filesystem consistency check.
- Skip logic indicates this test is environment-conditional, so absence of execution does not imply pass/fail in unsupported setups.

