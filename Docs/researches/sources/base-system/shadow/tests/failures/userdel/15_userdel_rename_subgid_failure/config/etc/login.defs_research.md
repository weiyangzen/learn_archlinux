# Research: sources/base-system/shadow/tests/failures/userdel/15_userdel_rename_subgid_failure/config/etc/login.defs

Source group: `group-005581-4dc2b68aced7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose:** Baseline group database for the test fixture used by `userdel`.
- **Important symbols/configuration:**
  - Standard system groups plus `foo:x:1000:`.
  - `foo` GID matches user `foo`’s primary GID in `passwd` (`1000`), enabling user-private-group behavior.
- **Dependencies:** Must stay consistent with `passwd` (primary GIDs), `gshadow` (same group names), and `login.defs` (`GID_MIN/GID_MAX`, `USERGROUPS_ENAB`).
- **Integration role:** `userdel` may inspect/remove `foo`’s group depending on membership and `USERGROUPS_ENAB`.
- **Risks:** Drift between `group` and `gshadow` or mismatched GID links to `passwd` can make failures ambiguous.
- **Study notes:** Confirm whether the test expects only subid-file failure handling, or also side effects on primary group cleanup.

### `config/etc/gshadow`
- **Purpose:** Shadowed group-password/admin/member metadata paired with `group`.
- **Important symbols/configuration:**
  - Entries mirror `group` names, including `foo:!::`.
  - Most entries are locked (`*` or `!`), consistent with non-interactive test fixtures.
- **Dependencies:** Name-level synchronization with `group` is mandatory.
- **Integration role:** `userdel`/group tools may update both group databases atomically in normal flows.
- **Risks:** Missing/extra `foo` entry compared with `group` can trigger unrelated consistency errors.
- **Study notes:** Useful as a control to ensure the targeted failure is subgid-related, not group DB corruption.

### `config/etc/login.defs`
- **Purpose:** Global shadow suite behavior knobs affecting user/group management commands.
- **Important symbols/configuration:**
  - `USERGROUPS_ENAB yes` (relevant for potential removal of user private groups on delete).
  - `UID_MIN 1000`, `GID_MIN 100` (places `foo` in regular-user/group ranges).
  - Standard defaults for mail/logging/password aging.
- **Dependencies:** Parsed by shadow utilities (`useradd/usermod/userdel`) during operation.
- **Integration role:** Provides policy context around deletion semantics and ancillary cleanup.
- **Risks:** Large config surface; unrelated flags can affect observed behavior if harness does not isolate options.
- **Study notes:** For this case, `USERGROUPS_ENAB` is the key line to watch when interpreting expected post-delete group state.

### `config/etc/passwd`
- **Purpose:** Primary account database fixture for deletion target selection.
- **Important symbols/configuration:**
  - Target account: `foo:x:1000:1000::/home/foo:/bin/sh`.
  - Presence of standard system users and `Debian-exim`.
- **Dependencies:** UID/GID linkage to `group`; username linkage to `shadow`, `subuid`, `subgid`.
- **Integration role:** `userdel` removes `foo` here first/centrally, then cascades to other files.
- **Risks:** If `foo` is absent or UID/GID mismatched, test no longer exercises intended subid rename failure path.
- **Study notes:** Verify harness executes `userdel foo` (or equivalent) and asserts partial-update/rollback behavior.

### `config/etc/shadow`
- **Purpose:** Password-aging/auth metadata paired with `passwd`.
- **Important symbols/configuration:**
  - `foo:!:` locked password entry exists for target user.
  - Aging fields are populated consistently across accounts.
- **Dependencies:** One-to-one username correspondence with `passwd`.
- **Integration role:** Deletion flow should remove `foo` here as part of account teardown.
- **Risks:** Orphaned `foo` entry after failure can indicate non-atomic cleanup order; missing pre-entry invalidates deletion path.
- **Study notes:** Compare pre/post state to determine whether failure occurs before or after shadow update.

### `config/etc/subgid`
- **Purpose:** Subordinate GID allocation map; central to this failure scenario.
- **Important symbols/configuration:**
  - Single mapping: `foo:100000:10000`.
- **Dependencies:** Username key must match `passwd` user names; processed by shadow subid helpers.
- **Integration role:** `userdel` should remove `foo`’s subgid range; test name suggests failure during rename/write of this file.
- **Risks:** Because file has only one line, failure semantics are easy to observe but can mask multi-entry edge cases.
- **Study notes:** Core artifact for this work item; inspect expected behavior under rename failure (error code, rollback, and cross-file consistency).

### `config/etc/subuid`
- **Purpose:** Subordinate UID allocation map, parallel to `subgid`.
- **Important symbols/configuration:**
  - `foo:100000:10000`
  - `root:200000:10000` (non-target entry that should remain intact).
- **Dependencies:** Same username-key dependency model as `subgid`.
- **Integration role:** Acts as a contrast path: deleting `foo` should touch this file too, while preserving `root`.
- **Risks:** If only `subgid` rename fails, resulting state may diverge (`subuid` updated, `subgid` not), exposing atomicity gaps.
- **Study notes:** Useful for checking partial-commit behavior and whether the tool attempts coordinated updates across subid files.

