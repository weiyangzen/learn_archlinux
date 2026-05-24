# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/32_chgpasswd_invalid_group/config/etc/gshadow

Source group: `group-005743-902feac63285`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/chgpasswd/32_chgpasswd_invalid_group/config/etc/group`

**Purpose**
- Baseline group database fixture for `chgpasswd` test case `32_chgpasswd_invalid_group`.
- Defines valid groups and memberships so the test can attempt password/group updates against at least one non-existent group name.

**Important symbols / configuration**
- Standard `/etc/group` format: `group_name:passwd_placeholder:GID:members`.
- Contains system groups plus test principal `foo:x:1000:`.
- Membership asymmetries are intentional test data (examples: `users:x:100:foo`, `adm:x:4:root,foo`).

**Dependencies**
- Must align with companion [`gshadow`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/chgpasswd/32_chgpasswd_invalid_group/config/etc/gshadow ) for group existence and admin/member semantics.
- Indirectly tied to [`passwd`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/chgpasswd/32_chgpasswd_invalid_group/config/etc/passwd ) for user names referenced in member lists (not strictly required for parser validity, but relevant to realistic behavior).

**Integration role**
- Input dataset loaded by test harness/environment before invoking `chgpasswd`.
- Provides the “known-good existing groups” universe against which “invalid group” input is validated.

**Risks**
- `group` ↔ `gshadow` divergence can shift failure mode from “invalid group” to “database inconsistency”.
- Realistic but noisy fixture may hide which specific group entries are relevant to this test unless test input is inspected.

**Study notes**
- Focus on group presence/absence checks in `chgpasswd` path, not only syntax.
- Track whether tool validates against `/etc/group`, `/etc/gshadow`, or both when rejecting unknown groups.

---

### FILE: `sources/base-system/shadow/tests/grouptools/chgpasswd/32_chgpasswd_invalid_group/config/etc/gshadow`

**Purpose**
- Shadow group database fixture paired with `group` for the same invalid-group test scenario.
- Supplies secure-group metadata (password/admin/member fields) used by group tools.

**Important symbols / configuration**
- `/etc/gshadow` format: `group_name:encrypted_passwd:admins:members`.
- Most entries use locked placeholder `*`; notable explicit `x` entries for `crontab` and `Debian-exim`.
- Includes `foo:*::` and many system groups matching names from `group`.

**Dependencies**
- Must stay name-synchronized with [`group`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/chgpasswd/32_chgpasswd_invalid_group/config/etc/group ).
- User references in admin/member fields relate to [`passwd`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/chgpasswd/32_chgpasswd_invalid_group/config/etc/passwd ).

**Integration role**
- Ensures `chgpasswd`/group tooling runs against a plausible shadow-enabled environment.
- Helps confirm invalid target handling is not caused by missing shadow-group backing data.

**Risks**
- Inconsistent member/admin lists vs `group` can produce side effects in tools that reconcile both files.
- Mixed password markers (`*`, `x`) may exercise different internal branches unexpectedly if test scope is narrow.

**Study notes**
- Verify whether the test expects updates to `gshadow` even on failure.
- Check if unknown-group rejection occurs before any write lock/write attempt on `gshadow`.

---

### FILE: `sources/base-system/shadow/tests/grouptools/chgpasswd/32_chgpasswd_invalid_group/config/etc/passwd`

**Purpose**
- User account fixture for the same test environment.
- Provides user namespace referenced by group/group-shadow memberships and ownership defaults.

**Important symbols / configuration**
- Standard `/etc/passwd` format: `user:passwd:UID:GID:GECOS:home:shell`.
- Includes system/service accounts and test user `foo:x:1000:1000::/home/foo:/bin/false`.
- `Debian-exim` and `foo` use non-login shells (`/bin/false`), indicating test fixture realism rather than interactive use.

**Dependencies**
- Complements [`shadow`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/chgpasswd/32_chgpasswd_invalid_group/config/etc/shadow ) for password-aging/auth state.
- Referenced by `group`/`gshadow` member fields (string-level linkage by username).

**Integration role**
- Stabilizes account resolution behavior for group tools during test execution.
- Reduces ambiguity: failures should map to invalid group target, not unknown user baseline.

**Risks**
- If test input uses usernames absent here, observed error may change from group-focused to user-focused validation.
- UID/GID realism can trigger distro-specific assumptions in helper scripts.

**Study notes**
- For this case, user data is mostly supporting context; primary assertion likely targets group-name validation path.
- Still useful to confirm `foo` exists because many memberships include it.

---

### FILE: `sources/base-system/shadow/tests/grouptools/chgpasswd/32_chgpasswd_invalid_group/config/etc/shadow`

**Purpose**
- Shadow password fixture matching `passwd` accounts for the test sandbox.
- Supplies locked/hashed password states and aging fields expected by shadow-utils.

**Important symbols / configuration**
- `/etc/shadow` format: `user:hash:lastchg:min:max:warn:inactive:expire:reserved`.
- `root` has an actual hash; many system users are `*` (locked/no login), `Debian-exim` and `foo` use `!`.
- Consistent aging defaults (`0:99999:7`) across most entries.

**Dependencies**
- Must remain account-name aligned with [`passwd`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/chgpasswd/32_chgpasswd_invalid_group/config/etc/passwd ).
- Not directly a group DB, but part of full NSS/shadow test environment for shadow-utils binaries.

**Integration role**
- Prevents auth/account backend errors unrelated to group operations during `chgpasswd` execution.
- Supports deterministic behavior when tooling checks account validity while processing group password updates.

**Risks**
- Any account mismatch with `passwd` can cause precondition failures and mask the intended invalid-group assertion.
- Real hash for `root` is test data; if reused outside isolated tests, it is a security concern.

**Study notes**
- In invalid-group tests, this file is mostly environmental scaffolding.
- Confirm test harness isolates these fixtures from host `/etc/*` to avoid accidental coupling.

