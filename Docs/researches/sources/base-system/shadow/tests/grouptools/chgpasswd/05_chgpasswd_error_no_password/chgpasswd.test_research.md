# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/05_chgpasswd_error_no_password/chgpasswd.test

Source group: `group-005668-1d836c06288f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/chgpasswd/05_chgpasswd_error_no_password/chgpasswd.test`

### Purpose
Negative test for `chgpasswd`: verifies command fails when an input record does not provide a password field, and confirms no account database files are modified.

### Important symbols / configuration
- `set -e`: aborts on unexpected command failures.
- `log_start`, `log_status` (from `common/log.sh`): structured test logging.
- `save_config`, `change_config`, `restore_config` (from `common/config.sh`): snapshot/redirect account DB state for isolated testing.
- `trap 'log_status ... "FAILURE"; restore_config' 0`: default exit handler to mark failure + restore state unless explicitly cleared.
- Test input:
  - `nogroup:test`
  - `disk`  ← malformed/no password separator-value pair expected by `chgpasswd`.
- Captures stderr to `tmp/chgpasswd.err`, expects non-zero exit and specifically `status=1`.
- `diff -au data/chgpasswd.err tmp/chgpasswd.err`: validates exact expected error text.
- `compare_file.pl` checks `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` unchanged vs fixtures in `config/etc/*`.

### Dependencies
- Shell helpers: `../../../common/config.sh`, `../../../common/log.sh`.
- Comparator: `../../../common/compare_file.pl`.
- System/tool under test: `chgpasswd`.
- Golden stderr fixture: `data/chgpasswd.err`.

### Integration role
Part of shadow suite’s `grouptools/chgpasswd` error-path coverage. It enforces transactional behavior: malformed batch input must fail and leave auth/group files intact.

### Risks / edge observations
- Assertions rely on exact stderr text (`diff`), which can be brittle across localization/message wording changes.
- Uses fixed expectation `status == 1`; upstream behavior changes to exit codes would fail test even if failure semantics remain.
- `set -e` with `cmd && exit 1 || { status=$?; }` is intentional but subtle; maintainers need to preserve this control-flow pattern.

### Study notes
- Good example of failure-path testing with state integrity checks.
- Shows common shadow test pattern: `save_config`/`change_config`/`restore_config` + trap-guarded cleanup.
- Demonstrates validating both behavior (exit/error) and side effects (no file mutation).

