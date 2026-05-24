# Research: sources/base-system/shadow/tests/failures/pwck/04_pwck_shadow_open_failure/config/etc/gshadow

Source group: `group-005418-5cea1409a42a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/pwck/04_pwck_shadow_open_failure/config/etc/group`
- **Purpose**: Group database fixture for a `pwck` failure test case directory; provides baseline UNIX group definitions.
- **Important symbols/config**:
  - Standard format `group:passwd:GID:members`.
  - Mostly `x` in password field, indicating shadowed group passwords.
  - Includes many system groups plus custom `foo:x:1000:`.
- **Dependencies**:
  - Should align with [`.../etc/gshadow`](sources/base-system/shadow/tests/failures/pwck/04_pwck_shadow_open_failure/config/etc/gshadow) by group name.
  - GIDs referenced by [`.../etc/passwd`](sources/base-system/shadow/tests/failures/pwck/04_pwck_shadow_open_failure/config/etc/passwd) should exist here.
- **Integration role**:
  - Primarily support data; likely not the direct trigger for this `pwck_shadow_open_failure` case (since `pwck` targets passwd/shadow first).
- **Risks**:
  - Extra group `foo` has no matching passwd user entry (not necessarily invalid, but can matter in strict checks/tools).
- **Study notes**:
  - Cross-check one-to-one group-name coverage against `gshadow` in this fixture (appears present for all listed groups).

## FILE: `sources/base-system/shadow/tests/failures/pwck/04_pwck_shadow_open_failure/config/etc/gshadow`
- **Purpose**: Shadow group database paired with the group fixture.
- **Important symbols/config**:
  - Format `group:passwd:admins:members`.
  - Most entries use `*` (group password disabled/locked).
  - `crontab:x::` and `Debian-exim:x::` differ from the `*` pattern.
- **Dependencies**:
  - Must track group names from [`.../etc/group`](sources/base-system/shadow/tests/failures/pwck/04_pwck_shadow_open_failure/config/etc/group).
- **Integration role**:
  - Secondary fixture consistency for account database realism in tests.
- **Risks**:
  - Mixed password marker conventions (`*` vs `x`) may produce tool-specific warnings depending on parser expectations.
- **Study notes**:
  - If this test unexpectedly fails outside shadow-open behavior, validate whether group-shadow marker variance is intentionally tolerated by the test harness.

## FILE: `sources/base-system/shadow/tests/failures/pwck/04_pwck_shadow_open_failure/config/etc/passwd`
- **Purpose**: Primary passwd fixture for the `pwck` test.
- **Important symbols/config**:
  - Standard `name:x:UID:GID:GECOS:home:shell`.
  - All entries are system/service style; no regular interactive non-root user.
  - `Debian-exim` uses `/bin/false`; `nobody` maps to UID/GID `65534`.
- **Dependencies**:
  - Usernames should have corresponding entries in [`.../etc/shadow`](sources/base-system/shadow/tests/failures/pwck/04_pwck_shadow_open_failure/config/etc/shadow).
  - GIDs should exist in [`.../etc/group`](sources/base-system/shadow/tests/failures/pwck/04_pwck_shadow_open_failure/config/etc/group).
- **Integration role**:
  - Core input file for `pwck`; this file is central to any passwd/shadow integrity-path test.
- **Risks**:
  - Any deliberate shadow-open failure should be isolated so passwd content itself does not introduce unrelated parse errors.
- **Study notes**:
  - Entry set appears internally coherent and suitable as a “clean baseline” for testing failure handling elsewhere.

## FILE: `sources/base-system/shadow/tests/failures/pwck/04_pwck_shadow_open_failure/config/etc/shadow`
- **Purpose**: Primary shadow fixture paired with passwd for `pwck`.
- **Important symbols/config**:
  - Format `name:hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - `root` has an actual hash (`$1$...`, MD5-style prefix).
  - Most service accounts use `*` (no password login); `Debian-exim` uses `!` (locked).
  - Aging fields mostly `12977:0:99999:7`.
- **Dependencies**:
  - Username set should match [`.../etc/passwd`](sources/base-system/shadow/tests/failures/pwck/04_pwck_shadow_open_failure/config/etc/passwd) one-to-one.
- **Integration role**:
  - This is likely the file involved in the named failure path (`shadow_open_failure`), with test harness expected to simulate open/read failure conditions.
- **Risks**:
  - Root hash algorithm marker (`$1$`) is legacy/weak by modern standards, but acceptable for a static test fixture.
  - If file permissions or accessibility are altered by harness, behavior under test is error-path handling rather than data validity.
- **Study notes**:
  - To fully understand expected assertions, inspect the test driver/expected output for this case and confirm whether failure is on open, lock, or read path.

