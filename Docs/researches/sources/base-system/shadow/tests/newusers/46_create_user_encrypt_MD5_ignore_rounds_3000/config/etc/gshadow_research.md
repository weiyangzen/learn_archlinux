# Research: sources/base-system/shadow/tests/newusers/46_create_user_encrypt_MD5_ignore_rounds_3000/config/etc/gshadow

Source group: `group-006780-cd3a2bc3d759`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/newusers/46_create_user_encrypt_MD5_ignore_rounds_3000/config/etc/group`

- **Purpose:** Static `/etc/group` fixture for a `shadow` `newusers` test case; defines baseline groups/GIDs before test execution.
- **Important symbols/configuration:** Standard system groups (`root`, `daemon`, `sudo`, `users`, `nogroup`) with fixed GIDs; no explicit members listed (empty member field).
- **Dependencies:** Must stay numerically aligned with `/etc/passwd` primary GIDs and `/etc/gshadow` group names.
- **Integration role:** Provides group database input used by NSS/libc and `shadow` tooling during test setup and account creation.
- **Risks:** Any accidental GID/name mismatch against `passwd`/`gshadow` can cause user/group resolution failures and false test outcomes.
- **Study notes:** Presence of Debian-style service groups (e.g., `Debian-exim`) indicates distro-like baseline, useful for realistic account-management behavior.

### `sources/base-system/shadow/tests/newusers/46_create_user_encrypt_MD5_ignore_rounds_3000/config/etc/gshadow`

- **Purpose:** Secure group-password/admin metadata fixture paired with `/etc/group`.
- **Important symbols/configuration:** Most entries use `*` (group password disabled/locked style); `crontab` and `Debian-exim` use `x`; admin/member lists are empty.
- **Dependencies:** Requires one-to-one name correspondence with `/etc/group`; consumed by `gpasswd`/`newgrp`/group-management logic in `shadow`.
- **Integration role:** Ensures the test environment has a complete group security database, not just plain group entries.
- **Risks:** Divergence from `/etc/group` can break group operations; special password markers (`*`, `x`) may affect edge-case behavior if test assumptions change.
- **Study notes:** This file does not encode user password hashing policy directly; it supports group-side consistency around account operations.

### `sources/base-system/shadow/tests/newusers/46_create_user_encrypt_MD5_ignore_rounds_3000/config/etc/passwd`

- **Purpose:** Baseline user account database fixture for the test.
- **Important symbols/configuration:** System users with fixed UID/GID pairs; shell/home conventions (`/bin/sh`, `/bin/bash`, `/bin/false`); password field is `x` (shadowed passwords).
- **Dependencies:** Primary GIDs must exist in `/etc/group`; corresponding password/aging records must exist in `/etc/shadow`.
- **Integration role:** Input to `newusers` account creation/update path, UID/GID conflict checks, and identity resolution during test run.
- **Risks:** UID/GID drift or missing shadow entries can produce misleading failures unrelated to the MD5-rounds behavior under test.
- **Study notes:** `x` in password field confirms password hashes are expected in `/etc/shadow`, which is where encryption-result assertions likely matter.

### `sources/base-system/shadow/tests/newusers/46_create_user_encrypt_MD5_ignore_rounds_3000/config/etc/shadow`

- **Purpose:** Baseline secure password/aging database fixture for users in `/etc/passwd`.
- **Important symbols/configuration:** Mixed lock states (`*`, `!`, empty for `root`), plus aging fields (`lastchg:min:max:warn`) set consistently (`0:99999:7` pattern).
- **Dependencies:** Must match usernames from `/etc/passwd`; parsed by PAM/libshadow/`newusers` for password update semantics.
- **Integration role:** Central file for validating password-hash generation behavior in this test family (MD5-related case name), while preserving realistic preexisting accounts.
- **Risks:** Inconsistent lock markers or malformed aging columns can alter authentication/update code paths and mask the target behavior.
- **Study notes:** No explicit “rounds” parameter appears in these fixture lines, implying rounds-handling is likely exercised via `newusers` input/options or other test config, not this baseline file set.

