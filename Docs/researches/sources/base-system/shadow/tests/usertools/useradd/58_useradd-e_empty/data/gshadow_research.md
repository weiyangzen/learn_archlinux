# Research: sources/base-system/shadow/tests/usertools/useradd/58_useradd-e_empty/data/gshadow

Source group: `group-007928-9a704d89f75d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/58_useradd-e_empty/data/group`

- **Purpose**: Test fixture for `/etc/group` state in `useradd` test `58_useradd-e_empty`.
- **Important symbols/config**:
  - Standard system groups (`root`, `daemon`, `sudo`, etc.) with fixed low GIDs.
  - `users:x:100:` baseline regular-users group.
  - `foo:x:1000:` indicates a primary/private group for test user `foo`.
- **Dependencies**:
  - Must stay consistent with `passwd` (`foo` has GID `1000`) and `gshadow` (`foo` group entry exists).
  - Parsed by shadow test tooling as strict colon-separated records.
- **Integration role**:
  - Provides group DB context so `useradd` behavior around group linkage is testable and deterministic.
- **Risks**:
  - Any mismatch with `passwd`/`gshadow` can cause false failures unrelated to `-e` behavior.
  - Hardcoded IDs may be brittle if reused in fixtures with conflicting assumptions.
- **Study notes**:
  - Presence of pre-existing `foo` suggests fixture represents a prepared state for edge-case validation, not a minimal empty system.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/58_useradd-e_empty/data/gshadow`

- **Purpose**: Companion fixture for `/etc/gshadow` aligned with the `group` file.
- **Important symbols/config**:
  - Most groups use `*` (non-usable group password).
  - `crontab:x::` and `Debian-exim:x::` are explicitly marked with `x`.
  - `foo:!::` keeps `foo` group locked, with empty admins/members.
- **Dependencies**:
  - One-to-one name alignment with `group` entries is required.
  - Consumed with `group` to validate secure-group metadata handling.
- **Integration role**:
  - Ensures user/group operations are tested with both public and shadow group databases present.
- **Risks**:
  - Divergence from `group` list can break parsing or trigger unrelated consistency checks.
  - Mixed password markers (`*`, `x`, `!`) may hide intent if not documented in the test harness.
- **Study notes**:
  - `foo` locked group password is consistent with a non-loginable/controlled test identity setup.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/58_useradd-e_empty/data/passwd`

- **Purpose**: Fixture for `/etc/passwd` user account metadata used by this test.
- **Important symbols/config**:
  - Standard system/service users plus `nobody`.
  - Test user: `foo:x:1000:1000::/tmp/foo:/bin/foobar`.
  - `foo` uses nonstandard shell `/bin/foobar`, likely deliberate to avoid real login semantics.
- **Dependencies**:
  - `foo` UID/GID (`1000/1000`) must match `group` and `shadow`.
  - Parsed alongside `shadow` for complete account state.
- **Integration role**:
  - Supplies identity/home/shell fields while expiration/aging is validated via `shadow`.
- **Risks**:
  - Nonexistent shell path can break tests if code unexpectedly validates shell existence.
  - Service-user baseline is Debian-like; portability assumptions should be explicit.
- **Study notes**:
  - Empty GECOS for `foo` keeps fixture focused on account-aging behavior rather than profile fields.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/58_useradd-e_empty/data/shadow`

- **Purpose**: Fixture for `/etc/shadow`, central to verifying `useradd -e ""` (empty expire date) behavior.
- **Important symbols/config**:
  - Most system users use `*` locked passwords with standard aging tuple `12977:0:99999:7`.
  - `Debian-exim:!:` explicitly locked.
  - Key test row: `foo:!:@TODAY@:0:99999:7:12::`
    - `@TODAY@` token indicates dynamic substitution by test harness.
    - Expire field is empty (second-to-last field), matching “empty `-e`” expectation.
- **Dependencies**:
  - Coupled to harness logic that replaces `@TODAY@`.
  - Must align with `passwd` existence of `foo`.
- **Integration role**:
  - Encodes the expected aging/expiration result checked after running the test scenario.
- **Risks**:
  - If `@TODAY@` substitution fails, test can fail nondeterministically.
  - Field-position sensitivity is high; extra/missing colons change semantics.
- **Study notes**:
  - Fixture distinguishes **inactive period** (`12`) from **expire date** (empty), which is likely the exact edge case under test.

