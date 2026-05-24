# Research: sources/base-system/shadow/tests/newusers/43_create_user_encrypt_SHA256_rounds_3000/config/etc/gshadow

Source group: `group-006767-88b575751ded`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `config/etc/group`

- **Purpose**: Baseline `/etc/group` fixture for a `newusers` test case (`43_create_user_encrypt_SHA256_rounds_3000`). Defines existing group namespace before user creation.
- **Important symbols/configuration**:
  - Standard `name:x:GID:members` format.
  - Broad set of system groups (`root`, `daemon`, `sudo`, `users`, `nogroup`, etc.).
  - Empty member lists across all groups.
  - Includes `crontab` (GID 101) and `Debian-exim` (GID 102), matching Debian-style defaults.
- **Dependencies**:
  - Must stay UID/GID-consistent with `passwd`.
  - Must align with `gshadow` group-name coverage.
- **Integration role**:
  - Input state for `newusers` group resolution/creation behavior.
  - Ensures deterministic GID allocation and collision checks in test execution.
- **Risks**:
  - Any GID/name drift vs `passwd`/`gshadow` can cause false test failures.
  - Missing expected base groups can alter `newusers` behavior (unexpected group creation or errors).
- **Study notes**:
  - No custom app groups; this is mostly a canonical system baseline to isolate password-hash behavior in the test.

## FILE: `config/etc/gshadow`

- **Purpose**: Baseline `/etc/gshadow` companion fixture for group security metadata.
- **Important symbols/configuration**:
  - `group:passwd:admins:members` format.
  - Most entries use `*` (locked/no usable group password).
  - `crontab` and `Debian-exim` use `x` (placeholder indicating password data not directly usable here).
  - No admins/members listed.
- **Dependencies**:
  - Group names must mirror `/etc/group`.
  - Parsed by shadow utilities together with `/etc/group`.
- **Integration role**:
  - Provides complete, consistent group-shadow state for `newusers` test environment.
- **Risks**:
  - Name mismatches with `/etc/group` may trigger parser or update failures.
  - Special password-field markers (`*` vs `x`) can affect corner-case behavior if test logic inspects group-password semantics.
- **Study notes**:
  - Fixture appears designed for stability, not group-password auth testing.

## FILE: `config/etc/passwd`

- **Purpose**: Baseline `/etc/passwd` fixture representing pre-existing accounts before `newusers` runs.
- **Important symbols/configuration**:
  - `name:x:UID:GID:GECOS:home:shell`.
  - Password field always `x` (shadowed passwords).
  - System/service users with non-login shells (`/bin/false` for `Debian-exim`) and typical Debian homes.
  - Includes `nobody` (`65534:65534`), important boundary UID/GID.
- **Dependencies**:
  - GIDs reference `/etc/group`.
  - Password/auth fields resolved in `/etc/shadow`.
- **Integration role**:
  - Defines existing account namespace to validate user-add behavior, UID/GID conflict handling, and account-file updates.
- **Risks**:
  - Inconsistent UID/GID mappings vs `/etc/group` can break account provisioning paths.
  - Shell/home defaults can influence side effects if tests execute login-related checks.
- **Study notes**:
  - No target test user exists yet; this is clearly a “before state” fixture.

## FILE: `config/etc/shadow`

- **Purpose**: Baseline `/etc/shadow` fixture for password aging/hash fields used by shadow tools during `newusers` testing.
- **Important symbols/configuration**:
  - `name:passwd:lastchg:min:max:warn:inactive:expire:reserved`.
  - Most service accounts use `*` (locked).
  - `Debian-exim` uses `!` (explicitly disabled login).
  - `root` has empty password hash field (`root::...`), notable special case.
  - Aging values are mostly `12977`/`12991`, with `min=0`, `max=99999`, `warn=7`.
- **Dependencies**:
  - Must match account names in `/etc/passwd`.
  - Consumed by `newusers` and libshadow/pam-compatible parsing paths.
- **Integration role**:
  - Critical for validating encryption output insertion/update behavior (this test name suggests SHA-256 with rounds=3000 for newly created user entries).
- **Risks**:
  - Empty root hash is intentionally permissive in fixture context but security-sensitive in real systems.
  - Marker differences (`*` vs `!` vs empty) can alter account-lock interpretation and may affect test expectations if not explicitly handled.
- **Study notes**:
  - This file is where the test likely verifies final hash format/rounds for the newly created account after `newusers` execution.

