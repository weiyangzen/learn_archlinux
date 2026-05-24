# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/05_chpasswd_error_no_password/chpasswd.test

Source group: `group-007574-79972d821b52`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/05_chpasswd_error_no_password/chpasswd.test`

### Purpose
Negative-path integration test for `chpasswd` (PAM variant): verifies failure behavior when one input line lacks a password (`lp` without `:password`) while another line is valid (`nobody:test`).

### Important symbols / configuration
- `set -e`: aborts on unexpected command failures; script manually captures expected `chpasswd` failure with `&& exit 1 || { status=$?; }`.
- `log_start`, `log_status`: structured test logging from shared helpers.
- `save_config` / `change_config` / `restore_config`: test fixture setup/teardown around system account files.
- `trap 'log_status ... "FAILURE"; restore_config' 0`: ensures cleanup and failure logging on any early exit.
- Error golden file: compares `tmp/chpasswd.err` to `data/chpasswd.err` via `diff -au`.
- File integrity checks: `compare_file.pl` validates `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` against expected snapshots.

### Dependencies
- Shared test libs:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
  - `../../../common/compare_file.pl`
- External commands/utilities:
  - `chpasswd`, `diff`, `cat`, POSIX shell builtins.
- Test data/config dirs:
  - `data/chpasswd.err`, `data/shadow`, `config/etc/*`, `tmp/`.

### Integration role
Guards atomic/error handling in shadow’s `chpasswd` tooling tests: when malformed mixed input is supplied, command must return exit status `1`, emit expected error text, and avoid unintended mutations to account databases (except expected baseline `shadow` state for this scenario).

### Risks / fragility
- Exact stderr text comparison can be brittle across locale/PAM/version changes.
- Assumes deterministic `chpasswd` exit code `1` for this failure class.
- Writes/reads real `/etc/*` paths; depends on test harness isolation and privilege model.
- Trap-on-exit (`0`) pattern is robust but can mask nuanced failure sources unless logs are preserved.

### Study notes
- The `&& exit 1 || { status=$?; }` pattern is deliberate under `set -e` to treat command failure as expected test data.
- Test validates both behavioral contract (status + message) and side-effect safety (critical system files unchanged).
- “PAM” in path suggests this belongs to PAM-enabled behavior matrix; compare with non-PAM sibling tests for differences in stderr/exit semantics.

