# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/22_chpasswd_password_SHA512/config/etc/gshadow

Source group: `group-007631-3b4dedd0db5d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/22_chpasswd_password_SHA512/config/etc/group`

- **Purpose**: Baseline `/etc/group` fixture for a `shadow` test case; defines system groups and GIDs used when `chpasswd` runs under PAM in an isolated test config.
- **Important symbols/config**:
  - Standard system groups (`root`, `daemon`, `shadow`, `sudo`, `users`, `nogroup`, etc.).
  - Numeric GID mapping is explicit and stable (for example `shadow:x:42:`, `nogroup:x:65534:`).
  - Most member lists are empty, so group membership side effects are minimized.
- **Dependencies**:
  - Must stay aligned with `passwd` primary GIDs and `gshadow` group names.
  - Consumed by libc/NSS lookup paths during account/password operations.
- **Integration role**:
  - Provides deterministic group namespace for this test scenario so password updates are not confounded by host group state.
- **Risks**:
  - If names/GIDs drift from `passwd`/`gshadow`, account resolution or validation behavior may differ from intended fixture semantics.
- **Study notes**:
  - This file is mostly identity scaffolding, not the direct password target, but consistency is critical for reproducible user-tool tests.

## FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/22_chpasswd_password_SHA512/config/etc/gshadow`

- **Purpose**: Shadow-group counterpart to `/etc/group` for the same test fixture.
- **Important symbols/config**:
  - Entries mirror group names from `/etc/group`.
  - Most groups use `*` in password field (non-usable group password).
  - `crontab` and `Debian-exim` use `x`, indicating group password data expected elsewhere/placeholder semantics.
- **Dependencies**:
  - Name-level synchronization with `/etc/group` is required.
  - Used by shadow-aware group utilities during validation/parsing.
- **Integration role**:
  - Ensures full shadow stack behavior is exercised, not just plain group file parsing.
- **Risks**:
  - Any missing/mismatched group entry can produce test-only failures unrelated to `chpasswd` hashing behavior.
- **Study notes**:
  - Even when testing user password updates, shadow-group completeness helps avoid incidental failures in PAM/account modules.

## FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/22_chpasswd_password_SHA512/config/etc/passwd`

- **Purpose**: Baseline `/etc/passwd` fixture containing system accounts for the test environment.
- **Important symbols/config**:
  - `root` UID/GID `0:0`, shell `/bin/bash`.
  - Typical system users (`daemon`, `www-data`, `nobody`, `Debian-exim`) with expected homes/shells.
  - Password field is `x`, so actual password hashes are delegated to `/etc/shadow`.
- **Dependencies**:
  - Must align with `/etc/shadow` usernames and `/etc/group` primary GIDs.
  - PAM/account tooling depends on consistent UID/GID/name mappings.
- **Integration role**:
  - Defines which accounts exist for `chpasswd` input processing and post-update verification.
- **Risks**:
  - User mismatch with `/etc/shadow` (missing or extra entries) can invalidate test assumptions.
  - Shell/home values could affect modules that enforce account policy beyond password hash update.
- **Study notes**:
  - This is a controlled legacy-style account set resembling Debian defaults, useful for deterministic regression tests.

## FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/22_chpasswd_password_SHA512/config/etc/shadow`

- **Purpose**: Password-aging and hash fixture for accounts in this test case; primary target for `chpasswd` behavior validation.
- **Important symbols/config**:
  - `root` has hash `$1$...` (MD5-crypt format), not SHA-512 (`$6$`), indicating a pre-update baseline state.
  - Most non-login/system users are locked with `*`; `Debian-exim` uses `!`.
  - Aging fields are populated (`lastchg:min:max:warn` like `12977:0:99999:7`).
- **Dependencies**:
  - Must match usernames from `/etc/passwd`.
  - Parsed/rewritten by `chpasswd` + PAM stack according to test policy.
- **Integration role**:
  - Core artifact for asserting whether `chpasswd` with PAM produces the expected SHA-512 password result in this scenario.
- **Risks**:
  - Because baseline `root` hash is MD5-style, assertions must check transformation outcome carefully to avoid false positives.
  - Incorrect aging-field handling could cause regressions even if hash algorithm changes correctly.
- **Study notes**:
  - For this test name (`...password_SHA512`), key observation is likely “initial non-SHA512 hash -> expected SHA512 hash after command,” with locking semantics for service users preserved.

