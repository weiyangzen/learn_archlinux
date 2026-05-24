# Research: sources/base-system/shadow/tests/usertools/08_userdel_del_from_group_and_gshadow/data/gshadow

Source group: `group-007341-ce1eb96831af`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/08_userdel_del_from_group_and_gshadow/data/group`

**Purpose**
Provides the `/etc/group` fixture for a `userdel` test focused on removing a user from supplementary group membership.

**Important symbols/config**
- Standard `name:x:GID:members` format.
- `users:x:100:root` is the key line: `root` is explicitly a supplementary member.
- Most other groups have empty member lists.
- Includes system-like baseline groups to resemble a realistic distro file.

**Dependencies**
- Must stay consistent with `gshadow` group names.
- Member lists here should correspond to `gshadow` member/admin lists for the same group.

**Integration role**
- Input state before running `userdel`; test likely verifies `root` (or target user) is removed from this file when account deletion happens.

**Risks**
- If group↔gshadow entries drift, failures may not reflect `userdel` logic but bad fixture consistency.
- Using privileged/system accounts (e.g., `root`) can make intent less obvious and may hide edge assumptions in test harness behavior.

**Study notes**
- This fixture isolates one clear membership edge: a single named member in one group (`users`), ideal for deterministic diff checks.

---

## FILE: `sources/base-system/shadow/tests/usertools/08_userdel_del_from_group_and_gshadow/data/gshadow`

**Purpose**
Provides the `/etc/gshadow` fixture paired with `group`, so `userdel` can be validated against secure group metadata updates too.

**Important symbols/config**
- `name:passwd:admins:members` format.
- Critical line: `users:*:root:root` (same user appears as both admin and member).
- `crontab:x::` and `Debian-exim:x::` use `x` in password field; most others use `*`.

**Dependencies**
- Group names must match `group` exactly.
- For `users`, admin/member values should mirror expected behavior when deleting the target user.

**Integration role**
- Ensures test checks both public group membership (`group`) and shadow group membership/admin lists (`gshadow`) are cleaned.

**Risks**
- Dual presence (`admin` and `member`) increases cleanup complexity; implementation bugs may remove only one side.
- Slightly mixed password markers (`*` vs `x`) could trigger parser-path differences if code is strict.

**Study notes**
- Good fixture for verifying complete user reference removal, not just one field.

---

## FILE: `sources/base-system/shadow/tests/usertools/08_userdel_del_from_group_and_gshadow/data/passwd`

**Purpose**
Defines account records available to the test’s `userdel` invocation.

**Important symbols/config**
- Standard `name:x:UID:GID:gecos:home:shell`.
- Contains `root` and several system/service users.
- `Debian-exim` present with `/bin/false`, typical service account style.
- No explicit normal user entry besides system-like set; target likely one of these existing names.

**Dependencies**
- Usernames referenced in `group`/`gshadow` must exist here pre-delete.
- Primary GIDs should map to existing group IDs.

**Integration role**
- Source of account existence for deletion; post-`userdel`, test likely checks entry removal plus side effects in group databases.

**Risks**
- If target is a special account (e.g., `root`), behavior may depend on harness flags/policy overrides.
- Sparse non-system users may limit coverage of home/mail cleanup paths.

**Study notes**
- Fixture emphasizes identity/linkage behavior over interactive-login account behavior.

---

## FILE: `sources/base-system/shadow/tests/usertools/08_userdel_del_from_group_and_gshadow/data/shadow`

**Purpose**
Supplies `/etc/shadow` fixture so account deletion can be validated across secure password database as well.

**Important symbols/config**
- Standard `name:hash:lastchg:min:max:warn:inactive:expire:reserved`.
- `root` has a hash-like value; many accounts use `*` (locked/unusable), `Debian-exim` uses `!`.
- Aging fields mostly uniform (`0:99999:7` pattern), reducing unrelated variance.

**Dependencies**
- Must align 1:1 with usernames in `passwd`.
- Deleting a user should remove corresponding `shadow` entry.

**Integration role**
- Confirms `userdel` updates account auth records in tandem with group/gshadow cleanup.

**Risks**
- Mixed lock markers (`*`, `!`, hash) may exercise different parser/serialization branches.
- Fixture date/aging values are static and old-style; low risk for this test focus but less representative of modern defaults.

**Study notes**
- Combined with the other three files, this creates a full NSS-style local account database state for deterministic mutation testing.

