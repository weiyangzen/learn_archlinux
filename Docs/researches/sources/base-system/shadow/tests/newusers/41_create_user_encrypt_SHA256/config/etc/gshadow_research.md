# Research: sources/base-system/shadow/tests/newusers/41_create_user_encrypt_SHA256/config/etc/gshadow

Source group: `group-006753-51cf3b90f5a6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/newusers/41_create_user_encrypt_SHA256/config/etc/group`

- **Purpose:** Baseline group database fixture for a `newusers` test scenario; defines pre-existing system and service groups before user creation.
- **Important symbols/configuration:** Standard `/etc/group` format `name:passwd:GID:members`. Most groups use `x` in passwd field (shadowed group passwords). Includes canonical low GIDs (`root:0`, `daemon:1`, etc.), `users:100`, `nogroup:65534`, and service groups like `www-data`, `crontab`, `Debian-exim`.
- **Dependencies:** Consumed with matching `passwd/gshadow` fixtures and shadow-utils tooling (`newusers`, group parsing logic). Relies on consistency with `gshadow` names/GIDs.
- **Integration role:** Establishes deterministic GID namespace so test assertions can focus on whether `newusers` adds user/group entries and SHA-256 password behavior, not baseline account variance.
- **Risks:** Fixture drift if a test assumes distro-specific group sets; mismatched group presence vs `gshadow` or `passwd` can cause parser/check failures; fixed numeric IDs can collide with test-created IDs if not isolated.
- **Study notes:** `members` fields are empty everywhere, so supplementary membership behavior is likely not under test here.

## FILE: `sources/base-system/shadow/tests/newusers/41_create_user_encrypt_SHA256/config/etc/gshadow`

- **Purpose:** Shadowed group credential/administration fixture paired with `/etc/group`.
- **Important symbols/configuration:** `/etc/gshadow` format `name:passwd:admins:members`. Most entries use `*` (no usable group password). `crontab` and `Debian-exim` use `x`, signaling indirection/managed password state rather than plaintext.
- **Dependencies:** Must stay name-aligned with `/etc/group`; interpreted by shadow-utils group management and consistency checks.
- **Integration role:** Provides complete group-security context so `newusers` runs against realistic group metadata, preventing false positives from missing `gshadow`.
- **Risks:** Inconsistent locking markers (`*` vs `x`) can be semantically meaningful in some tools; missing corresponding group entries would break integrity checks.
- **Study notes:** Admin/member lists are empty, indicating no delegated group admins in this fixture.

## FILE: `sources/base-system/shadow/tests/newusers/41_create_user_encrypt_SHA256/config/etc/passwd`

- **Purpose:** Baseline account identity fixture for the test rootfs/chroot used by `newusers`.
- **Important symbols/configuration:** `/etc/passwd` format `name:passwd:UID:GID:GECOS:home:shell`. Password field is uniformly `x` (actual hashes in `/etc/shadow`). Includes system users and service accounts (`www-data`, `Debian-exim`), plus `nobody` with UID/GID `65534`.
- **Dependencies:** Coupled to `/etc/shadow` (same usernames) and `/etc/group` (primary GIDs must exist). Consumed by NSS/shadow-utils parsers during user creation.
- **Integration role:** Defines pre-existing UID/GID and login shells so the test can validate additive behavior of `newusers` and avoid accidental collisions.
- **Risks:** UID/GID mismatch with group file can invalidate fixture; shell/home defaults may affect scripts that assume login capability (`/bin/false` for `Debian-exim`).
- **Study notes:** No regular interactive non-root user exists initially, which simplifies detecting newly created user records.

## FILE: `sources/base-system/shadow/tests/newusers/41_create_user_encrypt_SHA256/config/etc/shadow`

- **Purpose:** Secure password-aging fixture used to validate account/password state during `newusers` execution.
- **Important symbols/configuration:** `/etc/shadow` format `name:hash:lastchg:min:max:warn:inactive:expire:reserved`. Most system accounts have `*` (locked/no password). `Debian-exim` has `!` (explicitly locked). `root` has an **empty hash field** (`root::...`), not locked by marker.
- **Dependencies:** Must align with `/etc/passwd` usernames; behavior depends on shadow-utils interpretation of lock markers and aging fields.
- **Integration role:** Critical for encryption-method tests: provides baseline so newly created user hash format (expected SHA-256 for this case) can be compared without ambiguity from existing hashes.
- **Risks:** Empty root hash can be interpreted as passwordless login in some contexts; day-count fields are static and may become semantically stale if tests assert on absolute aging data.
- **Study notes:** Since no existing account has a modern explicit hash string, any SHA-256 hash introduced by the test should be easy to identify in diffs/assertions.

