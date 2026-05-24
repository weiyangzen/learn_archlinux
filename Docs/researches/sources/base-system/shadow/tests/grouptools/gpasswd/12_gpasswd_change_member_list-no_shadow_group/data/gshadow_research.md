# Research: sources/base-system/shadow/tests/grouptools/gpasswd/12_gpasswd_change_member_list-no_shadow_group/data/gshadow

Source group: `group-005793-e23fd3380e52`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/12_gpasswd_change_member_list-no_shadow_group/data/group`

**Purpose**
- Test fixture for the classic `/etc/group` database in a `gpasswd` test case focused on changing member lists.

**Important symbols / configuration**
- Record format is `group_name:passwd_field:gid:member1,member2,...`.
- Most system groups use `x` in password field (shadowed/placeholder style).
- Key non-system entries:
  - `users:x:100:root,daemon` (explicit member list present).
  - `foo:x:1000:` (empty member list, likely target or control group in test).
- Includes many standard Debian-like system groups to simulate realistic baseline state.

**Dependencies**
- Consumed by shadow-utils test harness (`gpasswd`/group tools).
- Semantically paired with the fixture `gshadow` file; correctness depends on cross-file consistency.

**Integration role**
- Serves as the authoritative visible group membership source for the scenario.
- Lets the test validate how member edits are applied when mirrored secure metadata exists in `gshadow`.

**Risks / edge concerns**
- If `group` and `gshadow` diverge, behavior can vary by tool path and build options.
- Use of real privileged names (`root`, `daemon`) in members is test-only safe but must stay isolated from host state.
- Group ordering and full baseline content may be relied on by fragile assertions.

**Study notes**
- Compare `users` and `foo` before/after test execution to identify intended mutation.
- Track whether `gpasswd` writes membership primarily to `group`, `gshadow`, or both under this case label (`no_shadow_group`).

---

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/12_gpasswd_change_member_list-no_shadow_group/data/gshadow`

**Purpose**
- Test fixture for `/etc/gshadow` companion data used by `gpasswd` member-list update tests.

**Important symbols / configuration**
- Record format is `group_name:passwd_field:admins:members`.
- Most entries use `*` (locked/no usable group password).
- `crontab` and `Debian-exim` use `x` in password field (not `*`), which may exercise parser/compat behavior.
- `users:*::root,daemon` mirrors members from `group`.
- `foo:*::` exists with no admins and no members.

**Dependencies**
- Must be interpreted together with `group` fixture; tools may enforce synchronized membership.
- Used by shadow-utils test scripts around `gpasswd`.

**Integration role**
- Provides secure group metadata plane against which member-list changes are checked.
- Validates behavior when membership/admin fields are empty vs populated.

**Risks / edge concerns**
- Any missing counterpart entry between `group` and `gshadow` can trigger fallback or error paths.
- Mixed `*`/`x` password markers may expose implementation-specific handling.
- Empty admin fields (`::`) mean no designated group admins; test logic may depend on invoking user privileges.

**Study notes**
- Verify post-test whether `users` membership remains synchronized across both files.
- Confirm whether this case intentionally expects a “no shadow group” condition despite presence of `gshadow` entries (name suggests a nuanced scenario in harness logic).

