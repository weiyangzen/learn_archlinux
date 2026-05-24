# Research: sources/base-system/shadow/tests/usertools/09_userdel_del_homedir/data/gshadow

Source group: `group-007345-e99707a6c56a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/09_userdel_del_homedir/data/group`

**Purpose**
- Test fixture for `/etc/group` in `shadow` usertools test `09_userdel_del_homedir`.
- Provides a baseline set of system groups for user/group database operations during `userdel` testing.

**Important symbols / configuration**
- Standard `group` format: `name:passwd:GID:members`.
- Mostly empty member lists; no explicit regular-user memberships.
- Includes typical Debian-style system groups (`sudo`, `plugdev`, `users`, `nogroup`, `crontab`, `Debian-exim`).

**Dependencies**
- Paired with `gshadow`, `passwd`, and `shadow` fixtures in the same directory.
- Consumed by test harness/tools that parse libc-style account DB files.

**Integration role**
- Lets the test validate user deletion behavior without unrelated group membership noise.
- Ensures deterministic GID namespace for lookup/removal code paths.

**Risks**
- No explicit test user/group entry in this file chunk may mean the deletion target is created dynamically elsewhere; if not, test could become non-representative.
- Distro-specific assumptions (Debian naming/GIDs) may reduce portability if reused outside this fixture context.

**Study notes**
- Compare with `gshadow` for one-to-one group coverage and locking state.
- Check where test harness injects the user under deletion and home directory setup.

---

## FILE: `sources/base-system/shadow/tests/usertools/09_userdel_del_homedir/data/gshadow`

**Purpose**
- Companion fixture for `/etc/gshadow`, used to keep secure group metadata aligned with `group` during test execution.

**Important symbols / configuration**
- `gshadow` format: `group:passwd:admins:members`.
- Most entries use `*` (locked/no valid group password).
- `crontab` and `Debian-exim` use `x`, indicating a placeholder password field style distinct from locked `*`.

**Dependencies**
- Must stay synchronized with `group` entries (same group names).
- Parsed by shadow utilities when group consistency checks occur.

**Integration role**
- Prevents failures from missing secure-group records while testing `userdel` home-directory behavior.
- Supports realistic system-account database state.

**Risks**
- Inconsistency risk if `group` is edited without matching `gshadow`.
- Mixed `*` vs `x` semantics can affect edge-case parsing behavior across implementations.

**Study notes**
- Confirm test expectations do not depend on group password semantics; this fixture appears focused on presence/consistency, not auth.

---

## FILE: `sources/base-system/shadow/tests/usertools/09_userdel_del_homedir/data/passwd`

**Purpose**
- Fixture for `/etc/passwd` providing account identity, UID/GID mapping, shell, and home directory metadata.

**Important symbols / configuration**
- Standard `passwd` format: `user:passwd:UID:GID:GECOS:home:shell`.
- Contains system/service accounts plus `nobody`; no obvious normal interactive user to delete in this static snapshot.
- Uses typical non-login shells for services (`/bin/false`, `/bin/sh`) and service homes.

**Dependencies**
- Linked logically to `shadow` for password aging/status.
- GIDs reference entries in `group`.

**Integration role**
- Supplies authoritative account/home path data that `userdel` consults when deciding what to remove.
- Acts as baseline before per-test account creation/modification steps.

**Risks**
- Absence of explicit deletion target here implies external setup step dependency; failures in setup can invalidate test intent.
- Hardcoded account set may drift from assumptions in test scripts if scripts expect additional users.

**Study notes**
- Trace test script to find the target username and whether home directory is created under a temp root.
- Verify UID/GID collisions are intentionally avoided in dynamically added test users.

---

## FILE: `sources/base-system/shadow/tests/usertools/09_userdel_del_homedir/data/shadow`

**Purpose**
- Fixture for `/etc/shadow` providing secure password hashes/status and aging fields corresponding to `passwd` users.

**Important symbols / configuration**
- `shadow` format: `user:hash:lastchg:min:max:warn:inactive:expire:reserved`.
- `root` has a real hash; most system users are `*` (locked), `Debian-exim` uses `!` (disabled login).
- Aging values (`12977`, `99999`, `7`) provide consistent deterministic metadata for parsing paths.

**Dependencies**
- Must align one-to-one with `passwd` usernames.
- Used by shadow suite functions invoked by user management commands.

**Integration role**
- Ensures `userdel` operations can run against a coherent auth database state when account removal updates are evaluated.
- Supports checks that account deletion touches both public and secure account stores.

**Risks**
- Any mismatch with `passwd` would produce false negatives unrelated to home-directory deletion logic.
- Real-looking root hash is test-only sensitive data; avoid accidental reuse outside fixture contexts.

**Study notes**
- Validate whether test asserts shadow entry removal for target user in addition to home directory deletion.
- Check whether `!`/`*` cases are covered by adjacent tests for disabled/locked accounts.

