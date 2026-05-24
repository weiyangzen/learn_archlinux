# Research: sources/base-system/shadow/tests/passwd/16_passwd_-S-a_root/passwd.test

Source group: `group-006880-52b24a3ec804`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/passwd/16_passwd_-S-a_root/passwd.test`

### Purpose
Validates that `passwd -S -a` (status report for all accounts) works when run as root, and that the command is read-only with respect to account databases.

### Important symbols / configuration
- `set -e`: fail fast on any command error.
- `cd $(dirname $0)`: runs relative to test directory.
- Sourced helpers:
  - `../../common/config.sh`
  - `../../common/log.sh`
- Logging lifecycle:
  - `log_start "$0" ...`
  - `log_status "$0" "SUCCESS"` / `"FAILURE"`
- Environment management:
  - `save_config`, `change_config`, `restore_config`
  - `trap '... restore_config' 0` ensures cleanup on exit/failure.
- Output expectations:
  - Captures command output to `tmp/passwd.out`.
  - Compares with golden file: `diff -au data/passwd.out tmp/passwd.out`.

### Dependencies
- External command: `passwd` with `-S -a` support.
- Perl helper: `../../common/compare_file.pl`.
- Baseline files:
  - `data/passwd.out`
  - `config/etc/{passwd,group,shadow,gshadow}`.
- Writable `tmp/` directory for output artifact.

### Integration role
Part of the shadow test suite for `passwd`; this case checks reporting behavior for root and asserts no mutation of `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` after execution.

### Risks / fragility
- Golden-output diff is sensitive to formatting/localization differences in `passwd -S -a`.
- Assumes stable account fixture content and ordering.
- Uses relative paths; running outside expected directory layout will fail.
- Cleanup depends on helper correctness; trap clears only at successful end.

### Study notes
- Pattern is a standard harness: setup fixture -> run command -> compare output -> verify no file drift -> teardown.
- Strong signal that `passwd -S -a` is expected to be informational only in this suite.
- Useful reference for writing additional non-mutating command tests in same framework.

