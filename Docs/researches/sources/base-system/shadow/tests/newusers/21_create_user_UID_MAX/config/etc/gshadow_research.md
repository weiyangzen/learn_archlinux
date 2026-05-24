# Research: sources/base-system/shadow/tests/newusers/21_create_user_UID_MAX/config/etc/gshadow

Source group: `group-006679-e2c2c383a14e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/newusers/21_create_user_UID_MAX/config/etc/group`

- **Purpose**: Test fixture for `/etc/group` used by `newusers` test case `21_create_user_UID_MAX`; establishes baseline group database before user creation logic runs.
- **Important symbols/configuration**:
  - Standard system groups with fixed low GIDs (`root:0`, `daemon:1`, `sudo:27`, `users:100`, `nogroup:65534`).
  - Service-specific groups present (`www-data`, `Debian-exim`, `shadow`, `utmp`, `plugdev`), suggesting Debian-like baseline data.
  - No explicit group members listed (empty member lists), simplifying deterministic test state.
- **Dependencies**:
  - Must remain consistent with `passwd` primary GIDs and with `gshadow` group names.
  - Parsed by shadow tools (`newusers`, likely `grpck`-related validation paths indirectly).
- **Integration role**:
  - Provides canonical group namespace for allocation/conflict checks while testing UID-boundary behavior.
  - Ensures user creation does not fail due to missing baseline primary groups.
- **Risks**:
  - Any mismatch vs `passwd`/`gshadow` can cause failures unrelated to UID_MAX target.
  - Hard-coded distro-flavored groups may reduce portability of fixture assumptions.
- **Study notes**:
  - Verify cross-file integrity (`name`, `gid`) first when diagnosing this test.
  - Treat as controlled seed state, not production policy.

## FILE: `sources/base-system/shadow/tests/newusers/21_create_user_UID_MAX/config/etc/gshadow`

- **Purpose**: Companion secure group database fixture for the same test scenario.
- **Important symbols/configuration**:
  - Mostly locked administrative fields (`*`) for system groups.
  - `crontab` and `Debian-exim` use `x` in password slot, intentionally differing from others.
  - Empty admin/member lists across entries.
- **Dependencies**:
  - One-to-one name alignment with `/etc/group` is required.
  - Shadow/group management code paths may require this file presence/shape even if password fields are not the focus.
- **Integration role**:
  - Prevents `newusers` runs from failing due to missing gshadow metadata.
  - Keeps group-side security metadata deterministic during UID-limit test execution.
- **Risks**:
  - Divergence from `/etc/group` names can trigger validation/lookup errors that mask UID_MAX behavior.
  - Mixed `*` vs `x` semantics may affect code paths in tools that inspect lock state.
- **Study notes**:
  - For failures, compare entry count/order and names against `/etc/group` before analyzing UID logic.

## FILE: `sources/base-system/shadow/tests/newusers/21_create_user_UID_MAX/config/etc/passwd`

- **Purpose**: Baseline account database fixture for the UID_MAX-focused `newusers` test.
- **Important symbols/configuration**:
  - System/service accounts occupy low UIDs (`0..102`) plus `nobody:65534`.
  - Primary UID/GID mappings correspond to existing groups (`www-data:33:33`, `Debian-exim:102:102`).
  - Shell/home patterns indicate non-login service accounts (`/bin/false`, `/nonexistent`) and legacy system accounts.
- **Dependencies**:
  - Must align with `/etc/group` GIDs and `/etc/shadow` usernames.
  - Consumed directly by account-resolution and uniqueness checks during `newusers` execution.
- **Integration role**:
  - Defines pre-existing UID space so the test can verify behavior when creating new users near/over configured `UID_MAX`.
- **Risks**:
  - Fixture drift (UID/GID mismatch, missing user in shadow) can produce false negatives.
  - Presence of high UID `65534` could influence boundary-related assumptions if test code mishandles reserved IDs.
- **Study notes**:
  - When debugging UID allocation, check whether allocator skips occupied IDs and reserved values correctly.

## FILE: `sources/base-system/shadow/tests/newusers/21_create_user_UID_MAX/config/etc/shadow`

- **Purpose**: Password-aging/lock-state fixture paired with `passwd` for the same test.
- **Important symbols/configuration**:
  - `root` has empty password field; many system accounts are locked (`*`); `Debian-exim` is `!`.
  - Aging fields are populated consistently (`lastchg` around `12977/12991`, max `99999`, warn `7`).
- **Dependencies**:
  - Requires username parity with `/etc/passwd`.
  - Parsed by shadow-aware account tools invoked in or around `newusers` test setup.
- **Integration role**:
  - Supplies complete account metadata so UID_MAX test runs against realistic shadow-enabled environment.
  - Helps isolate UID creation logic from authentication-state side effects.
- **Risks**:
  - Inconsistent lock marker semantics (`*` vs `!` vs empty) can change behavior in some validation paths.
  - Missing or extra entries relative to `passwd` can fail test before UID_MAX assertions.
- **Study notes**:
  - For this work item, shadow aging values look secondary; identity alignment is the primary invariant to audit.

