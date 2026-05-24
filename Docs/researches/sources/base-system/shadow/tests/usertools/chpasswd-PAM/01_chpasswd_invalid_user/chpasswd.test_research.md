# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/01_chpasswd_invalid_user/chpasswd.test

Source group: `group-007558-3aa5a1eb1201`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/01_chpasswd_invalid_user/chpasswd.test`

**Purpose**
- Regression/behavior test for `chpasswd` (PAM path): verifies failure when at least one target user does not exist (`foooo`).
- Ensures partial update semantics are as expected by checking resulting `/etc/shadow` content against a fixture.

**Important symbols and configuration**
- `set -e`: aborts on unhandled command failures.
- Sourced helpers:
  - `../../../common/config.sh` (`save_config`, `change_config`, `restore_config`)
  - `../../../common/log.sh` (`log_start`, `log_status`)
- Exit trap:
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0` for cleanup/failure logging.
  - Cleared at end via `trap '' 0` after success path.
- Core assertion flow:
  - Feeds 3 entries to `chpasswd` (`nobody`, `lp`, `foooo`).
  - Captures nonzero exit status via `... | chpasswd ... && exit 1 || { status=$?; }`.
  - Asserts `status == 1`.
  - Verifies stderr exactly with `diff -au data/chpasswd.err tmp/chpasswd.err`.
  - Verifies system files with `compare_file.pl` against fixtures.

**Dependencies**
- Runtime tools: `chpasswd`, `diff`, shell utilities, Perl (`compare_file.pl`).
- Test fixtures: `data/chpasswd.err`, `data/shadow`, `config/etc/{passwd,group,gshadow}`.
- Environment assumptions: writable test environment touching `/etc/{passwd,group,shadow,gshadow}` (typically isolated/root test harness).

**Integration role**
- Part of `shadow` test suite under `usertools/chpasswd-PAM`, specifically invalid-user negative-path coverage.
- Confirms both interface contract (exit code + message) and side effects (account DB state) for PAM-backed password updates.

**Risks / fragility**
- Exact stderr diff is locale/version/PAM-message sensitive.
- Assumes `nobody` and `lp` exist in baseline fixtures/environment.
- Direct `/etc/*` checks make test sensitive to host contamination if isolation is weak.
- Shell status-capture idiom under `set -e` is subtle; behavior depends on command-chain semantics.

**Study notes**
- Good example of “negative test + filesystem state validation” rather than exit code only.
- Demonstrates robust cleanup pattern: save state, mutate, trap restore, explicit success teardown.
- The script intentionally checks that valid users may still be processed while command overall fails due to one invalid user (validated via `data/shadow`).

