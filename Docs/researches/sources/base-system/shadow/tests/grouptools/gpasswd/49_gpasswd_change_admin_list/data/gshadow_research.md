# Research: sources/base-system/shadow/tests/grouptools/gpasswd/49_gpasswd_change_admin_list/data/gshadow

Source group: `group-005933-ef5f4db0ee5a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/base-system/shadow/tests/grouptools/gpasswd/49_gpasswd_change_admin_list/data/gshadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/gpasswd/49_gpasswd_change_admin_list/data/gshadow)

- **Purpose**: Static fixture for a `gpasswd` test case (`49_gpasswd_change_admin_list`) that exercises admin-list changes against a known `gshadow` baseline.
- **Important symbols/configuration**:
  - File uses canonical `gshadow` 4-field records: `group:passwd:admins:members`.
  - Most groups are `*::` after the password field, meaning admin/member lists are empty in this fixture.
  - `crontab:x::` and `Debian-exim:x::` include literal `x` in the password field, unlike the common `*` pattern in this file.
  - `foo:*::` is likely the test target group for admin-list mutation assertions.
- **Dependencies**:
  - Consumed by shadow test harness for `gpasswd` grouptools tests.
  - Behavioral interpretation depends on `gpasswd`/libshadow parser semantics for password-field tokens (`*`, `x`) and empty admin/member fields.
- **Integration role**:
  - Provides deterministic pre-state so the test can apply `gpasswd` operations and verify resulting `gshadow` diffs/output.
  - Large set of standard system groups helps ensure update logic is scoped to intended group(s) and does not regress unrelated entries.
- **Risks / edge considerations**:
  - Fixture is distro-flavored (Debian-style group names present), so portability assumptions may leak into tests.
  - Semantics of literal `x` in `gshadow` password field can be implementation-sensitive; tests may become brittle if parser rules change.
  - Heavy reliance on exact line content/order may cause false failures if normalization/sorting behavior differs.
- **Study notes**:
  - For this case, focus on how `gpasswd` rewrites field 3 (`admins`) for `foo` (or designated group) while preserving untouched records.
  - Cross-check companion expected-output files in the same test directory to confirm which field transitions are being asserted.

