# Research: sources/base-system/shadow/tests/passwd/08_passwd_-u_root_unlock_account/passwd.test

Source group: `group-006856-8bc6d2c9f196`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/passwd/08_passwd_-u_root_unlock_account/passwd.test`

### Purpose
Validates that running `passwd -u foo` as root unlocks `foo`’s password and produces the expected CLI output, without unintended changes to unrelated account databases.

### Important symbols and configuration
- `set -e`: aborts on first failing command.
- `. ../../common/config.sh` and `. ../../common/log.sh`: imports shared test helpers.
- `log_start`, `log_status`: standardized test logging.
- `save_config` / `change_config` / `restore_config`: snapshot, install test fixtures, and restore system state.
- `trap 'log_status "$0" "FAILURE"; restore_config' 0`: exit trap to restore config and mark failure unless cleared.
- Golden files:
  - `data/passwd.out` for expected `passwd` output text.
  - `data/shadow` for expected resulting `/etc/shadow`.
  - `config/etc/{passwd,group,gshadow}` for expected unchanged files.

### Dependencies
- System command: `passwd` (must support `-u` unlock).
- Perl helper: `../../common/compare_file.pl`.
- Writable/readable `tmp/` and fixture directories.
- Privileged execution context (touches `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`).

### Integration role
Part of the `shadow` passwd test suite; specifically checks root unlock behavior and validates both user-facing output and full account DB state post-operation.

### Risks / fragility
- Output diff can fail on distro/version/localization changes in `passwd` messages.
- Requires careful fixture isolation; real `/etc/*` mutation risk if setup/teardown breaks.
- Assumes `foo` exists in the prepared fixture state.
- Exit trap reports `FAILURE` by default; success path must explicitly clear trap (which it does).

### Study notes
- This test is both behavioral (`passwd -u` message) and state-based (file-level invariants).
- Compare expected file policy:
  - `/etc/shadow` should change to unlocked target state.
  - `/etc/passwd`, `/etc/group`, `/etc/gshadow` should remain fixture-equivalent.

