# Research: sources/base-system/shadow/tests/newusers/42_create_user_encrypt_SHA512-PAM/config/etc/gshadow

Source group: `group-006757-ccf17c04ea1e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config/etc/group`
- **Purpose**: Baseline group database fixture for `shadow/tests/newusers/42_create_user_encrypt_SHA512-PAM`, providing deterministic GID/name mappings before `newusers` runs.
- **Important symbols/configuration**:
  - Standard format: `group_name:password_placeholder:GID:members`.
  - Most entries use `x` in password field (shadowed group passwords in `gshadow`).
  - Includes key system/admin groups: `root(0)`, `sudo(27)`, `shadow(42)`, `users(100)`, plus service groups like `www-data(33)`, `Debian-exim(102)`.
  - Empty member lists across all groups.
- **Dependencies**:
  - Must stay consistent with `gshadow` entries (same group names).
  - Referenced by NSS/libc and `newusers`/`groupadd` logic during account creation.
- **Integration role in test**:
  - Supplies known pre-existing group namespace and GID occupancy so test can verify how new user/group creation behaves under PAM+SHA512 settings.
- **Risks**:
  - Drift with `gshadow` or `passwd` primary GIDs can cause test failures unrelated to password encryption logic.
  - Reusing real distro-style IDs may hide assumptions about distro-specific defaults.
- **Study notes**:
  - Check whether target test user expects auto-created primary group or reuse of existing groups.
  - Confirm whether test asserts unchanged system groups after `newusers`.

## `config/etc/gshadow`
- **Purpose**: Shadow group-password fixture paired with `group`, controlling secure group auth/admin metadata for the same test setup.
- **Important symbols/configuration**:
  - Format: `group_name:encrypted_or_lock:admins:members`.
  - Most groups have `*` (group password disabled/locked).
  - `crontab` and `Debian-exim` use `x` instead of `*`, signaling different placeholder semantics in this fixture.
  - No admins or members listed.
- **Dependencies**:
  - One-to-one name alignment with `group` is required.
  - Consumed by shadow utilities and PAM-aware account tools when group security state is evaluated.
- **Integration role in test**:
  - Ensures group-side shadow data exists so `newusers` runs in an environment resembling a shadow-enabled Linux system.
- **Risks**:
  - `*` vs `x` inconsistency across groups may be intentional but can complicate portability if parser expectations differ.
  - Missing/misaligned entries can break group operations or cause noisy failures.
- **Study notes**:
  - Verify whether the test checks strict file equality post-run or only user/password outcomes.
  - Useful to inspect neighboring test cases for expected `gshadow` mutation patterns.

## `config/etc/passwd`
- **Purpose**: Baseline account database for system users before invoking `newusers` in SHA512+PAM scenario.
- **Important symbols/configuration**:
  - Format: `login:x:UID:GID:GECOS:home:shell`.
  - Password field is `x` (actual password hashes in `shadow`).
  - Contains only system/service identities (`root`, `daemon`, `www-data`, `Debian-exim`, etc.); no regular human user entry.
  - Shell diversity (`/bin/bash`, `/bin/sh`, `/bin/false`) models realistic service account constraints.
- **Dependencies**:
  - UID/GID values must map to groups in `group`.
  - Username set must align with `shadow` entries.
  - Used by NSS/libc and by `newusers` when deciding whether to create vs update users.
- **Integration role in test**:
  - Defines deterministic “before” state for user existence checks and UID/GID collision behavior during batch account creation.
- **Risks**:
  - Any mismatch with `shadow` (missing user or different ordering if order-sensitive checks exist) can invalidate test intent.
  - Root has interactive shell and blank hash in `shadow`; acceptable for fixture, but security-nonrepresentative.
- **Study notes**:
  - Confirm whether target test input adds a brand-new user or updates an existing login.
  - Check if test asserts UID allocation policy or only password hash algorithm.

## `config/etc/shadow`
- **Purpose**: Secure password-aging fixture backing `passwd`, central to validating SHA512 password encryption behavior via PAM.
- **Important symbols/configuration**:
  - Format: `login:hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - Most service users use `*` (locked/no login); `Debian-exim` uses `!` (locked).
  - `root` has empty hash field (`root::...`), indicating no stored password hash at baseline.
  - Aging defaults largely `0:99999:7`, consistent across entries.
- **Dependencies**:
  - Must include same usernames as `passwd`.
  - Interacts with PAM stack and `libxcrypt`/`crypt(3)` behavior when `newusers` writes hashes.
- **Integration role in test**:
  - Provides pre-state to detect whether `newusers` writes a new SHA512-formatted hash for created/updated account and updates aging fields correctly.
- **Risks**:
  - Blank root hash could affect tools that treat empty password as special case.
  - Aging day counts (`12977`, `12991`) are static and old; date-sensitive assertions may be brittle if test computes relative values.
- **Study notes**:
  - In this fixture, no visible `$6$...` SHA512 hashes yet; likely expected as post-operation output, not precondition.
  - Validate whether PAM config in this test controls hash algorithm independently of `ENCRYPT_METHOD` defaults.

