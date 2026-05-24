# Research: sources/base-system/shadow/tests/grouptools/gpasswd/47_gpasswd_-M_unknown_user/config/etc/gshadow

Source group: `group-005923-f9a2c4678494`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
**Purpose**
- Baseline `/etc/group` fixture for test `47_gpasswd_-M_unknown_user`; defines group IDs and explicit supplementary members before `gpasswd -M` is exercised.

**Important symbols/configuration**
- Format: `group_name:x:GID:user1,user2,...`.
- `foo` user appears as a member in several groups (`adm`, `lp`, `fax`, `floppy`, `users`), and has its own primary group `foo:x:1000:`.
- Many standard system groups are present (low GIDs), plus Debian-style service groups (`www-data`, `Debian-exim`).

**Dependencies**
- Coupled with matching entries in `passwd` (username existence) and `gshadow` (shadow-group metadata).
- Consumed by shadow-utils/grouptools parsers in the test harness.

**Integration role**
- Provides the visible group membership state that `gpasswd` should update or reject when `-M` includes unknown users.

**Risks**
- Intentional or accidental drift vs `gshadow` can affect expected behavior if tools prioritize one source.
- Supplementary membership lists can be misread as complete account-group mapping (primary groups are in `passwd`).

**Study notes**
- Compare this file with `gshadow` line-by-line; inconsistencies are likely relevant to test behavior.
- Track `foo` as the canonical known non-system user.

---

### `config/etc/gshadow`
**Purpose**
- Shadow group fixture paired with `/etc/group`, used by `gpasswd` for secure/admin/member metadata during the unknown-user membership test.

**Important symbols/configuration**
- Format: `group:passwd:admins:members`.
- Mixed lock/password markers (`*`, `x`) across groups.
- Notable entries where admins/members are explicit (`fax:*:foo:foo`, `cdrom:*:foo:foo`), and several member lists differ from `/etc/group` (for example `tty`, `cdrom`, `users`).

**Dependencies**
- Must correspond to `/etc/group` group names.
- Username references depend on `/etc/passwd` identity validity.

**Integration role**
- `gpasswd` typically reads/writes both group databases; this file is critical for validating `-M` behavior and synchronization semantics.

**Risks**
- Divergence from `/etc/group` can create ambiguous expected outcomes if test assertions do not specify source-of-truth handling.
- `x` vs `*` password-field usage may trigger different code paths in tooling.

**Study notes**
- For unknown-user scenarios, check whether rejection happens before or after any gshadow rewrite attempt.
- Inspect whether test expects admin/member fields to remain unchanged on failure.

---

### `config/etc/passwd`
**Purpose**
- User database fixture used to determine which usernames are valid when `gpasswd -M` processes member lists.

**Important symbols/configuration**
- Format: `name:x:UID:GID:gecos:home:shell`.
- Only explicit regular test user is `foo:x:1000:1000:...`.
- Service/system users are present; `foo` and `Debian-exim` have `/bin/false` shells.

**Dependencies**
- Referenced by group/gshadow username validation (typically via passwd lookup APIs).
- Primary group linkage via GID ties users to entries in `/etc/group` (for `foo`, GID 1000 -> group `foo`).

**Integration role**
- Defines the “known user set” against which `-M` unknown-user input should fail validation.

**Risks**
- If the intended unknown username accidentally exists here, test intent is invalidated.
- Primary-group membership not listed in group member fields can confuse membership expectations.

**Study notes**
- In this fixture, `foo` is the main positive-control account for membership operations.
- Any username absent here should be treated as unknown in local-file mode.

---

### `config/etc/shadow`
**Purpose**
- Password-aging/authentication shadow fixture for completeness of the test environment user database.

**Important symbols/configuration**
- Format: `name:password:lastchg:min:max:warn:inactive:expire:reserved`.
- `root` has a hash; most system accounts are locked (`*`), and `foo`/`Debian-exim` are disabled (`!`).

**Dependencies**
- Paired with `/etc/passwd` entries; not directly group membership data, but part of a coherent `/etc` account fixture.

**Integration role**
- Supports realistic NSS/account state while grouptools tests run; prevents unrelated account-resolution failures.

**Risks**
- Historical hash/aging values are test-fixture artifacts; should not be interpreted as security posture.
- If tooling unexpectedly checks account lock status during membership changes, locked users could affect edge behavior.

**Study notes**
- For `gpasswd -M` unknown-user logic, this file is usually peripheral; username existence comes from `passwd`, not password validity.

