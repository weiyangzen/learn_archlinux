# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/17_chpasswd_password_MD5/config/etc/gshadow

Source group: `group-007611-79bd8d9bb84e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/chpasswd-PAM/17_chpasswd_password_MD5/config/etc/group`
- **Purpose:** Static group database fixture for the `chpasswd-PAM` MD5 test case; defines baseline GID/name mapping and group membership state.
- **Important symbols/config:**
  - Format is `group_name:password_field:GID:members`.
  - Most entries use `x` in password field (shadowed group passwords expected in `gshadow`).
  - Includes standard system groups (`root`, `daemon`, `shadow`, `sudo`, `nogroup`) plus service groups (`www-data`, `Debian-exim`).
  - No explicit members listed (empty member columns).
- **Dependencies:** Must stay consistent with `passwd` primary GIDs and `gshadow` group names.
- **Integration role:** Provides deterministic group namespace for auth/account tool tests so password-change behavior is isolated from host system state.
- **Risks:** UID/GID drift vs companion files can cause misleading test failures unrelated to `chpasswd` logic.
- **Study notes:** Check cross-file invariants: every referenced GID/user group should exist and match exactly.

### `sources/base-system/shadow/tests/usertools/chpasswd-PAM/17_chpasswd_password_MD5/config/etc/gshadow`
- **Purpose:** Shadow-group fixture paired with `group`; controls group password/admin/member metadata.
- **Important symbols/config:**
  - Format is `group_name:encrypted_password:admins:members`.
  - Most groups use `*` (group password disabled/locked).
  - `crontab` and `Debian-exim` use `x` in second field (not `*`), which is notable and intentional in fixture data.
  - Admin/member lists are empty throughout.
- **Dependencies:** Must mirror group names from `etc/group`; parsers in shadow utilities rely on one-to-one name alignment.
- **Integration role:** Ensures group-shadow lookup paths work during PAM-backed password update tests.
- **Risks:** Any mismatch with `group` can break account DB parsing before `chpasswd` behavior is exercised.
- **Study notes:** Compare `*`, `x`, and `!` semantics across `gshadow`/`shadow` to understand lock/placeholder behavior in tests.

### `sources/base-system/shadow/tests/usertools/chpasswd-PAM/17_chpasswd_password_MD5/config/etc/passwd`
- **Purpose:** User account fixture defining login identities, UID/GID bindings, homes, and shells for the test sandbox.
- **Important symbols/config:**
  - Format is `user:passwd_placeholder:UID:GID:GECOS:home:shell`.
  - Uses `x` placeholder for shadowed passwords.
  - Contains mostly system/service users; `root` shell is `/bin/bash`, many system users use `/bin/sh`, `Debian-exim` uses `/bin/false`.
  - `nobody` uses UID/GID `65534`.
- **Dependencies:** Must align with `shadow` usernames and `group` GIDs; consumed by NSS/account-management code paths used by `chpasswd`.
- **Integration role:** Supplies stable account records so password-hash update assertions focus on `/etc/shadow` content.
- **Risks:** Missing user in `shadow` or wrong primary GID can invalidate PAM/account tests early.
- **Study notes:** Track which accounts are expected to be login-capable vs service-only via shell choice and lock state in `shadow`.

### `sources/base-system/shadow/tests/usertools/chpasswd-PAM/17_chpasswd_password_MD5/config/etc/shadow`
- **Purpose:** Password-aging and hash fixture central to validating MD5 password handling in `chpasswd-PAM` test 17.
- **Important symbols/config:**
  - Format is `user:hash_or_lock:lastchg:min:max:warn:inactive:expire:reserved`.
  - `root` has MD5-style hash (`$1$...`), directly indicating the MD5 focus of this test.
  - Many accounts use `*` (locked/unusable password); `Debian-exim` uses `!` (explicit lock marker).
  - Aging defaults are mostly `0:99999:7`.
- **Dependencies:** Must map exactly to `passwd` usernames; parsed by shadow/PAM stack during password update operations.
- **Integration role:** Primary assertion target for whether `chpasswd` applies or preserves MD5 hashing behavior under PAM configuration.
- **Risks:** MD5 (`$1$`) is cryptographically weak; acceptable for legacy regression testing but risky if reused outside isolated tests.
- **Study notes:** Distinguish lock markers (`*` vs `!`) and hash prefix semantics (`$1$` MD5) when interpreting expected outcomes.

