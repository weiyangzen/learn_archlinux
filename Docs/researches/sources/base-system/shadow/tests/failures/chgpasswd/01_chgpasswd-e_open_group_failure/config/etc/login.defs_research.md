# Research: sources/base-system/shadow/tests/failures/chgpasswd/01_chgpasswd-e_open_group_failure/config/etc/login.defs

Source group: `group-005191-4684e51e8dfc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/failures/chgpasswd/01_chgpasswd-e_open_group_failure/config/etc/group`
- Purpose: Group database fixture for a negative `chgpasswd -e` test case (`open_group_failure`), providing deterministic group/GID state.
- Important symbols/configuration: Standard system groups plus `foo:x:1000:` as the non-system test group; `nogroup:x:65534:` aligns with `nobody` in `passwd`.
- Dependencies: Parsed alongside `gshadow` for secure group metadata; GID mappings must match `passwd` primary group IDs.
- Integration role: Baseline input that `chgpasswd` would read/update when processing group password changes; failure scenario likely simulates inability to open/update this DB.
- Risks: Fixture realism depends on strict consistency with `gshadow` and `passwd`; accidental edits to `foo` or GID alignments can invalidate the failure-path assertion.
- Study notes: Track whether the test expects failure on read, lock, or write path for `/etc/group`; this file is the primary target artifact for that path.

### `sources/base-system/shadow/tests/failures/chgpasswd/01_chgpasswd-e_open_group_failure/config/etc/gshadow`
- Purpose: Secure group shadow fixture paired with `group`, used by group password tooling.
- Important symbols/configuration: Most entries use `*` (no usable group password); `crontab:x::` and `Debian-exim:x::` are notable exceptions; `foo:*::` exists and matches group `foo`.
- Dependencies: Must stay line-consistent with `/etc/group` group names; consumed by shadow utilities when `gshadow` support is enabled.
- Integration role: Secondary auth/control source during `chgpasswd -e`; contributes to whether group password updates are valid and synchronized.
- Risks: Group list drift vs `/etc/group` can produce unrelated failures; mixed password markers (`*`, `x`) may affect parser behavior in edge-case tests.
- Study notes: Verify whether this specific failure test asserts behavior before or after any `gshadow` write attempt.

### `sources/base-system/shadow/tests/failures/chgpasswd/01_chgpasswd-e_open_group_failure/config/etc/login.defs`
- Purpose: Global shadow/login defaults fixture to keep utility behavior deterministic in test environment.
- Important symbols/configuration: `PASS_MAX_DAYS 99999`, `PASS_MIN_DAYS 0`, `PASS_WARN_AGE 7`, `UID_MIN 1000`, `GID_MIN 100`; standard Debian-style defaults.
- Dependencies: Read by multiple shadow tools for policy defaults; behavior may also be PAM-influenced in real systems (comments note PAM obsolescence of many keys).
- Integration role: Provides ambient policy context, even if `chgpasswd -e` failure path may not depend on most keys directly.
- Risks: Large config surface can introduce incidental behavior changes if modified; obsolete/ignored keys may mislead debugging if assumed active.
- Study notes: For this failure case, prioritize confirming which `login.defs` fields `chgpasswd` actually consults in code path under test.

### `sources/base-system/shadow/tests/failures/chgpasswd/01_chgpasswd-e_open_group_failure/config/etc/passwd`
- Purpose: User account fixture for UID/GID relationships and account presence.
- Important symbols/configuration: `foo:x:1000:1000::/nonexistent:/bin/sh` ties test user to group `foo`; `nobody` uses GID `65534` matching `nogroup`.
- Dependencies: Must align with `group` for primary GID resolution; complemented by `shadow` for password/aging state.
- Integration role: Ensures account namespace consistency while testing group-password failure behavior.
- Risks: UID/GID mismatch (especially `foo`) would create confounding errors unrelated to open-group failure.
- Study notes: `foo` appears to be the principal non-system identity likely used by surrounding test script/input vectors.

### `sources/base-system/shadow/tests/failures/chgpasswd/01_chgpasswd-e_open_group_failure/config/etc/shadow`
- Purpose: Secure user password/aging fixture paired with `passwd`.
- Important symbols/configuration: `root` has an MD5-style hash (`$1$...`); many system accounts are `*` (disabled); `Debian-exim` and `foo` are `!` (locked).
- Dependencies: Name alignment with `/etc/passwd` is required; shadow utilities parse this for auth and aging metadata.
- Integration role: Provides realistic credential state while the test exercises group-password update failure handling.
- Risks: Hash marker semantics (`*` vs `!`) can change auth/tool behavior; any name/order drift vs `passwd` can break fixture validity.
- Study notes: This file is likely peripheral for `open_group_failure`, but necessary to keep the fixture set internally coherent and avoid unrelated parser/account failures.

