# Research: sources/base-system/shadow/tests/grouptools/gpasswd/54_gpasswd_change_admin_list-no_shadow_group/config/etc/gshadow

Source group: `group-005951-ee2d2b990fd6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose**: Baseline group database fixture for `gpasswd` test `54_gpasswd_change_admin_list-no_shadow_group`; defines group names, GIDs, and member lists used before mutation.
- **Important symbols/config**:
  - Format: `group_name:passwd_placeholder:GID:member1,member2`.
  - `users:x:100:` exists here but has **no corresponding entry in `gshadow`**, which matches the test name (`no_shadow_group`) and is likely the key precondition.
  - Several seeded memberships (`adm`, `lp`, `fax`, `floppy`, etc.) provide non-trivial admin/member state for update behavior checks.
- **Dependencies**:
  - Group names and IDs must align with `passwd` primary GIDs for account validity.
  - Expected to be cross-checked/updated alongside `gshadow` by `gpasswd`.
- **Integration role**: Primary source of group existence and membership for grouptools tests; drives how `gpasswd` locates target groups and applies admin-list changes.
- **Risks**:
  - Missing `gshadow` peer entry (intentional here) can trigger fallback/creation paths; regression risk if tool wrongly assumes strict 1:1 presence.
  - Inconsistent fixtures across files can produce false failures unrelated to tested logic.
- **Study notes**: Focus on behavior when operating on `users` (present only in `group`) vs groups present in both files.

### `config/etc/gshadow`
- **Purpose**: Shadow-group fixture containing secure group metadata: group password marker, admin list, and member list.
- **Important symbols/config**:
  - Format: `group_name:passwd:admins:members`.
  - Many entries use `*` (locked/no group password), while `crontab` and `Debian-exim` use `x`.
  - Admin/member examples: `fax:*:foo:foo`, `cdrom:*:foo:foo`.
  - Notably **no `users` entry**, creating the targeted “no shadow group” condition.
- **Dependencies**:
  - Should mirror `group` group-name set in normal states; this fixture intentionally violates that for test coverage.
  - Admin/member semantics interact with `gpasswd` operations and permission checks.
- **Integration role**: Secondary authority for group admins/members in shadow-enabled flows; test validates `gpasswd` handling when this data is missing for an existing `group` record.
- **Risks**:
  - Parser/merge logic may mishandle absent entry (e.g., fail hard, create malformed record, or modify wrong group).
  - Mixed password markers (`*`, `x`) can hide assumptions in code paths.
- **Study notes**: Track whether test expects auto-creation of missing `gshadow` line or graceful admin-list update failure/success semantics.

### `config/etc/passwd`
- **Purpose**: Account fixture defining users, UIDs, primary GIDs, homes, and shells for identity resolution during group-admin changes.
- **Important symbols/config**:
  - Format: `user:x:UID:GID:GECOS:home:shell`.
  - Includes test user `foo` (`UID/GID 1000`) and system/service users (`Debian-exim`, `www-data`, etc.).
  - `foo` shell is `/bin/false`, indicating non-login account but still valid for ownership/membership references.
- **Dependencies**:
  - Primary GIDs must correspond to `group` entries (`foo` group exists with GID 1000).
  - Usernames referenced in `group`/`gshadow` member/admin fields should exist here for realistic fixture integrity.
- **Integration role**: Provides user namespace consistency so `gpasswd` membership/admin manipulations can validate target accounts.
- **Risks**:
  - If names in group files are absent here, behavior may differ by implementation (accept raw text vs validate user existence).
  - Service-account-heavy fixture can mask user-focused edge cases unless test explicitly targets `foo`.
- **Study notes**: Confirm which account invokes `gpasswd` in the test harness (permission model often matters more than membership text itself).

### `config/etc/shadow`
- **Purpose**: Password-aging/authentication fixture paired with `passwd`; supports complete NSS-like environment for integration-style tests.
- **Important symbols/config**:
  - Format: `user:hash_or_lock:lastchg:min:max:warn:inactive:expire:reserved`.
  - Most system users are locked (`*`), while `Debian-exim` and `foo` are `!`-locked; `root` has a hash value.
- **Dependencies**:
  - Must remain aligned with `passwd` usernames.
  - Mostly orthogonal to pure group-admin list mutation, but needed for consistent account database state.
- **Integration role**: Ensures test environment resembles real `/etc` stack so tools linked against shadow libs behave consistently.
- **Risks**:
  - Presence of a real-looking root hash can be sensitive if fixtures are reused outside isolated test context.
  - Auth state differences (`*` vs `!`) may affect permission-path tests if harness performs credential checks.
- **Study notes**: For this specific case, `shadow` is likely environmental scaffolding; core assertion should still center on `group`/`gshadow` divergence (`users` missing in `gshadow`).

