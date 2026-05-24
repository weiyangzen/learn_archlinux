# Research: sources/base-system/shadow/tests/grouptools/gpasswd/09_gpasswd_change_member_list-no_shadow_group/data/gshadow

Source group: `group-005781-3bca13c82bd1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/09_gpasswd_change_member_list-no_shadow_group/data/group`

**Purpose**
- Test fixture emulating an `/etc/group` file for a `gpasswd` member-list change scenario.

**Important symbols/configuration**
- Standard `group` format: `name:passwd_field:gid:member_list`.
- Most groups are system defaults with empty member lists.
- Key test-relevant entries:
  - `users:x:100:foo` (group `users` initially contains member `foo`)
  - `foo:x:1000:` (likely the user/group target identity in this testcase)
- Password field is mostly `x`, matching a shadow-style split setup.

**Dependencies**
- Parsed by shadow-utils group parsing logic (`gpasswd`/group DB readers).
- Coupled with the paired `gshadow` fixture in the same test case.

**Integration role**
- Provides the primary group membership source that `gpasswd` updates/asserts against.
- Baseline state for validating member-list mutation behavior.

**Risks**
- Ordering is nontrivial (many system groups); tests must match by group name, not line position.
- Ambiguity if parser behavior differs for `x` placeholder handling across environments.

**Study notes**
- Focus on pre/post state of `users` membership (`foo` present initially).
- Confirm whether test expectations treat this as authoritative vs. `gshadow` authoritative when both exist.

---

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/09_gpasswd_change_member_list-no_shadow_group/data/gshadow`

**Purpose**
- Companion fixture emulating `/etc/gshadow` for the same `gpasswd` member-list test.

**Important symbols/configuration**
- `gshadow` format: `name:passwd_field:admins:members`.
- `users:*::foo` mirrors `group` membership for `users`.
- Mixed password markers appear (`*` for most groups, `x` for `crontab` and `Debian-exim`), which may be intentional coverage data.
- Group order differs from `group` file (e.g., `users` appears at end here), useful for name-based lookup validation.

**Dependencies**
- Consumed by `gpasswd` shadow-group handling path and related parsers.
- Must stay semantically aligned with the `group` fixture for deterministic test behavior.

**Integration role**
- Represents shadow-group metadata source during member updates.
- Lets the test verify behavior when both group databases exist and may have formatting/ordering differences.

**Risks**
- Divergence between `group` and `gshadow` membership fields can cause nondeterministic or implementation-specific behavior.
- Nonuniform password markers (`*` vs `x`) may expose parser edge cases.

**Study notes**
- Check whether testcase expects updates in one file or both.
- Pay attention to name-based reconciliation (`users`, `foo`) rather than positional assumptions.

