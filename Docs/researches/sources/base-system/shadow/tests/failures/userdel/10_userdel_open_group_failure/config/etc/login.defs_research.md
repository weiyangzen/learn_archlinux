# Research: sources/base-system/shadow/tests/failures/userdel/10_userdel_open_group_failure/config/etc/login.defs

Source group: `group-005561-47c86e20d565`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose:** Fixture group database for `userdel` failure test `10_userdel_open_group_failure`; supplies the pre-delete group state.
- **Important symbols/config:** Standard system groups plus `foo:x:1000:` (primary group for test user). Uses classic `name:passwd:gid:members` format with mostly empty member lists.
- **Dependencies:** Must stay consistent with `passwd` GIDs and `gshadow` group names.
- **Integration role:** `userdel` (with `USERGROUPS_ENAB yes` from `login.defs`) may attempt to remove/update `foo` group while deleting user `foo`.
- **Risks:** Any mismatch with `passwd`/`gshadow` can turn this into a consistency-failure test instead of an open-failure test.
- **Study notes:** `foo` has GID 1000 and no listed supplementary members, which isolates primary-group cleanup behavior.

### `config/etc/gshadow`
- **Purpose:** Shadowed group metadata companion to `group` for the same failure scenario.
- **Important symbols/config:** Contains matching group names, including `foo:!::`; mostly locked/non-usable group passwords (`*`/`!`), with some `x` placeholders.
- **Dependencies:** Must align 1:1 with `group` entries for deterministic `userdel` behavior.
- **Integration role:** `userdel` may need to update both `group` and `gshadow` atomically when removing user/group references.
- **Risks:** Divergent entries or missing `foo` here could cause different failure paths than “open group file failure.”
- **Study notes:** `foo` exists explicitly, so test setup expects group-side mutation attempts, not missing-entry handling.

### `config/etc/login.defs`
- **Purpose:** Runtime policy file consumed by shadow tools in test environment.
- **Important symbols/config:** `USERGROUPS_ENAB yes` is the key flag for `userdel` behavior (remove user-private group when empty). Also sets UID/GID ranges and many defaults, mostly incidental here.
- **Dependencies:** Parsed by `userdel`; behavior couples with presence of `foo` in `passwd/group/gshadow`.
- **Integration role:** Controls whether deletion touches group databases at all, which is essential for an “open group” failure path.
- **Risks:** Changing `USERGROUPS_ENAB` to `no` would likely bypass target code path and invalidate test intent.
- **Study notes:** This looks like a Debian-style full sample config; most options are noise for this specific case.

### `config/etc/passwd`
- **Purpose:** User account fixture including target user for deletion.
- **Important symbols/config:** `foo:x:1000:1000:foo:/home/foo:/bin/sh`; UID/GID pair ties directly to `foo` group.
- **Dependencies:** Must match `shadow` for account credentials/aging and `group` for primary GID resolution.
- **Integration role:** Primary input for `userdel` target existence and identity.
- **Risks:** If `foo` missing or GID mismatched, test would exercise “user not found” or alternate cleanup logic.
- **Study notes:** System accounts are present to mimic realistic baseline; only `foo` is the focal entity.

### `config/etc/shadow`
- **Purpose:** Password/aging fixture corresponding to `passwd`.
- **Important symbols/config:** `foo:!:12977:0:99999:7:::` indicates locked password with standard aging fields.
- **Dependencies:** Entry names must match `passwd`; used by shadow utilities during account lifecycle ops.
- **Integration role:** Ensures `foo` is a fully represented account in shadow-aware flows during deletion.
- **Risks:** Missing `foo` shadow entry could trigger consistency errors unrelated to group-open failure.
- **Study notes:** Data supports “normal but locked account” setup; not the direct failure trigger, but required for realistic deletion path coverage.

