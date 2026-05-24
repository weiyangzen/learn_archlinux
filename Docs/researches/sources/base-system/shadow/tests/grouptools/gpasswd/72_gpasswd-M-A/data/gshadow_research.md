# Research: sources/base-system/shadow/tests/grouptools/gpasswd/72_gpasswd-M-A/data/gshadow

Source group: `group-006010-0ac29961cb6a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/72_gpasswd-M-A/data/group`

- **Purpose**
  - Test fixture for `/etc/group` input in `gpasswd` test case `72_gpasswd-M-A` (likely validating `-M` member list and `-A` admin list behavior).
- **Important symbols/configuration**
  - Standard group file format: `group_name:password_placeholder:GID:member_list`.
  - Target groups with meaningful state:
    - `users:x:100:root,daemon` (pre-populated members).
    - `foo:x:1000:` (likely mutation target with empty member list).
  - Many baseline system groups are present to simulate realistic environment.
- **Dependencies**
  - Paired with matching `gshadow` fixture in same directory.
  - Consumed by shadow test harness for grouptools/gpasswd tests.
- **Integration role**
  - Provides non-secret group membership source; expected to be synchronized with `gshadow` by tooling under test.
  - Acts as initial state before command execution and comparison against expected post-state.
- **Risks**
  - Cross-file inconsistency risk if `group` members/admins diverge from `gshadow`.
  - Large baseline list can hide test intent unless assertions focus only on changed groups.
- **Study notes**
  - `users` is intentionally non-empty and contrasts with `foo` empty state; useful for overwrite/append semantics checks.
  - Password field uses `x` consistently, indicating shadowed group passwords.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/72_gpasswd-M-A/data/gshadow`

- **Purpose**
  - Companion `/etc/gshadow` fixture for same `gpasswd` test, carrying admin/member authority data that `group` alone cannot represent.
- **Important symbols/configuration**
  - gshadow format: `group_name:encrypted_password:admins:members`.
  - Notable entries:
    - `users:*:root,bin:root,daemon` (explicit admins + members).
    - `crontab:x::` and `Debian-exim:x::` differ from most `*` password placeholders.
    - `foo:*::` empty admins/members, likely target for `-M`/`-A` updates.
- **Dependencies**
  - Must align by group name with `data/group`.
  - Used by `gpasswd` implementation paths that read/write admin/member lists.
- **Integration role**
  - Source of truth for group admins (`-A`) and shadowed membership synchronization.
  - Enables test coverage where admin list changes must be reflected correctly without corrupting unrelated entries.
- **Risks**
  - `users` admin includes `bin`, while `group` member list has only `root,daemon`; tests must distinguish admin vs member semantics.
  - Mixed password markers (`*` vs `x`) may affect behavior if parser/logic treats lock markers differently.
- **Study notes**
  - Fixture is intentionally close to `group` content but adds privileged metadata; compare `users` and `foo` before/after test to understand expected deltas.


