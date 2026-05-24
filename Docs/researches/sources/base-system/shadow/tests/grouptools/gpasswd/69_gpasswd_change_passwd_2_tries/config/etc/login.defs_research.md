# Research: sources/base-system/shadow/tests/grouptools/gpasswd/69_gpasswd_change_passwd_2_tries/config/etc/login.defs

Source group: `group-006001-a06123f5e5c8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config/etc/group`
**Purpose**
Defines baseline UNIX groups for the test rootfs/chroot used by `gpasswd` test case `69_gpasswd_change_passwd_2_tries`.

**Important symbols/config**
- Standard system groups plus test group: `foo:x:1000:`.
- `users:x:100:` exists separately from `foo`.
- Password field is `x` (group passwords expected in `gshadow`).

**Dependencies**
- Must stay consistent with `gshadow` group names and with `passwd` primary GIDs.
- `foo` GID `1000` aligns with user records in `passwd` (`foo`, `myuser` both primary group 1000).

**Integration role**
- Supplies the visible group database that `gpasswd` targets when changing a group password (likely group `foo` in this test family).

**Risks / study notes**
- Any mismatch with `gshadow` can cause `gpasswd` failures unrelated to retry logic.
- Sparse member lists in `group` are expected because membership is effectively managed via `gshadow`.

---

## `config/etc/gshadow`
**Purpose**
Stores secure group metadata for the same test environment, including group password/admin/member fields used by `gpasswd`.

**Important symbols/config**
- Format: `group:passwd:admins:members`.
- Most groups are locked with `*`.
- `users:*:myuser:` marks `myuser` as group admin of `users`.
- `foo:*::` exists and is locked initially (candidate for password change test).
- `crontab:x::` and `Debian-exim:x::` are notable non-`*` password markers.

**Dependencies**
- Group names must exactly match `group`.
- `myuser` referenced here must exist in `passwd`.

**Integration role**
- Primary file mutated by `gpasswd`; retry behavior in this test likely validates interactive password confirmation before writing new hash/state here.

**Risks / study notes**
- `*`/`x` semantics are subtle; wrong expectation can misread whether a group password is set vs unusable.
- If the test expects only `foo` to change, unrelated nonstandard entries (`x`) could be noise/confounders.

---

## `config/etc/login.defs`
**Purpose**
Provides shadow-suite defaults for account/password behavior in the test image.

**Important symbols/config**
- `PASS_MAX_DAYS 99999`, `PASS_MIN_DAYS 0`, `PASS_WARN_AGE 7`.
- `UID_MIN/GID_MIN 1000`, aligning test users/groups at 1000+.
- `ENCRYPT_METHOD` commented out (hash choice delegated to libc/PAM defaults).
- `LOGIN_RETRIES 5` present, but many auth controls are marked PAM-obsoleted.

**Dependencies**
- Parsed by shadow tools as global defaults; may affect utilities indirectly but `gpasswd` behavior is mostly driven by `group/gshadow`.

**Integration role**
- Stabilizes environment so tests run with deterministic baseline defaults, even if this specific case mostly exercises group-password prompt logic.

**Risks / study notes**
- Easy to over-attribute behavior to this file; many settings are ignored when PAM controls auth flow.
- For retry-count tests, distinguish `gpasswd`’s own prompt loop from `LOGIN_RETRIES`/PAM retry logic.

---

## `config/etc/passwd`
**Purpose**
Defines user identities and primary group mappings for the test scenario.

**Important symbols/config**
- Test principals:
  - `foo:x:1000:1000:::/bin/false`
  - `myuser:x:1001:1000:::/bin/bash`
- `myuser` has login shell `/bin/bash`; `foo` is non-login (`/bin/false`).
- Primary GID linkage to group `foo` (1000).

**Dependencies**
- UID/GID links must match `group`.
- User names referenced in `gshadow` (`myuser`) must exist here.

**Integration role**
- Provides actor accounts for invoking `gpasswd` and validating authorization/membership effects.

**Risks / study notes**
- If tests run as `myuser`, shell/lock state matters; `foo` cannot be used as normal login user.
- Primary-group coupling (`myuser` -> GID 1000) may unintentionally grant permissions in tests if not accounted for.

---

## `config/etc/shadow`
**Purpose**
Stores password aging and password hashes/locks for users in the test environment.

**Important symbols/config**
- `root` has an MD5-style hash (`$1$...`), others mostly locked (`*` or `!`).
- `foo:!:` locked account.
- `myuser::12977:...` has empty password field (passwordless local account in this fixture).

**Dependencies**
- Must align 1:1 with `passwd` usernames.
- Interacts with authentication path if test invokes `gpasswd` as non-root user requiring user password verification.

**Integration role**
- Enables/blocks authentication paths during `gpasswd` operations; crucial when validating retry behavior tied to password prompts.

**Risks / study notes**
- Empty password for `myuser` can materially change prompt/auth behavior versus locked or hashed accounts.
- Legacy MD5 root hash indicates fixture realism, not production security guidance.

