# Research: sources/base-system/shadow/tests/grouptools/gpasswd/58_gpasswd_remove_user_from_group-not_gshadow_member/config/etc/gshadow

Source group: `group-005966-490f991e1eb6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `config/etc/group`
**Purpose**
Defines primary group database fixture for this test case. It sets the visible membership state that `gpasswd` will edit.

**Important symbols/configuration**
- `users:x:100:foo` is the key line: user `foo` is listed as a supplementary member of group `users`.
- `foo:x:1000:` defines a separate group named `foo` (GID 1000), distinct from the `users` group.
- Standard system groups are present to resemble a realistic baseline and reduce unrelated edge behavior.

**Dependencies**
- Must align with `/etc/passwd` for user existence (`foo` UID 1000).
- Interacts with `/etc/gshadow` for secure/admin/member metadata of the same group names.

**Integration role**
- Serves as the direct input for “remove user from group” behavior under `gpasswd`.
- In this scenario, it intentionally claims membership that is not mirrored in gshadow’s member field.

**Risks**
- Group/gshadow divergence can produce ambiguous behavior depending on which source `gpasswd` treats as authoritative for membership edits.

**Study notes**
- Field format is `group:passwd:GID:user_list`.
- This fixture is crafted to test mismatch-handling, not normal synchronized state.

---

### FILE: `config/etc/gshadow`
**Purpose**
Provides secure group metadata fixture paired with `group`, specifically to create a controlled inconsistency for test 58.

**Important symbols/configuration**
- `users:*:foo:` is the focal entry:
  - password field `*` (locked/no password auth),
  - admin list contains `foo`,
  - member list is empty.
- Contrast with `/etc/group` where `foo` is a member of `users`.

**Dependencies**
- Parsed alongside `/etc/group` by shadow tools (`gpasswd`, libshadow routines).
- Requires `foo` account in `/etc/passwd` for semantic validity.

**Integration role**
- Encodes the “not gshadow member” condition named in the test path.
- Lets the test verify how removal behaves when user is only in `group` membership list, not in gshadow member list (but appears as admin).

**Risks**
- Admin/member split can expose edge cases: a removal command may affect one list but not the other, or return unexpected status/messages.

**Study notes**
- gshadow format is `group:passwd:admins:members`.
- This fixture specifically probes reconciliation logic between admin and member roles.

---

### FILE: `config/etc/passwd`
**Purpose**
Defines account identities for the fixture environment, ensuring referenced users/groups resolve.

**Important symbols/configuration**
- `foo:x:1000:1000:::/bin/false` creates test user `foo` with UID/GID 1000 and non-login shell.
- System users are included for realistic baseline consistency.

**Dependencies**
- `foo` must exist here for memberships in `group`/`gshadow` to be meaningful.
- Couples with `/etc/shadow` for password/lock state.

**Integration role**
- Supplies account existence during `gpasswd` operations on `users` membership.
- Prevents false failures due to missing user principals.

**Risks**
- If `foo` were missing or renamed, test intent would collapse into user-not-found behavior instead of membership-mismatch behavior.

**Study notes**
- `foo`’s primary group is `foo` (GID 1000), while the tested operation concerns supplementary group `users` (GID 100).

---

### FILE: `config/etc/shadow`
**Purpose**
Provides authentication aging/lock data for accounts in the test fixture; mostly environmental support.

**Important symbols/configuration**
- `foo:!:` and `Debian-exim:!:` indicate locked passwords.
- Most service users use `*` (non-login/disabled password semantics).
- Root has a hash, but authentication is not the target of this test.

**Dependencies**
- Must stay aligned with `/etc/passwd` usernames.
- Used indirectly by account-management tooling environment, though not central to group membership mutation.

**Integration role**
- Stabilizes fixture realism so `gpasswd` tests run in a complete account database context.
- Reduces unrelated auth/account parsing errors during test setup.

**Risks**
- Username drift between passwd/shadow can cause setup/runtime failures unrelated to the group-removal scenario.

**Study notes**
- For this case, shadow content is largely incidental; the key logic under test is the `group` vs `gshadow` membership inconsistency for `users`/`foo`.

