# Research: sources/base-system/shadow/tests/grouptools/gpasswd/17_gpasswd_change_member_list-no_gshadow_file/gpasswd.test

Source group: `group-005810-d2599f8be341`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/17_gpasswd_change_member_list-no_gshadow_file/config.txt`

### Purpose
Defines the test preconditions for a `gpasswd` scenario where group membership is edited while `/etc/gshadow` is absent.

### Important Symbols / Configuration
- Commented credentials:
  - `root` password: `rootF00barbaz`
  - `myuser` password: `myuserF00barbaz`
- State note: `user foo, in group users`

### Dependencies
- Consumed implicitly by the surrounding test harness/config setup (`change_config` from shared scripts).
- Relies on fixture files under `config/` and `data/` used by comparisons in the test script.

### Integration Role
Acts as human-readable fixture context for the test case directory, documenting expected account/group baseline before `gpasswd -M foo users`.

### Risks
- Mostly documentary; if stale versus actual fixture files, it can mislead debugging.
- Credentials in comments are test-only but still sensitive if reused elsewhere.

### Study Notes
- Correlate this file with `config/etc/*` and `data/group` to confirm the documented baseline matches actual applied fixtures.


## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/17_gpasswd_change_member_list-no_gshadow_file/gpasswd.test`

### Purpose
End-to-end regression test verifying `gpasswd -M` can update group members even when `/etc/gshadow` does not exist.

### Important Symbols / Configuration
- `set -e`: abort on first failing command.
- `log_start`, `log_status`: structured test logging.
- `save_config` / `change_config` / `restore_config`: test environment lifecycle.
- Exit trap:
  - Default trap marks `FAILURE` and restores config.
  - Cleared at end after explicit success.
- Core operation:
  - `rm -f /etc/gshadow`
  - `gpasswd -M foo users`
- Assertions:
  - `compare_file.pl config/etc/passwd /etc/passwd`
  - `compare_file.pl data/group /etc/group`
  - `compare_file.pl config/etc/shadow /etc/shadow`
  - `test ! -f /etc/gshadow`

### Dependencies
- Shared scripts:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
  - `../../../common/compare_file.pl`
- System tools/files: `gpasswd`, `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.
- Requires privileges to modify `/etc/*` in test environment.

### Integration Role
Validates compatibility behavior for systems lacking `gshadow`, ensuring `gpasswd` still correctly updates `/etc/group` without unintended edits to passwd/shadow data.

### Risks
- High impact if run outside isolated test env (writes real `/etc/*`).
- Assumes deterministic fixture application by `change_config`; hidden harness drift can cause false failures.
- Only checks one member-list target (`foo`), not broader edge cases (multiple users, nonexistent users/groups).

### Study Notes
- Good reference for shadow-suite patterns: setup/teardown discipline, fixture comparison strategy, explicit absence checks.
- Useful anchor test for `gpasswd` behavior when shadow-group metadata is missing.

