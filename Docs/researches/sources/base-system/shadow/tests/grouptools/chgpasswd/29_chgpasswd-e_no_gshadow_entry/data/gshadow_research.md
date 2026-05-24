# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/29_chgpasswd-e_no_gshadow_entry/data/gshadow

Source group: `group-005733-06593f3aea23`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/chgpasswd/29_chgpasswd-e_no_gshadow_entry/data/group`

- **Purpose**: Expected post-run `/etc/group` snapshot for test case `29_chgpasswd-e_no_gshadow_entry`.
- **Important symbols/configuration**:
  - Standard `group(5)` format: `name:passwd_field:gid:members`.
  - Password field is `x` for all listed groups, indicating shadowed group password handling.
  - Includes target groups `nogroup` (GID `65534`) and `lp` (GID `7`), which are used by the test input.
- **Dependencies**:
  - Compared byte-for-byte by the harness (`compare_file.pl`) against runtime `/etc/group`.
  - Coupled with companion expected files in the same test (`data/gshadow`, `config/etc/*`).
- **Integration role**:
  - Serves as a regression oracle that `/etc/group` content/order remains exactly this state after `chgpasswd -e` in this scenario.
- **Risks**:
  - Very brittle to formatting/order/account-list changes.
  - Distribution-specific account set (e.g., `Debian-exim`) may reduce portability.
- **Study notes**:
  - In this case, the expected `/etc/group` stays unchanged while `/etc/gshadow` carries the password updates, which is key to understanding this test’s intended behavior boundary.

## FILE: `sources/base-system/shadow/tests/grouptools/chgpasswd/29_chgpasswd-e_no_gshadow_entry/data/gshadow`

- **Purpose**: Expected post-run `/etc/gshadow` snapshot for the same test; captures how missing gshadow entries are handled.
- **Important symbols/configuration**:
  - `gshadow(5)` format: `name:passwd_field:admins:members`.
  - Most groups remain locked (`*`) or unchanged (`x` for `crontab`, `Debian-exim`).
  - Critical expected updates: `nogroup:test::` and `lp:test2::` appear as new/updated entries after `chgpasswd -e`.
- **Dependencies**:
  - Directly tied to test stdin payload (`nogroup:test`, `lp:test2`) and `chgpasswd -e` semantics.
  - Verified exactly by `compare_file.pl`.
- **Integration role**:
  - Primary assertion artifact for this case: missing entries in existing `/etc/gshadow` must be materialized/updated with provided encrypted-field values.
- **Risks**:
  - Uses synthetic values (`test`, `test2`) rather than realistic hashes, so it validates update flow/placement more than crypto correctness.
  - Exact-line comparison makes the test sensitive to any default-marker policy changes (`*` vs `!` vs `x`).
- **Study notes**:
  - This fixture is the decisive signal for the “no gshadow entry” path; focus code tracing on entry lookup/missing-entry creation logic rather than group membership logic.

