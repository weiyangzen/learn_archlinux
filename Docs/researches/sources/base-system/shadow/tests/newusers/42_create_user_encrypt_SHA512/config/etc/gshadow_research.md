# Research: sources/base-system/shadow/tests/newusers/42_create_user_encrypt_SHA512/config/etc/gshadow

Source group: `group-006760-26c93fc91dec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/newusers/42_create_user_encrypt_SHA512/config/etc/group`
- **Purpose**: Baseline group database fixture for the `newusers` SHA512 test scenario.
- **Important symbols/config**:
  - Format is `name:passwd_placeholder:GID:members`.
  - Mostly `x` in password field (password data expected in `gshadow`).
  - Includes many system groups plus `users` (GID 100), `nogroup` (65534), and service groups like `crontab` (101), `Debian-exim` (102).
- **Dependencies**:
  - Must align with `passwd` primary GIDs.
  - Must align with `gshadow` group names.
- **Integration role**:
  - Provides stable pre-state so `newusers` can add/modify users without group-resolution failures.
- **Risks**:
  - Name/GID mismatch with `passwd` or `gshadow` can cause test failures unrelated to SHA512 logic.
  - Duplicate/changed GIDs would alter expected behavior.
- **Study notes**:
  - This fixture looks Debian-like and intentionally includes standard low-numbered system groups to mimic a realistic base system.

### `sources/base-system/shadow/tests/newusers/42_create_user_encrypt_SHA512/config/etc/gshadow`
- **Purpose**: Secure group-shadow companion fixture for `group`.
- **Important symbols/config**:
  - Format `name:passwd:admins:members`.
  - Most groups use `*` (non-usable/disabled group password).
  - `crontab` and `Debian-exim` use `x` placeholders.
- **Dependencies**:
  - Group names must match `group` exactly.
  - Consumed by shadow/group management tooling during `newusers` flows.
- **Integration role**:
  - Ensures group password/admin metadata exists and is parseable during account provisioning tests.
- **Risks**:
  - Any missing group entry relative to `group` may produce parsing or sync issues.
  - Divergent placeholder semantics (`*` vs `x`) may matter if test assertions are strict.
- **Study notes**:
  - Empty admin/member lists across all entries keep focus away from supplementary group membership logic.

### `sources/base-system/shadow/tests/newusers/42_create_user_encrypt_SHA512/config/etc/passwd`
- **Purpose**: Baseline account database fixture prior to running `newusers`.
- **Important symbols/config**:
  - Format `user:x:UID:GID:GECOS:home:shell`.
  - System/service accounts only; no normal interactive user beyond `root`.
  - `x` indicates password hashes expected in `shadow`.
  - `Debian-exim` has `/bin/false`; `nobody` uses UID/GID `65534`.
- **Dependencies**:
  - Primary GIDs must exist in `group`.
  - Account names must exist in `shadow`.
- **Integration role**:
  - Defines initial namespace of UIDs/usernames so `newusers` creation/encryption behavior can be tested deterministically.
- **Risks**:
  - UID/GID drift or missing entries can shift failures from crypto behavior to identity resolution.
  - Shell/home defaults may influence side effects in broader integration tests.
- **Study notes**:
  - Fixture is minimal but realistic, likely intended to isolate new account creation and password-hash handling.

### `sources/base-system/shadow/tests/newusers/42_create_user_encrypt_SHA512/config/etc/shadow`
- **Purpose**: Password-aging and hash store fixture paired with `passwd`.
- **Important symbols/config**:
  - Format `user:hash_or_lock:lastchg:min:max:warn:inactive:expire:reserved`.
  - Most service users use `*` (locked/non-login).
  - `Debian-exim` uses `!` (locked).
  - `root` has empty password field (`root::...`), with aging values present.
- **Dependencies**:
  - Must stay name-synchronized with `passwd`.
  - Parsed by `newusers`/shadow utilities when applying SHA512 encryption behavior.
- **Integration role**:
  - Provides preexisting hash/lock state so test can validate how new entries are encrypted and written.
- **Risks**:
  - Empty root password may be security-sensitive outside isolated test fixtures.
  - Inconsistent lock markers (`*` vs `!`) can affect login semantics and strict-output assertions.
- **Study notes**:
  - Aging fields (`0:99999:7`) are uniform, reducing confounding variables when verifying encryption-specific outcomes.

