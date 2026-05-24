# Research: sources/base-system/shadow/tests/usertools/usermod/40_usermod-u_reset_new_lastlog_entry/data/passwd

Source group: `group-008173-3b0e1ac33ee2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/usermod/40_usermod-u_reset_new_lastlog_entry/data/group`
- **Purpose**: Fixture `group` database for a `usermod` test scenario; defines baseline GID map and supplementary memberships before UID change operations.
- **Important symbols/config**:
  - Standard system groups (`root`, `daemon`, `sudo`, `users`, `nogroup`) with expected low/system GIDs.
  - Test-relevant custom group: `bar:x:10000:` aligns with user `bar` primary GID in `passwd`.
  - Mixed membership examples (for example `sys:x:3:root`) ensure parser handles populated and empty member lists.
- **Dependencies**:
  - Must stay consistent with `passwd` primary GIDs (especially `bar` -> `10000`).
  - Used by shadow test harness/NSS lookup behavior during `usermod` execution.
- **Integration role**:
  - Provides group resolution context so `usermod -u` behavior is isolated to UID/lastlog semantics, not broken group metadata.
- **Risks**:
  - Any GID mismatch with `passwd` can shift test failure cause away from lastlog handling.
  - Editing system-group rows may introduce unrelated privilege/membership side effects in test expectations.
- **Study notes**:
  - `bar` has no supplementary groups listed, useful for narrowing scope to primary UID/GID effects.

### `sources/base-system/shadow/tests/usertools/usermod/40_usermod-u_reset_new_lastlog_entry/data/passwd`
- **Purpose**: Fixture `passwd` database containing user identities, UIDs/GIDs, homes, and shells for the test.
- **Important symbols/config**:
  - Target account appears to be `bar:x:1000:10000::/home/bar:/bin/sh` (non-system UID with custom GID).
  - System/service accounts occupy low IDs; `nobody` at `65534` provides high-range boundary baseline.
  - Shell diversity (`/bin/sh`, `/bin/false`, `/bin/sync`) reflects realistic mixed account types.
- **Dependencies**:
  - `bar` GID (`10000`) depends on matching `group` entry.
  - Usernames must align with `shadow` entries for password-aging/auth fields.
- **Integration role**:
  - Primary source `usermod` edits for UID migration test; likely starting point for `-u` change and downstream lastlog reset assertion.
- **Risks**:
  - If `bar` UID is changed elsewhere in fixture setup without synchronized expected outputs, test may become flaky/misleading.
  - Service account alterations could affect helper tools that assume canonical low-ID entries.
- **Study notes**:
  - Presence of only one obvious regular user (`bar`) suggests test intentionally minimizes competing non-system accounts.

### `sources/base-system/shadow/tests/usertools/usermod/40_usermod-u_reset_new_lastlog_entry/data/shadow`
- **Purpose**: Fixture `shadow` database supplying password hash/lock and aging metadata paired to `passwd` users.
- **Important symbols/config**:
  - `bar:!:` indicates locked password for target account.
  - Most accounts use `*` (non-login/service style), `Debian-exim` and `bar` use `!` (explicitly locked).
  - Uniform aging fields (`12977:0:99999:7`) simplify unrelated variance; `root` has a distinct hash and date.
- **Dependencies**:
  - Username one-to-one mapping with `passwd` is required for valid account records.
  - Test harness likely relies on deterministic aging fields when comparing post-`usermod` state.
- **Integration role**:
  - Ensures UID-change test runs with complete auth metadata, preventing fallback behavior from missing shadow entries.
- **Risks**:
  - Changing lock markers (`!`/`*`) could alter account state and accidentally affect command paths under test.
  - Inconsistent user sets versus `passwd` can trigger parse/consistency errors unrelated to lastlog reset logic.
- **Study notes**:
  - This file does not carry UID data directly; it supports controlled account state while UID-related assertions likely target `passwd` and lastlog artifacts.

