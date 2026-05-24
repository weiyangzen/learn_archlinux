# Research: sources/base-system/shadow/tests/grouptools/gpasswd/07_gpasswd_change_member_list-no_shadow_group/data/gshadow

Source group: `group-005773-5cb721b09aa3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/07_gpasswd_change_member_list-no_shadow_group/data/group`

- **Purpose**: Test fixture for `/etc/group` used by a `gpasswd` member-list update scenario (`07_gpasswd_change_member_list-no_shadow_group`).
- **Important symbols/configuration**:
  - Standard group record format: `name:passwd_field:gid:members`.
  - `foo:x:1000:` appears to be the non-system test target group (high, non-reserved GID).
  - Most groups have empty member lists, creating a low-noise baseline for membership-diff assertions.
  - Includes many Debian-like system groups (`sudo`, `www-data`, `plugdev`, `nogroup`, etc.), likely to mimic realistic distro state.
- **Dependencies**:
  - Parsed by shadow-utils/group tools test harness and `gpasswd` logic.
  - Semantically paired with the fixture `gshadow` file in the same directory.
- **Integration role**:
  - Acts as the authoritative public group database input for the test.
  - Lets the test verify whether `gpasswd` modifies only intended group entries and keeps unrelated groups untouched.
- **Risks / edge conditions**:
  - Any parser assumptions about ordering, empty member fields, or full-system-group presence can make tests brittle.
  - If expected outputs depend on exact line order, adding/removing groups here can cause unrelated test failures.
- **Study notes**:
  - Track `foo` and `users` closely; they are likely assertion anchors in membership-change cases.
  - Confirm whether test checks content-only or content+ordering behavior.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/07_gpasswd_change_member_list-no_shadow_group/data/gshadow`

- **Purpose**: Companion fixture for `/etc/gshadow` in the same `gpasswd` test case.
- **Important symbols/configuration**:
  - Format: `name:encrypted_passwd:admins:members`.
  - Most entries use `*` (locked/disabled password); some use `x` (`crontab`, `Debian-exim`, `users`), which may be intentional variation for parser/behavior coverage.
  - Admin/member lists are mostly empty (`::`), maintaining a clean baseline.
- **Dependencies**:
  - Consumed by shadow-group-aware code paths and/or harness setup, depending on build/runtime options.
  - Must stay logically aligned with `group` entries for consistent test semantics.
- **Integration role**:
  - Provides the private group metadata side of the test environment.
  - Enables validation of whether `gpasswd` updates membership/admin data correctly when shadow-group handling is involved or intentionally constrained by this test mode.
- **Risks / edge conditions**:
  - Inconsistencies between `group` and `gshadow` (entry presence/order/fields) can produce ambiguous failures (parser vs business logic).
  - Mixed `*`/`x` password-field values may trigger branch-specific behavior if code interprets them differently.
- **Study notes**:
  - Compare mutated output against both files, not just `group`, to detect split-brain state.
  - Given test name includes `no_shadow_group`, verify in harness whether `gshadow` is ignored, partially read, or used only for compatibility checks.

