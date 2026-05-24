# Research: sources/base-system/shadow/tests/newusers/41_create_user_encrypt_SHA256-PAM/config/etc/gshadow

Source group: `group-006750-763055699931`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/newusers/41_create_user_encrypt_SHA256-PAM/config/etc/group`

- **Purpose**: Static group database fixture for the `newusers` SHA256+PAM test case; provides pre-existing groups/GIDs before user creation logic runs.
- **Important symbols/configuration**:
  - Classic `/etc/group` format: `name:passwd_placeholder:GID:members`.
  - System groups with low GIDs (`root:0`, `daemon:1`, etc.) and higher utility/service groups (`users:100`, `nogroup:65534`, `Debian-exim:102`).
  - Most member lists are empty, reducing noise and making group-add side effects easier to detect.
- **Dependencies**:
  - Must align with `/etc/gshadow` group names.
  - GIDs referenced by `/etc/passwd` primary groups should exist here.
  - Consumed by shadow tools/PAM/NSS during account operations.
- **Integration role**: Acts as canonical pre-state for group resolution when `newusers` creates or modifies accounts in this test.
- **Risks**:
  - Any mismatch with `gshadow` or `passwd` can cause test failures unrelated to SHA256 behavior.
  - Reused Debian-like IDs may hide distro-specific assumptions if test is run in non-Debian contexts.
- **Study notes**:
  - Verify group-name parity with `gshadow`.
  - Check whether the tested `newusers` input expects creation of any missing groups.

## FILE: `sources/base-system/shadow/tests/newusers/41_create_user_encrypt_SHA256-PAM/config/etc/gshadow`

- **Purpose**: Secure group database fixture paired with `/etc/group` for the same test environment.
- **Important symbols/configuration**:
  - Format: `group:passwd:admins:members`.
  - Most entries use `*` (locked/no usable group password); `crontab` and `Debian-exim` use `x` marker.
  - Empty admin/member fields keep privilege model minimal.
- **Dependencies**:
  - One-to-one name alignment with `/etc/group` is expected.
  - Parsed by shadow-group utilities during group updates.
- **Integration role**: Ensures group-shadow side is present so user/group management code paths operate in a realistic PAM/shadow setup.
- **Risks**:
  - `group`/`gshadow` divergence is a common integrity failure mode.
  - `x` vs `*` semantics may matter if tests exercise group password behavior (not shown here).
- **Study notes**:
  - Validate whether test harness checks `grpck`-style consistency.
  - Confirm no group members are required as preconditions by this specific case.

## FILE: `sources/base-system/shadow/tests/newusers/41_create_user_encrypt_SHA256-PAM/config/etc/passwd`

- **Purpose**: Baseline account database fixture for `newusers`; defines existing users, UIDs/GIDs, homes, and shells before test actions.
- **Important symbols/configuration**:
  - Standard `/etc/passwd` fields: `user:x:UID:GID:gecos:home:shell`.
  - `x` indicates hashed secrets are stored in `/etc/shadow`.
  - Includes root/service users and sentinel accounts (`nobody` UID/GID 65534, `Debian-exim` with `/bin/false`).
- **Dependencies**:
  - Usernames must match `/etc/shadow`.
  - Primary GIDs should exist in `/etc/group`.
  - Shell paths/homes may influence validation in account creation scripts.
- **Integration role**: Provides identity namespace and UID/GID occupancy so `newusers` allocation/collision behavior can be tested deterministically.
- **Risks**:
  - UID/GID collisions or missing primary groups can skew results.
  - If test assumes PAM policy around login shells, service accounts (`/bin/false`) may affect edge paths.
- **Study notes**:
  - Track whether the test adds a normal user and how UID/GID selection is expected.
  - Compare before/after passwd snapshots when analyzing test outputs.

## FILE: `sources/base-system/shadow/tests/newusers/41_create_user_encrypt_SHA256-PAM/config/etc/shadow`

- **Purpose**: Password-aging and credential-hash fixture backing `/etc/passwd` for SHA256/PAM-oriented user creation testing.
- **Important symbols/configuration**:
  - Format: `user:hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - Many service users have `*` (disabled password); `Debian-exim` has `!` (locked).
  - Root has empty hash field (`root::...`), which can represent no password set in fixture context.
  - Aging values are mostly uniform (`0:99999:7`) for simplicity.
- **Dependencies**:
  - Username parity with `/etc/passwd` is required.
  - `newusers` with PAM encryption settings should write new hash entries here.
- **Integration role**: Critical verification target for this test case: confirms whether created user passwords are emitted with expected hash scheme (SHA256 via PAM path).
- **Risks**:
  - Empty/locked markers (``, `*`, `!`) have distinct semantics; mishandling can produce false positives.
  - Date/aging fields are static and legacy-looking; tests relying on current-day math may be brittle if not normalized.
- **Study notes**:
  - For this case, inspect resulting hash prefix for the new user (typically SHA256 marker behavior) rather than over-focusing on unchanged service entries.
  - Correlate shadow updates with PAM config used by the broader test harness.

