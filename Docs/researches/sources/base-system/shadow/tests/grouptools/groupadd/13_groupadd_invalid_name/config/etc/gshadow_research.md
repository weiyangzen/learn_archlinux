# Research: sources/base-system/shadow/tests/grouptools/groupadd/13_groupadd_invalid_name/config/etc/gshadow

Source group: `group-006059-d72f1b438db8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/groupadd/13_groupadd_invalid_name/config/etc/group`

- **Purpose**: Baseline `/etc/group` fixture for the `groupadd` invalid-name test case. Provides a realistic pre-existing group database before the command under test runs.
- **Important symbols/config**:
  - Standard group record format: `group_name:password_field:GID:members`.
  - `x` in password field indicates shadowed group password handling (paired with `/etc/gshadow`).
  - Mix of system/daemon groups (`root`, `daemon`, `www-data`, etc.) and higher IDs (`users:100`, `nogroup:65534`).
- **Dependencies**:
  - Must stay aligned with `/etc/gshadow` group names.
  - GIDs should align with primary GIDs referenced in `/etc/passwd`.
- **Integration role**:
  - `groupadd` will read/validate against this file when checking name validity and collision constraints.
  - In an invalid-name path, expected behavior is typically **no mutation** of this file.
- **Risks**:
  - Any group-name/GID drift from companion files can cause false failures unrelated to invalid-name logic.
  - Parser edge behavior may differ if fixture formatting is changed (blank members field, ordering).
- **Study notes**:
  - Verify test asserts file unchanged after invalid input.
  - Check whether the test also validates error code/message vs only file integrity.

---

### FILE: `sources/base-system/shadow/tests/grouptools/groupadd/13_groupadd_invalid_name/config/etc/gshadow`

- **Purpose**: Companion secure group database fixture for the same `groupadd` scenario.
- **Important symbols/config**:
  - Format: `group_name:encrypted_or_marker:admins:members`.
  - Most groups use `*` (non-usable/locked style marker).
  - `crontab` and `Debian-exim` use `x`, giving slight marker variation in fixture data.
- **Dependencies**:
  - Must have one-to-one group-name correspondence with `/etc/group`.
  - `groupadd` updates to `/etc/group` typically require synchronized update here.
- **Integration role**:
  - Ensures test environment exercises dual-file consistency requirements (`group` + `gshadow`) even on failure paths.
- **Risks**:
  - Mismatch with `/etc/group` can trigger consistency errors that mask invalid-name handling.
  - Marker differences (`*` vs `x`) may affect strict parser/test expectations.
- **Study notes**:
  - Confirm the test checks that no new invalid group appears in **either** `group` or `gshadow`.
  - Inspect whether tool under test tolerates existing mixed marker styles.

---

### FILE: `sources/base-system/shadow/tests/grouptools/groupadd/13_groupadd_invalid_name/config/etc/passwd`

- **Purpose**: User account fixture supplying primary GID references and a realistic system account set.
- **Important symbols/config**:
  - Format: `user:passwd:UID:GID:GECOS:home:shell`.
  - Mostly system users; no interactive normal users except root.
  - Includes key mappings like `www-data` UID/GID 33 and `Debian-exim` UID/GID 102.
- **Dependencies**:
  - Primary GIDs here should exist in `/etc/group`.
  - Usernames should match `/etc/shadow` entries.
- **Integration role**:
  - Not directly modified by `groupadd`, but provides consistency context for NSS/account database behavior in the test root.
- **Risks**:
  - Missing GID targets in `/etc/group` could produce unrelated account-db inconsistencies.
  - Shell/home choices are legacy-like and could matter if helper scripts assume login-capable users.
- **Study notes**:
  - Confirm this fixture is intended as static context (no expected writes).
  - Validate UID/GID cross-links when diagnosing unexpected test failures.

---

### FILE: `sources/base-system/shadow/tests/grouptools/groupadd/13_groupadd_invalid_name/config/etc/shadow`

- **Purpose**: Secure password/aging fixture paired with `/etc/passwd` for complete account database realism.
- **Important symbols/config**:
  - Format: `user:passwd:lastchg:min:max:warn:inactive:expire:reserved`.
  - `root` has a hash; most service users use `*` (disabled), `Debian-exim` uses `!` (locked).
  - Aging values are fixed historical-style numbers (test data, not live policy).
- **Dependencies**:
  - One-to-one username mapping with `/etc/passwd`.
  - Consistent account state assumptions for tools that read shadow during test setup/helpers.
- **Integration role**:
  - Usually indirect for `groupadd`, but part of a coherent `/etc` fixture set that avoids unrelated account lookup errors.
- **Risks**:
  - If reused outside isolated tests, weak/legacy hash markers and static aging values are unsafe.
  - Username mismatch with `/etc/passwd` can break setup scripts and misattribute failures.
- **Study notes**:
  - Treat as fixture-only artifact; avoid conflating with production auth policy.
  - When debugging, focus first on group/gshadow diffs, then passwd/shadow coherence if failures are unexpected.

