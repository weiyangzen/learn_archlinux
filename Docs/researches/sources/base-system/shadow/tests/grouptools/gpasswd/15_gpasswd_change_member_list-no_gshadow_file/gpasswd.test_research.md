# Research: sources/base-system/shadow/tests/grouptools/gpasswd/15_gpasswd_change_member_list-no_gshadow_file/gpasswd.test

Source group: `group-005802-f5818e9bacf9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/15_gpasswd_change_member_list-no_gshadow_file/config.txt`

- **Purpose**: Declares the scenario preconditions for the test case: a user `foo` exists and is a member of group `users`, with no testsuite password setup.
- **Important symbols/configuration**:
  - Commented credential hints (`root`, `myuser`) appear to document fixture defaults used by the broader test harness.
  - The key fixture statement is: `user foo, in group users`.
- **Dependencies**: Consumed indirectly by test setup tooling (not shown here) that materializes expected account/group state before `gpasswd.test` runs.
- **Integration role**: Acts as fixture metadata for this specific `gpasswd` regression scenario (member list update when `/etc/gshadow` is absent).
- **Risks / edge cases**:
  - If fixture interpretation differs across environments, `foo`/`users` assumptions may fail and invalidate the test intent.
  - Credential comments may become stale if harness defaults change.
- **Study notes**:
  - Keep in mind this file is declarative context, not executable logic.
  - The explicit `foo -> users` relation is central to expected `/etc/group` output checks.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/15_gpasswd_change_member_list-no_gshadow_file/gpasswd.test`

- **Purpose**: Verifies `gpasswd -M foo users` works when `/etc/gshadow` does not exist, and only intended account database files change.
- **Important symbols/configuration**:
  - `set -e`: fail-fast behavior.
  - Sources shared helpers: `../../../common/config.sh` and `../../../common/log.sh`.
  - Lifecycle calls: `save_config`, `change_config`, `restore_config`.
  - Failure trap: `trap 'log_status "$0" "FAILURE"; restore_config' 0`.
  - Core action: `rm -f /etc/gshadow` then `gpasswd -M foo users`.
  - Assertions via `compare_file.pl`:
    - `/etc/passwd` equals `config/etc/passwd`
    - `/etc/group` equals `data/group`
    - `/etc/shadow` equals `config/etc/shadow`
    - `/etc/gshadow` must not exist (`test ! -f /etc/gshadow`)
- **Dependencies**:
  - Test harness scripts (`config.sh`, `log.sh`) and Perl comparator (`compare_file.pl`).
  - System tools/files: `gpasswd`, `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.
- **Integration role**: A focused grouptools test in the shadow suite, guarding behavior for systems lacking `gshadow`.
- **Risks / edge cases**:
  - Directly mutates `/etc/*`; requires strict fixture isolation and reliable restoration.
  - Assumes `gpasswd` should not recreate `gshadow` in this path; behavior changes upstream could break test expectations.
  - Trap uses EXIT (`0`) and is cleared at end; premature exits rely on correct helper robustness.
- **Study notes**:
  - This test checks both **functional outcome** (group member list update) and **non-regression constraints** (no unintended passwd/shadow changes, no gshadow creation).
  - `data/group` is the primary expected-state artifact for validating the `-M` operation in this scenario.

