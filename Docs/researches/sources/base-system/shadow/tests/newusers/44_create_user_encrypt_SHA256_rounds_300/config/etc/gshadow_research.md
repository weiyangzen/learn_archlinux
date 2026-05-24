# Research: sources/base-system/shadow/tests/newusers/44_create_user_encrypt_SHA256_rounds_300/config/etc/gshadow

Source group: `group-006774-222a908052b6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/newusers/44_create_user_encrypt_SHA256_rounds_300/config/etc/group`

- **Purpose**: Baseline `/etc/group` fixture for the `newusers` test case; defines system groups and fixed GIDs before user creation/encryption behavior is tested.
- **Important symbols/config**:
  - Format: `group_name:password_placeholder:GID:members`.
  - Mostly `x` in password field (shadowed group passwords via `/etc/gshadow`).
  - Contains canonical low-numbered system groups plus `users:100`, `nogroup:65534`, and service groups like `crontab:101`, `Debian-exim:102`.
- **Dependencies**:
  - Must align with `/etc/gshadow` group names.
  - Referenced by `/etc/passwd` primary GIDs (e.g., `www-data` user -> group 33).
- **Integration role**: Provides group namespace for account creation path exercised by `newusers`; ensures deterministic GID mapping in test environment.
- **Risks**:
  - If any GID/group name diverges from `passwd`/`gshadow`, tests may fail for wrong reason (fixture inconsistency vs encryption logic).
  - Hardcoded distro-style IDs may be non-portable if test assumptions change.
- **Study notes**: Validate one-to-one group-name coverage with `gshadow`; verify users in `passwd` have existing primary groups here.

---

## FILE: `sources/base-system/shadow/tests/newusers/44_create_user_encrypt_SHA256_rounds_300/config/etc/gshadow`

- **Purpose**: Companion secure group database fixture (`/etc/gshadow`) for the same baseline group set.
- **Important symbols/config**:
  - Format: `group_name:password:admins:members`.
  - Most entries use `*` (group password disabled/locked).
  - `crontab` and `Debian-exim` use `x` instead of `*`, which is notable and intentional in fixture data.
- **Dependencies**:
  - Group names should mirror `/etc/group` exactly.
  - Parsed by shadow-group tooling when resolving group password/admin metadata.
- **Integration role**: Ensures group password/admin fields exist during test execution so `newusers`/related tools operate against realistic dual-file group data.
- **Risks**:
  - `*` vs `x` semantics can affect lock-state expectations if test code checks them.
  - Missing/extra group names relative to `/etc/group` can produce parser or reconciliation errors.
- **Study notes**: Focus on field-2 semantics (`*`, `!`, `x`) and whether test logic treats them differently or only requires parseability.

---

## FILE: `sources/base-system/shadow/tests/newusers/44_create_user_encrypt_SHA256_rounds_300/config/etc/passwd`

- **Purpose**: Baseline `/etc/passwd` fixture with standard system/service accounts used before adding new user(s).
- **Important symbols/config**:
  - Format: `user:x:UID:GID:GECOS:home:shell`.
  - `x` indicates hashed passwords stored in `/etc/shadow`.
  - Includes service accounts and edge shells (`/bin/false` for `Debian-exim`, `/bin/sync` for `sync`).
  - `nobody` uses UID/GID `65534`.
- **Dependencies**:
  - UID/GID references must map to `/etc/group`.
  - Username set should match `/etc/shadow` for password-aging/auth fields.
- **Integration role**: Supplies account identity and login shell/home metadata; `newusers` extends this file during test.
- **Risks**:
  - Any missing shadow counterpart or invalid shell/home path assumptions can break account-tool behavior unrelated to hash algorithm tests.
  - Root/user service entries may influence tests if code iterates all accounts.
- **Study notes**: Check username parity with `shadow` and GID parity with `group`; note this file does **not** contain hash algorithm/round settings itself.

---

## FILE: `sources/base-system/shadow/tests/newusers/44_create_user_encrypt_SHA256_rounds_300/config/etc/shadow`

- **Purpose**: Baseline `/etc/shadow` fixture for password/auth-aging state prior to `newusers` operations.
- **Important symbols/config**:
  - Format: `user:password_hash_or_marker:lastchg:min:max:warn:inactive:expire:reserved`.
  - Many system users use `*` (login disabled), `Debian-exim` uses `!` (locked).
  - `root` has empty password field (`root::...`), meaning no hash present in fixture.
  - Aging values mostly `12977`/`12991`, `0:99999:7`.
- **Dependencies**:
  - Username list should match `/etc/passwd`.
  - Consumed by shadow utilities for password update and policy handling.
- **Integration role**: Critical auth-state baseline against which new encrypted password entries (SHA256 with rounds from test scenario) are likely asserted.
- **Risks**:
  - Empty root password field may be risky outside isolated tests; acceptable only as fixture.
  - If test assertions assume specific lock markers (`*` vs `!`), fixture edits can cause subtle failures.
- **Study notes**: Distinguish account lock markers from real hashes; encryption-round verification likely occurs on newly added/updated entries, not these preloaded system ones.

