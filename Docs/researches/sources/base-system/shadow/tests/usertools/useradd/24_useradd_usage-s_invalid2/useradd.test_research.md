# Research: sources/base-system/shadow/tests/usertools/useradd/24_useradd_usage-s_invalid2/useradd.test

Source group: `group-007789-b03625a59765`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/24_useradd_usage-s_invalid2/config.txt`

### Purpose
Defines the pre-test account/group state used by this test case. It documents intended fixture conditions, including deliberately uneven `/etc/group` vs `/etc/gshadow` memberships.

### Important symbols / configuration
- Comments include known passwords for test principals (`root`, `myuser`) and note no testsuite password.
- Describes `user foo` with mixed membership/admin relationships:
  - Membership only in `/etc/group` for `users`
  - Membership only in `/etc/gshadow` for `tty`
  - Regular membership/admin combinations for `floppy`, `disk`, `fax`, `cdrom`
  - `cdrom` noted as only in `/etc/gshadow`

### Dependencies
- Consumed indirectly by test harness setup (`change_config` / fixture population), not executed directly.

### Integration role
- Provides baseline file content the test later compares against live system files to ensure `useradd` failure path does not mutate account databases.

### Risks
- Fixture intentionally contains cross-file inconsistencies; if harness normalization changes, comparisons may fail unexpectedly.
- Password hints in plaintext comments are sensitive if reused outside isolated test environments.

### Study notes
- Useful to understand expected “no side effects” assertions after invalid `useradd` invocation.
- Cross-check with generated `config/etc/{passwd,group,shadow,gshadow}` when debugging fixture drift.

---

## FILE: `sources/base-system/shadow/tests/usertools/useradd/24_useradd_usage-s_invalid2/useradd.test`

### Purpose
Verifies `useradd` error handling for an invalid `-s` argument containing a newline, and confirms no account database files are changed.

### Important symbols / configuration
- `set -e`: fail-fast script behavior.
- Harness imports:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle controls:
  - `save_config`, `change_config`, `restore_config`
  - `trap 'log_status ... FAILURE; restore_config' 0` for cleanup on exit/failure.
- Core test action:
  - `useradd -s '/home/no\nbody' nobody` with stderr redirected to `tmp/usage.out`.
  - Expects command failure and captures `$status`.
- Assertions:
  - Exit status must be `3`.
  - stderr must match golden output `data/usage.out` via `diff -au`.
  - `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` must match fixture files via `compare_file.pl`.

### Dependencies
- Runtime binary: `useradd`.
- Test harness scripts/functions (`config.sh`, `log.sh`).
- Golden output file: `data/usage.out`.
- Comparator utility: `../../../common/compare_file.pl`.
- Writable `tmp/` directory.

### Integration role
- Negative-path regression test in `shadow` usertools suite ensuring CLI validation behavior (status + usage message) and transactional safety (no file mutation).

### Risks
- Exit code expectation (`3`) is implementation-specific; upstream behavior changes will break test.
- Usage text diff is brittle to wording/format updates or localization changes.
- Newline-in-argument behavior may vary if shell quoting/portability assumptions differ.

### Study notes
- This is primarily a contract test for interface/error semantics, not functional account creation.
- If failing, inspect `tmp/usage.out` first, then verify whether failure is message drift vs unintended file writes.

