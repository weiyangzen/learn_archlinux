# Research: sources/base-system/shadow/tests/grouptools/gpasswd/58_gpasswd_remove_user_from_group-not_gshadow_member/gpasswd.test

Source group: `group-005965-60ffcf4a451e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/58_gpasswd_remove_user_from_group-not_gshadow_member/config.txt`

- **Purpose**: Defines test scenario assumptions for `gpasswd -d` behavior when removing `foo` from `users`, specifically when `foo` is not present in `gshadow` membership.
- **Important symbols/configuration**:
  - Commented credential hints: root and `myuser` test passwords.
  - Scenario note: `user foo, in group users`.
- **Dependencies**: Indirectly consumed by the test harness via shared config tooling (`change_config`/fixture setup), not executed directly.
- **Integration role**: Serves as human-readable fixture metadata for this case in the `shadow` grouptools test suite.
- **Risks**:
  - Ambiguity: file is descriptive only; actual fixture state lives elsewhere, so drift between note and real fixture data is possible.
  - Storing password hints in repo comments can normalize insecure patterns, even if this is test-only.
- **Study notes**:
  - Verify where `change_config` materializes `/etc/{passwd,group,shadow,gshadow}` for this case.
  - Confirm whether `foo` is intentionally absent from `gshadow` but present in `/etc/group` at setup time.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/58_gpasswd_remove_user_from_group-not_gshadow_member/gpasswd.test`

- **Purpose**: End-to-end regression test for `gpasswd -d foo users` ensuring consistent account database state when target user is removed from a group despite not being a `gshadow` member.
- **Important symbols/configuration**:
  - `set -e`: fail-fast behavior.
  - Sources shared harness scripts:
    - `../../../common/config.sh`
    - `../../../common/log.sh`
  - Lifecycle helpers: `save_config`, `change_config`, `restore_config`, `log_start`, `log_status`.
  - Exit trap: `trap '...FAILURE...restore_config' 0` guarantees cleanup on any early exit.
  - Verification commands:
    - `compare_file.pl config/etc/passwd /etc/passwd`
    - `compare_file.pl data/group /etc/group`
    - `compare_file.pl config/etc/shadow /etc/shadow`
    - `compare_file.pl config/etc/gshadow /etc/gshadow`
- **Dependencies**:
  - Runtime tools: `sh`, `gpasswd`, Perl comparator script.
  - Test fixture files under `config/` and `data/`.
  - Privileged/system-like environment where `/etc/*` can be swapped/controlled by harness.
- **Integration role**: One case in the shadow `grouptools/gpasswd` matrix; validates no unintended modifications outside expected group file changes.
- **Risks**:
  - Status text inconsistency: message says `group bin` while command uses `users`; can mislead debugging.
  - Grammar/log wording is noisy (`remove an user to a group`) and may reduce clarity in bulk CI logs.
  - Strong reliance on exact file comparisons can be brittle if fixture generation or platform defaults vary.
- **Study notes**:
  - Inspect expected delta in `data/group` vs initial fixture to confirm whether behavior should be no-op or cleanup.
  - Review sibling test cases in same directory to understand coverage boundaries (e.g., user present in `gshadow`, nonexistent user/group, permissions).

