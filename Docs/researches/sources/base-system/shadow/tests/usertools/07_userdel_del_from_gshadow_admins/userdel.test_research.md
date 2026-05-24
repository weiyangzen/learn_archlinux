# Research: sources/base-system/shadow/tests/usertools/07_userdel_del_from_gshadow_admins/userdel.test

Source group: `group-007334-2a8823ea95a4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/usertools/07_userdel_del_from_gshadow_admins/config.txt`
- **Purpose**: Human-readable test scenario summary for case `07_userdel_del_from_gshadow_admins`.
- **Important symbols/configuration**: Declares two starting facts:
  - user `foo` is an **admin** of group `users` in `/etc/gshadow`.
  - user `foo` is also a **member** of `users` in `/etc/group`.
- **Dependencies**: Indirectly tied to fixture files under `config/etc/*` and expected outputs under `data/*`; this text itself is metadata, not executable.
- **Integration role**: Documents the exact precondition being validated by `userdel.test` (removal from gshadow admin list, plus normal account/group cleanup).
- **Risks**: Can drift from actual fixture state if `config/etc/gshadow` or `config/etc/group` changes without updating this note.
- **Study notes**: Treat this as intent documentation; verify truth against fixture lines (`users:*:foo:root` in gshadow config, `users:x:100:foo,root` in group config).

## `sources/base-system/shadow/tests/usertools/07_userdel_del_from_gshadow_admins/userdel.test`
- **Purpose**: End-to-end shell regression test asserting `userdel foo` updates account databases correctly, especially removing `foo` from `/etc/gshadow` admin list.
- **Important symbols/configuration**:
  - `set -e`: fail fast on command error.
  - `. ../../common/config.sh`, `. ../../common/log.sh`: imports environment mutation + logging helpers.
  - `save_config` / `change_config` / `restore_config`: snapshot host files, apply test fixtures, restore afterward.
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0`: EXIT trap for cleanup on failure.
  - `../../common/compare_file.pl data/<file> /etc/<file>`: strict post-state checks for `passwd`, `group`, `shadow`, `gshadow`.
- **Dependencies**:
  - System command: `userdel`.
  - Perl checker: `tests/common/compare_file.pl`.
  - Fixture directories: local `config/etc/*` and `data/*`.
  - Privileged file access to real `/etc/*` (test is system-mutating).
- **Integration role**:
  - Part of the `shadow` usertools suite; validates one specific behavior slice of `userdel`.
  - In this case, expected output confirms `foo` is removed from both:
    - `users` members in `/etc/group` (`foo,root` -> `root`)
    - `users` admins in `/etc/gshadow` (`foo:root` -> `:root`)
  - Also confirms user entry removal (`foo` disappears from passwd/shadow/group/gshadow fixtures as applicable).
- **Risks**:
  - Host-coupled: writes to `/etc/*`; failures before trap clear can leave transient state if restoration fails.
  - Assumes tooling availability/behavior (`userdel`, perl, helper scripts, file formats).
  - File comparison is exact-text based; harmless formatting/order differences could fail test.
- **Study notes**:
  - Read alongside neighboring cases `05`, `06`, and `08` to map matrix coverage: group members vs gshadow members vs gshadow admins vs combined removal.
  - The trap pattern here is a reusable template for destructive integration tests.

