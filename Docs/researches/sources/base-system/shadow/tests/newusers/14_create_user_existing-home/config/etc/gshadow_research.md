# Research: sources/base-system/shadow/tests/newusers/14_create_user_existing-home/config/etc/gshadow

Source group: `group-006651-d15946dea7c6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/newusers/14_create_user_existing-home/config/etc/group`
- **Purpose**: Baseline `/etc/group` fixture for `shadow` `newusers` test case `14_create_user_existing-home`.
- **Important symbols/config**:
  - Standard group record format: `name:passwd_placeholder:GID:members`.
  - Uses mostly `x` in password field (group passwords in `gshadow`).
  - Defines canonical low-ID system groups (`root`, `daemon`, etc.), plus `users` (GID 100), `nogroup` (65534), and `Debian-exim` (102).
- **Dependencies**:
  - Must stay coherent with `gshadow` group names.
  - GIDs should align with `passwd` primary group IDs where applicable.
- **Integration role**:
  - Provides known group namespace so `newusers` can add/modify users without group-resolution ambiguity.
  - Likely supports behavior checks when home exists but account/group setup is otherwise controlled.
- **Risks**:
  - Any mismatch vs `gshadow` or `passwd` can cause false failures unrelated to target behavior.
  - Hardcoded distro-style IDs may make fixture brittle if test assumptions change.
- **Study notes**:
  - Track which groups are intentionally present vs required by test logic.
  - Verify whether supplemental memberships are expected (here member lists are empty).

### `sources/base-system/shadow/tests/newusers/14_create_user_existing-home/config/etc/gshadow`
- **Purpose**: Companion secure group database fixture for the same test environment.
- **Important symbols/config**:
  - Format: `group:passwd:admins:members`.
  - Most entries use `*` (no usable group password).
  - `crontab` and `Debian-exim` use `x`, indicating indirection/managed password state.
- **Dependencies**:
  - Group names must mirror `/etc/group` exactly for parser/account-tool consistency.
- **Integration role**:
  - Ensures `newusers` and related shadow tools run against realistic locked group-password defaults.
- **Risks**:
  - Divergence from `/etc/group` can break group operations in non-obvious ways.
  - `x` vs `*` semantics may matter if tests unexpectedly touch group password handling.
- **Study notes**:
  - Focus on name parity and entry count parity with `/etc/group`.
  - Confirm whether admins/members fields being empty is deliberate for this test.

### `sources/base-system/shadow/tests/newusers/14_create_user_existing-home/config/etc/passwd`
- **Purpose**: Baseline account database fixture before `newusers` applies changes.
- **Important symbols/config**:
  - Format: `user:passwd_placeholder:UID:GID:gecos:home:shell`.
  - Contains only root + system/service accounts; no obvious regular interactive user fixture.
  - `Debian-exim` uses `/bin/false`, `nobody` uses `/nonexistent`, typical service-account hardening.
- **Dependencies**:
  - UID/GID references should correspond to IDs in `/etc/group`.
  - User names must align with `/etc/shadow`.
- **Integration role**:
  - Establishes a clean pre-state for testing creation of a new user where target home directory already exists.
- **Risks**:
  - Inconsistencies with `/etc/shadow` cause auth/account tool errors that can mask test intent.
  - Legacy account set may encode Debian-specific assumptions.
- **Study notes**:
  - Check whether test data intentionally excludes the user being created.
  - Verify home path/shell defaults expected for newly created user are defined elsewhere (not in this file).

### `sources/base-system/shadow/tests/newusers/14_create_user_existing-home/config/etc/shadow`
- **Purpose**: Secure password-aging/auth fixture matching `passwd` baseline accounts.
- **Important symbols/config**:
  - Format: `user:hash_or_marker:lastchg:min:max:warn:inactive:expire:reserved`.
  - `root` has empty password field (passwordless marker in fixture context).
  - Most system accounts use `*` (locked/unusable login); `Debian-exim` uses `!` (explicitly locked).
  - Aging values are uniform (`0:99999:7`) for most entries.
- **Dependencies**:
  - Must remain name-synchronized with `/etc/passwd`.
  - Password-field markers influence login/tool behavior during tests.
- **Integration role**:
  - Provides realistic shadow state so `newusers` behavior is tested in a proper shadow-enabled environment.
- **Risks**:
  - `root` empty password could be hazardous if fixture leaks into non-isolated runtime.
  - Marker differences (`*` vs `!`) can subtly affect account-lock semantics.
- **Study notes**:
  - Distinguish fixture realism from production security expectations.
  - Validate that account-aging fields are not the variable under test here (likely incidental baseline).

