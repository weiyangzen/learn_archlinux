# Research: sources/base-system/shadow/tests/grouptools/gpasswd/03_gpasswd_change_member_list/data/gshadow

Source group: `group-005757-50b9e94eedc7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/03_gpasswd_change_member_list/data/group`

**Purpose**
- Fixture input for `gpasswd` test `03_gpasswd_change_member_list`, representing a baseline `/etc/group`.

**Important symbols / configuration**
- Standard group entry format: `group_name:passwd_field:gid:member_list`.
- `users:x:100:foo` is the key precondition: group `users` initially contains member `foo`.
- `foo:x:1000:` defines the user’s primary-name group (common user-private-group pattern).
- Most system groups are present with expected low GIDs; member lists are mostly empty.

**Dependencies**
- Consumed by shadow test harness and `gpasswd`/group parsing code.
- Must stay consistent with companion `gshadow` fixture for member-list expectations.

**Integration role**
- Provides the “before” state for member-list mutation checks (add/remove/set members).
- Lets tests verify that only targeted group membership changes while unrelated groups remain unchanged.

**Risks**
- Tests may be brittle if they rely on exact ordering or full distro-like group set instead of minimal required entries.
- Any divergence from `gshadow` membership entries can cause failures that are about fixture consistency, not `gpasswd` logic.

**Study notes**
- `x` in `/etc/group` password field indicates shadowed/placeholder behavior.
- Focus on `users` and `foo` entries when tracing expected diffs after `gpasswd` operations.

---

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/03_gpasswd_change_member_list/data/gshadow`

**Purpose**
- Companion fixture for `/etc/gshadow` used by the same `gpasswd` member-list test.

**Important symbols / configuration**
- gshadow format: `group_name:passwd_field:admins:members`.
- `users:*::foo` mirrors `/etc/group` membership (`foo` is member, no admins set).
- Most groups use `*` (locked/no usable group password).
- `crontab:x::` and `Debian-exim:x::` intentionally differ in password marker (`x` vs `*`), useful to ensure parser/rewriter preserves existing field values.

**Dependencies**
- Parsed/written alongside `/etc/group` by shadow utilities and test helpers.
- Coupled to the group fixture for synchronized membership assertions.

**Integration role**
- Validates that membership changes propagate correctly in the authoritative shadow group database, not only `/etc/group`.
- Supports checks that non-target groups and admin fields remain unchanged.

**Risks**
- Group/gshadow mismatch can produce misleading failures.
- Rewriting logic may accidentally normalize `*`/`x` markers, causing regressions if tests expect exact preservation.

**Study notes**
- In many flows, `gshadow` is the canonical source for group membership/security metadata; `/etc/group` mirrors it.
- For this test, watch transitions of the `members` field in `users` and verify no collateral edits to other entries.

