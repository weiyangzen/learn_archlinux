# Research: sources/base-system/shadow/tests/failures/useradd/15_username_rename_subgid_failure/config/etc/login.defs

Source group: `group-005520-0649018e1308`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config/etc/group`
- **Purpose**: Baseline `/etc/group` fixture for the failure test scenario; defines system and service groups with fixed GIDs.
- **Important symbols/config**:
  - Standard low-ID groups (`root`, `daemon`, `bin`, etc.).
  - Regular/shared groups like `users:x:100:` and `nogroup:x:65534:`.
  - No explicit member lists (mostly empty member field), which keeps group membership side effects minimal.
- **Dependencies**:
  - Must stay consistent with `/etc/gshadow` entries by group name.
  - GIDs should align with primary GIDs used in `/etc/passwd`.
- **Integration role**:
  - Acts as stable input state for `useradd`/related account-management test logic.
  - Helps isolate failure behavior to subordinate-ID handling rather than group membership complexity.
- **Risks**:
  - Name/GID drift against `gshadow` or `passwd` can cause unrelated failures.
  - Missing group entries for users under test could mask intended failure mode.
- **Study notes**:
  - Verify pairwise consistency: each group here should exist in `gshadow`.
  - Check whether target test user/group is intentionally absent/present elsewhere.

## `config/etc/gshadow`
- **Purpose**: Secure-group companion fixture for `/etc/group`.
- **Important symbols/config**:
  - Most entries use `*` (locked group password).
  - `crontab` and `Debian-exim` use `x` placeholder.
  - Empty admin/member fields for all groups.
- **Dependencies**:
  - Directly coupled to `/etc/group` by group name.
- **Integration role**:
  - Ensures shadow utilities see a valid secure-group database during the test.
- **Risks**:
  - Any mismatch with `/etc/group` can trigger parsing/consistency errors before reaching target failure path.
- **Study notes**:
  - Confirm one-to-one name coverage with `/etc/group`.
  - Track whether password marker differences (`*` vs `x`) are relevant to the tested code path (likely not primary here).

## `config/etc/login.defs`
- **Purpose**: Shadow suite runtime defaults fixture used by account tools (`useradd`, `userdel`, etc.).
- **Important symbols/config**:
  - ID allocation ranges: `UID_MIN 1000..60000`, `GID_MIN 100..60000`.
  - `USERGROUPS_ENAB yes`.
  - Mail/log/login defaults and password-aging policy.
  - Paths: `ENV_SUPATH`, `ENV_PATH`.
- **Dependencies**:
  - Parsed by shadow utilities during user/group operations.
  - Interacts conceptually with `passwd`, `group`, `shadow` databases.
- **Integration role**:
  - Provides deterministic policy context so the failure scenario is reproducible.
- **Risks**:
  - Changing UID/GID ranges or `USERGROUPS_ENAB` may alter user creation flow and hide/re-route failure behavior.
- **Study notes**:
  - For this test family, focus on knobs affecting user creation and group assignment first.
  - Most PAM-obsoleted comments are documentation noise for this scenario.

## `config/etc/passwd`
- **Purpose**: Baseline account database fixture with system/service users only.
- **Important symbols/config**:
  - Canonical system users (`root`, `daemon`, etc.) and service accounts (`www-data`, `Debian-exim`).
  - No normal interactive user entries beyond system defaults.
- **Dependencies**:
  - Primary GIDs map to `/etc/group`.
  - Usernames must match `/etc/shadow`.
- **Integration role**:
  - Starting state for user-management operations in the failing test.
- **Risks**:
  - Username or UID/GID mismatch with `shadow`/`group` causes precondition failure unrelated to subgid logic.
- **Study notes**:
  - Validate one-to-one username presence with `/etc/shadow` before debugging failure semantics.

## `config/etc/shadow`
- **Purpose**: Password-aging/auth companion fixture for `/etc/passwd`.
- **Important symbols/config**:
  - Locked/system-style hashes (`*`, `!`) for non-login accounts.
  - Standard aging fields (`max=99999`, `warn=7`) across entries.
- **Dependencies**:
  - Username alignment with `/etc/passwd`.
- **Integration role**:
  - Keeps account DB coherent so user-management code reaches intended test branch.
- **Risks**:
  - Missing or extra entries vs `/etc/passwd` can cause consistency-check failures.
- **Study notes**:
  - Hash content is likely incidental here; entry presence/format is the key factor.

## `config/etc/subgid`
- **Purpose**: Subordinate group-ID database fixture.
- **Important symbols/config**:
  - File is empty.
- **Dependencies**:
  - Used by shadow subordinate-ID handling when enabled/triggered.
- **Integration role**:
  - Likely critical to this failure case (`username_rename_subgid_failure`): empty state may force rename/update failure path for subordinate GIDs.
- **Risks**:
  - If test expects existing subgid mappings, emptiness can change expected failure reason.
- **Study notes**:
  - Check test harness assertions for exact error source/message tied to subgid rename/update.

## `config/etc/subuid`
- **Purpose**: Subordinate user-ID database fixture.
- **Important symbols/config**:
  - File is empty.
- **Dependencies**:
  - Parallels `subgid` handling for subordinate UID operations.
- **Integration role**:
  - Provides controlled “no subordinate mappings” baseline; may be secondary but relevant for useradd/user rename flows.
- **Risks**:
  - Unexpected interaction if code attempts synchronized subuid/subgid updates.
- **Study notes**:
  - Compare behavior when only `subgid` vs both files are populated to isolate failure trigger.

