# Research: sources/base-system/shadow/tests/grouptools/groupdel/10_groupdel_usage/config/etc/login.defs

Source group: `group-006154-257038648603`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### File: `sources/base-system/shadow/tests/grouptools/groupdel/10_groupdel_usage/config/etc/group`
- **Purpose:** Group database fixture for `shadow` `groupdel` usage tests; provides a realistic `/etc/group` snapshot plus a test-specific group `foo` (GID 1000).
- **Important symbols/configuration:** Standard system groups (`root`, `daemon`, `users`, `nogroup`, etc.) and `foo:x:1000:` as the target candidate for deletion-related behavior.
- **Dependencies:** Must stay consistent with `/etc/gshadow` entries by group name, and with `/etc/passwd` primary GIDs.
- **Integration role:** Core input file consumed by grouptools under test when resolving group existence, numeric GID mapping, and deletion preconditions.
- **Risks / study notes:** `foo` has no explicit members here, but `/etc/passwd` has `bar` with primary GID 1000, so deleting `foo` should be constrained by “group still in use” logic in many flows.

### File: `sources/base-system/shadow/tests/grouptools/groupdel/10_groupdel_usage/config/etc/gshadow`
- **Purpose:** Shadow-group counterpart fixture for `/etc/group`; stores group passwords/admin/member lists in secure form.
- **Important symbols/configuration:** Mostly `*` locked passwords; `crontab` and `Debian-exim` use `x`; `foo:*::` exists and mirrors `/etc/group`.
- **Dependencies:** Name-level parity with `/etc/group` is required; tooling often updates both files atomically during group operations.
- **Integration role:** Verifies `groupdel`/grouptools path handles synchronized deletion/update behavior across group + gshadow databases.
- **Risks / study notes:** Any divergence from `/etc/group` can cause parser/update failures or partial-state test failures; this fixture appears intentionally aligned.

### File: `sources/base-system/shadow/tests/grouptools/groupdel/10_groupdel_usage/config/etc/login.defs`
- **Purpose:** Global shadow-utils configuration fixture used by account/group management commands during tests.
- **Important symbols/configuration:** `GID_MIN 100`, `GID_MAX 60000`, `USERGROUPS_ENAB yes`, `MAIL_DIR`, logging toggles, auth/session defaults.
- **Dependencies:** Parsed by shadow tools (including grouptools paths) to determine behavior defaults and policy boundaries.
- **Integration role:** Provides deterministic policy context so test behavior is stable across environments.
- **Risks / study notes:** Many entries are PAM-obsoleted comments; effective runtime behavior may differ from legacy flags. For `groupdel`-focused tests, only a small subset is likely semantically relevant.

### File: `sources/base-system/shadow/tests/grouptools/groupdel/10_groupdel_usage/config/etc/passwd`
- **Purpose:** User account fixture for the same test environment.
- **Important symbols/configuration:** `bar:x:1000:1000:...` is key: user `bar`’s primary GID is 1000, which maps to group `foo` in `/etc/group`.
- **Dependencies:** Must align with `/etc/shadow` by username and with `/etc/group` by GID.
- **Integration role:** Supplies “group in active primary use” condition that `groupdel` should detect or account for.
- **Risks / study notes:** Deliberate user/group name mismatch (`bar` user vs `foo` group) is a good edge case to ensure checks are GID-based, not name-based.

### File: `sources/base-system/shadow/tests/grouptools/groupdel/10_groupdel_usage/config/etc/shadow`
- **Purpose:** Password-aging/authentication shadow database fixture paired with `/etc/passwd`.
- **Important symbols/configuration:** Entry parity for all passwd users, locked/system accounts (`*`/`!`), and aging fields (`12977`, `99999`, `7` patterns).
- **Dependencies:** Username-level consistency with `/etc/passwd` is required for tool sanity checks in many account-management code paths.
- **Integration role:** Completes the synthetic `/etc` identity state so tests run in a realistic shadow-enabled environment.
- **Risks / study notes:** Not directly group-centric, but inconsistencies here could fail setup/validation before grouptools logic is exercised.

