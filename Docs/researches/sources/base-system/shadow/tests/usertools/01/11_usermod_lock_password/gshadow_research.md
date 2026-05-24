# Research: sources/base-system/shadow/tests/usertools/01/11_usermod_lock_password/gshadow

Source group: `group-007289-73cdcd485cc1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `group` (`.../11_usermod_lock_password/group`)
- **Purpose:** Test fixture for `/etc/group` state in a `usermod` password-lock scenario.
- **Important symbols/config:** Classic `name:x:GID:members` format; includes system groups plus `test1:x:1000:` to align with the test user.
- **Dependencies:** Consumed with matching `passwd`, `shadow`, and `gshadow` fixtures; relies on standard shadow-utils parsing of group entries.
- **Integration role:** Provides group database context so `usermod` operations run against realistic account/group IDs.
- **Risks:** Fixture is distro-shaped (Debian-like groups), so assumptions about exact group set/GIDs may reduce portability across environments.
- **Study notes:** No supplementary members for `test1`; this test appears focused on password lock state, not group membership mutation.

### `gshadow` (`.../11_usermod_lock_password/gshadow`)
- **Purpose:** Secure group database fixture (`/etc/gshadow`) paired with `group`.
- **Important symbols/config:** Format `group:passwd:admins:members`; most entries use `*` (no group password), while `test1:!::` indicates locked/disabled group password field.
- **Dependencies:** Must stay consistent with `group` names; interpreted by shadow-utils group/password management logic.
- **Integration role:** Ensures tests execute with both public (`group`) and secure (`gshadow`) group backends present.
- **Risks:** Divergence between `group` and `gshadow` entries can cause test failures unrelated to password-lock behavior under test.
- **Study notes:** `crontab` and `Debian-exim` use `x` here (distinct from `*`), useful for checking parser handling of mixed token values.

### `passwd` (`.../11_usermod_lock_password/passwd`)
- **Purpose:** `/etc/passwd` fixture defining user identities and account metadata.
- **Important symbols/config:** `test1:x:1000:1000::/home/test1:/bin/sh`; password placeholder `x` means real auth data is expected in `shadow`.
- **Dependencies:** Linked to `shadow` by username; UID/GID coordination with `group` file (`test1` group GID 1000).
- **Integration role:** Supplies account shell/home/UID context while password lock semantics are validated via `shadow`.
- **Risks:** If test harness expects exact user set/order, edits can create noisy diffs or false negatives.
- **Study notes:** Includes typical system users and `Debian-exim` with `/bin/false`, reinforcing this as a realistic baseline snapshot.

### `shadow` (`.../11_usermod_lock_password/shadow`)
- **Purpose:** Core fixture for `/etc/shadow`, where password lock state is actually represented.
- **Important symbols/config:** `test1:!$1$12345678$0jEt1CYOyE.5NxWFMZyZy1:@TODAY@:0:99999:7:::`; leading `!` marks locked password, `$1$...` is MD5-crypt hash, `@TODAY@` is a substitution token (likely resolved by test harness at runtime).
- **Dependencies:** Parsed by shadow-utils (`usermod`/libshadow behavior); must align with `passwd` usernames.
- **Integration role:** Encodes the expected lock-password state for `test1` in the `11_usermod_lock_password` scenario.
- **Risks:** Token expansion failure for `@TODAY@` can break deterministic comparisons; MD5 hash format may be legacy-sensitive in hardened setups.
- **Study notes:** Presence of already-locked `Debian-exim:!:` and `test1:!<hash>` suggests this fixture may represent post-lock expected state or an idempotency case.

