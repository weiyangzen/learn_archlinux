# Research: sources/base-system/shadow/tests/grouptools/groupadd/22_groupadd_usage/config/etc/gshadow

Source group: `group-006095-49804b6736ae`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/groupadd/22_groupadd_usage/config/etc/group`

- **Purpose**: Static `/etc/group` fixture for the `groupadd` usage test case; provides a pre-existing group namespace and GID map.
- **Important symbols/config**:
  - Format: `group_name:password_placeholder:gid:members`.
  - System-style low GIDs (`0..102`) plus `users:100`, `nogroup:65534`.
  - Includes service groups like `crontab:101` and `Debian-exim:102`.
- **Dependencies**:
  - Must stay logically aligned with `gshadow` (same group names).
  - GIDs should align with primary GIDs used in `passwd`.
- **Integration role**:
  - Baseline state consumed by `groupadd` test harness; likely used to ensure usage/error-path behavior is validated against realistic existing groups.
- **Risks**:
  - Drift vs `gshadow` or `passwd` can cause failures unrelated to the usage behavior under test.
  - Accidental GID collisions or reordered entries may change deterministic expectations.
- **Study notes**:
  - Good fixture for checking duplicate-name/duplicate-GID detection paths.
  - `members` fields are empty throughout, so supplemental membership behavior is not exercised here.

## FILE: `sources/base-system/shadow/tests/grouptools/groupadd/22_groupadd_usage/config/etc/gshadow`

- **Purpose**: Companion `/etc/gshadow` fixture for group security metadata in the same test environment.
- **Important symbols/config**:
  - Format: `group_name:passwd:admins:members`.
  - Most entries use `*` (locked/disabled group password semantics).
  - `crontab` and `Debian-exim` use `x` in password field, distinct from others.
- **Dependencies**:
  - One-to-one name correspondence with `/etc/group` is required.
  - Parsed by shadow/group tools expecting synchronized records.
- **Integration role**:
  - Ensures `groupadd` execution path can validate/update both group databases consistently when needed.
- **Risks**:
  - Missing or extra entries relative to `/etc/group` can trigger integrity errors.
  - Non-uniform password markers (`*` vs `x`) may expose parser/behavior differences across tools.
- **Study notes**:
  - This file is intentionally minimal (no admins/members), focusing tests on structural correctness rather than delegation/membership.

## FILE: `sources/base-system/shadow/tests/grouptools/groupadd/22_groupadd_usage/config/etc/passwd`

- **Purpose**: `/etc/passwd` fixture providing users and primary group links for the same synthetic system state.
- **Important symbols/config**:
  - Format: `user:x:uid:gid:gecos:home:shell`.
  - Service accounts map to matching groups (e.g., `www-data` UID/GID 33).
  - Includes sentinel/system accounts like `root` and `nobody`.
- **Dependencies**:
  - Primary GIDs should exist in `/etc/group`.
  - Username set should align with `/etc/shadow`.
- **Integration role**:
  - Supplies account context so group-tool tests run against realistic passwd/group cross-references.
- **Risks**:
  - GID references to absent groups would create fixture inconsistency.
  - Shell/home peculiarities are present but likely irrelevant to `groupadd`; still can affect broader test setup if reused.
- **Study notes**:
  - Mostly classic Debian-like baseline; useful for validating that group operations do not unintentionally disturb user mappings.

## FILE: `sources/base-system/shadow/tests/grouptools/groupadd/22_groupadd_usage/config/etc/shadow`

- **Purpose**: `/etc/shadow` fixture for password-aging/auth fields corresponding to `passwd` users.
- **Important symbols/config**:
  - Format: `user:hash_or_lock:lastchg:min:max:warn:inactive:expire:reserved`.
  - `root` has a real hash; many system users are `*`; `Debian-exim` is `!` (locked).
  - Aging fields are consistently populated (`0:99999:7` pattern).
- **Dependencies**:
  - Must track usernames in `passwd` exactly.
  - Consumed by shadow utilities even when testing group tooling, due to shared account DB handling.
- **Integration role**:
  - Completes the account database quartet so tests execute in a coherent NSS/shadow-like environment.
- **Risks**:
  - Username drift with `passwd` can break unrelated setup steps.
  - Real hash material in fixtures can be sensitive in some contexts; treat as test-only data.
- **Study notes**:
  - For `groupadd` usage-focused testing, shadow values are mostly environmental scaffolding, not direct assertion targets.

