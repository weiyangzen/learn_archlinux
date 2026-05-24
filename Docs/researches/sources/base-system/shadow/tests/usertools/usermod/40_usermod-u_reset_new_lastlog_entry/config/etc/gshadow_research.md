# Research: sources/base-system/shadow/tests/usertools/usermod/40_usermod-u_reset_new_lastlog_entry/config/etc/gshadow

Source group: `group-008171-4adc85778c67`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose**: Baseline group database fixture for a `usermod -u` test scenario (`40_usermod-u_reset_new_lastlog_entry`), providing realistic system + local groups.
- **Important symbols/config**:
  - Standard low GID system groups (`root:0`, `daemon:1`, …).
  - Local test groups: `foo:x:1000:` and `bar:x:10000:`.
  - `users:x:100:` and `nogroup:x:65534:` establish common fallback IDs.
- **Dependencies**:
  - Must align with `passwd` primary GIDs (notably `foo`/`bar`).
  - Parsed jointly with `gshadow` by shadow utilities.
- **Integration role**:
  - Supplies canonical GID/name mapping during usermod operations and account consistency checks in the test harness.
- **Risks / edge signals**:
  - Membership lists are mostly empty; tests relying on supplementary group membership behavior are not covered here.
  - Any UID/GID migration logic could be sensitive if `passwd`/`group` drift.
- **Study notes**:
  - Presence of both `foo` and `bar` at high numeric IDs suggests deliberate non-system-user mutation testing.

### `config/etc/gshadow`
- **Purpose**: Shadowed group security fixture paired with `group` for the same usermod test environment.
- **Important symbols/config**:
  - Most entries are locked with `*`.
  - `crontab:x::` and `Debian-exim:x::` use `x` placeholder style.
  - Contains `bar:*::` but **does not include `foo`**, despite `foo` existing in `group`.
- **Dependencies**:
  - Consumed with `group`; some tools tolerate mismatch, others warn/fix.
- **Integration role**:
  - Exercises how shadow tools behave with partially inconsistent `group`/`gshadow` data while performing UID changes.
- **Risks / edge signals**:
  - `group`↔`gshadow` asymmetry (`foo` missing) may be intentional for robustness coverage; could also mask failures unrelated to lastlog behavior.
- **Study notes**:
  - When analyzing test outcomes, treat `gshadow` inconsistency as a possible confounder for strict validation paths.

### `config/etc/passwd`
- **Purpose**: Primary account registry fixture used by `usermod -u` test execution.
- **Important symbols/config**:
  - System/service accounts plus local users:
    - `foo:x:1000:1000::/home/foo:/bin/sh`
    - `bar:x:10000:10000::/home/bar:/bin/sh`
  - `Debian-exim` is non-login (`/bin/false`); many service users use `/bin/sh`.
- **Dependencies**:
  - Must map to `group` for primary GID resolution (`foo`/`bar` groups exist there).
  - Password state for same usernames is in `shadow`.
- **Integration role**:
  - Defines source/target user identities whose UID transitions are expected to trigger lastlog-entry handling.
- **Risks / edge signals**:
  - Sparse GECOS/home-shell variation limits behavioral coverage to identity/ID operations, not policy or login-shell constraints.
- **Study notes**:
  - High UID `10000` on `bar` is useful for verifying non-system UID handling and file-offset/index logic in lastlog-style records.

### `config/etc/shadow`
- **Purpose**: Password-aging/authentication fixture aligned to `passwd` accounts for the usermod test.
- **Important symbols/config**:
  - `root` has a hash; most system users are `*` (locked/service).
  - `Debian-exim`, `foo`, `bar` are `!` (locked password).
  - Uniform aging fields (`12977:0:99999:7`) for most entries.
- **Dependencies**:
  - Username alignment with `passwd` is required for shadow-utils operations.
- **Integration role**:
  - Ensures user accounts exist in secure auth DB while keeping interactive auth mostly disabled, isolating UID/lastlog behavior.
- **Risks / edge signals**:
  - Locked-password setup means authentication-path side effects are not exercised; focus remains on account metadata mutation.
- **Study notes**:
  - Uniform aging values reduce noise; easier to attribute test changes to UID/lastlog logic rather than password policy differences.

