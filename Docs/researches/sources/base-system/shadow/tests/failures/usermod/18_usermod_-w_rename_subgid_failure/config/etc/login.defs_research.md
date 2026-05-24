# Research: sources/base-system/shadow/tests/failures/usermod/18_usermod_-w_rename_subgid_failure/config/etc/login.defs

Source group: `group-005653-33f1bf23e80e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose:** Baseline group database for the failure fixture; provides canonical `/etc/group` content during `usermod` test execution.
- **Important symbols/config:** `foo:x:1000:` aligns with user `foo`’s primary GID; standard system groups are present to mimic realistic host state.
- **Dependencies:** Must stay consistent with `passwd` (primary GIDs) and `gshadow` (same group names).
- **Integration role:** `usermod`/NSS group lookups use this file when evaluating rename/update behavior.
- **Risks:** Any mismatch with `gshadow` or `passwd` can cause failures unrelated to the intended subgid-path failure.
- **Study notes:** `foo` exists as both user and group (ID 1000), which is typical for user-private-group setups and relevant to rename scenarios.

### `config/etc/gshadow`
- **Purpose:** Shadowed group metadata companion to `/etc/group`.
- **Important symbols/config:** `foo:!::` indicates locked/no usable group password; most groups use `*` placeholders.
- **Dependencies:** Name set must match `/etc/group` exactly.
- **Integration role:** Group-modifying tools may update/check both `group` and `gshadow` atomically.
- **Risks:** Desync with `/etc/group` can produce hard-to-diagnose errors that mask the test’s target condition.
- **Study notes:** Presence of `foo` entry means rename-related logic may need to coordinate both visible and shadow group records.

### `config/etc/login.defs`
- **Purpose:** Global shadow-suite defaults loaded by account-management tools.
- **Important symbols/config:** `UID_MIN 1000`, `GID_MIN 100`, `USERGROUPS_ENAB yes`, plus standard path/auth defaults.
- **Dependencies:** Consumed by `usermod`/related utilities as policy input, even when not all keys are used in a specific test.
- **Integration role:** Stabilizes behavior across test environments by pinning policy defaults.
- **Risks:** Environment-specific differences in parsed defaults can change code paths; obsolete keys are present but commented, reducing noise.
- **Study notes:** This fixture appears Debian-like and intentionally realistic, so failures should be interpreted against these policy assumptions.

### `config/etc/passwd`
- **Purpose:** User account database for the fixture.
- **Important symbols/config:** `foo:x:1000:1000::/home/foo:/bin/sh` is the principal test user; many system users included.
- **Dependencies:** `foo`’s GID must exist in `/etc/group`; username alignment matters for `shadow`, `subuid`, `subgid` updates.
- **Integration role:** Primary source for username/UID during `usermod` rename and subordinate-ID operations.
- **Risks:** If `foo` is absent or IDs diverge from other files, test would fail for setup reasons rather than the intended `-w` path.
- **Study notes:** This file anchors identity; subordinate mapping files are expected to key off this username.

### `config/etc/shadow`
- **Purpose:** Password aging/auth shadow entries corresponding to `/etc/passwd`.
- **Important symbols/config:** `foo:!` and `Debian-exim:!` are locked; system accounts mostly `*`.
- **Dependencies:** Entry names must match `/etc/passwd`.
- **Integration role:** Rename operations often require synchronized updates across passwd/shadow name keys.
- **Risks:** Name mismatch would introduce unrelated rename failures.
- **Study notes:** `foo` has a valid shadow row, so rename logic has full account metadata to touch.

### `config/etc/subgid`
- **Purpose:** Subordinate GID mapping store for user-namespace allocation.
- **Important symbols/config:** Empty file (no mappings).
- **Dependencies:** Used with `usermod` subgid flags (including `-w` paths in shadow tooling).
- **Integration role:** Central to this failure fixture: operation likely expects/attempts subgid manipulation while no baseline mappings exist.
- **Risks:** Empty-state handling bugs (EOF, missing-entry update, rename-without-mapping) are probable failure triggers.
- **Study notes:** Key negative-control input; confirms this case is about failure behavior when subordinate group ranges are absent.

### `config/etc/subuid`
- **Purpose:** Subordinate UID mapping store (parallel to `subgid`).
- **Important symbols/config:** Empty file (no mappings).
- **Dependencies:** Often processed alongside `subgid` in account-modification flows.
- **Integration role:** Ensures fixture starts with no subordinate ID allocations at all.
- **Risks:** If code assumes subuid/subgid symmetry, empty `subuid` can influence error paths even in a subgid-focused test.
- **Study notes:** Useful for checking whether failure is isolated to subgid logic or coupled to generalized subordinate-ID handling.

