# Research: sources/base-system/shadow/tests/usertools/userdel/07_userdel_usergroup_not_primary/config/etc/login.defs

Source group: `group-008002-a9f2101215f6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/userdel/07_userdel_usergroup_not_primary/config/etc/group`
- **Purpose:** Group database fixture for a `userdel` regression/behavior test where a same-name group exists (`foo`) but is **not** the user’s primary group.
- **Important symbols/config:** `users:x:100:foo` (supplementary membership), `foo1:x:1000:` and `foo2:x:1001:` map to primary GIDs used in `passwd`, `foo:x:1002:` is the critical “same name, non-primary” group.
- **Dependencies:** Must stay consistent with `passwd` UID/GID mappings and `gshadow` group names.
- **Integration role:** Drives `userdel` cleanup behavior (group membership removal and optional group deletion logic under `USERGROUPS_ENAB`).
- **Risks:** If tooling matches group by name only (ignoring primary GID rules), it may wrongly delete `foo` group; fixture inconsistency can hide real regressions.
- **Study notes:** This file encodes the edge case: username `foo` exists, but primary group is `foo1` (GID 1000), not group `foo` (GID 1002).

### `sources/base-system/shadow/tests/usertools/userdel/07_userdel_usergroup_not_primary/config/etc/gshadow`
- **Purpose:** Secure-group companion fixture for `/etc/group`.
- **Important symbols/config:** Entries for `foo`, `foo1`, `foo2` with locked passwords (`*`), no admins/members listed in gshadow fields.
- **Dependencies:** Name alignment with `/etc/group` is required; shadow utilities typically update both group files together.
- **Integration role:** Ensures test runs through normal shadow/group write paths, not a reduced single-file path.
- **Risks:** Divergence from `/etc/group` can create false failures unrelated to `userdel` logic being tested.
- **Study notes:** No extra membership here means supplemental membership signal is intentionally concentrated in `/etc/group`.

### `sources/base-system/shadow/tests/usertools/userdel/07_userdel_usergroup_not_primary/config/etc/login.defs`
- **Purpose:** Global policy fixture controlling `userdel` semantics.
- **Important symbols/config:** `USERGROUPS_ENAB yes` is the key toggle; `MAIL_DIR`, UID/GID ranges, and other defaults mostly provide realistic environment noise.
- **Dependencies:** Parsed by shadow tools (`useradd/usermod/userdel`) at runtime.
- **Integration role:** Activates automatic usergroup-removal code path so the test can verify guard conditions (same-name group should not be removed when not primary).
- **Risks:** Changing `USERGROUPS_ENAB` flips expected behavior and invalidates test intent.
- **Study notes:** Most directives are inert for this case; focus analysis on `USERGROUPS_ENAB` and any code paths gated by it.

### `sources/base-system/shadow/tests/usertools/userdel/07_userdel_usergroup_not_primary/config/etc/passwd`
- **Purpose:** User account fixture defining target user/group relationships.
- **Important symbols/config:** `foo:x:1000:1000:::/bin/false` makes `foo1` (GID 1000) the primary group; `foo2` is a second regular user.
- **Dependencies:** Must match `/etc/group` group IDs and `/etc/shadow` account names.
- **Integration role:** Primary source for `userdel` target selection and primary GID lookup.
- **Risks:** If `foo` primary GID is accidentally changed to 1002, the scenario stops being “not primary” and tests a different behavior.
- **Study notes:** Empty gecos/home for `foo` reduces side effects, isolating group-deletion behavior.

### `sources/base-system/shadow/tests/usertools/userdel/07_userdel_usergroup_not_primary/config/etc/shadow`
- **Purpose:** Password-aging/auth fixture for passwd users.
- **Important symbols/config:** `foo:!:` and `foo2:!:` lock passwords; standard aging fields are present.
- **Dependencies:** Username parity with `/etc/passwd` is required for shadow tool consistency checks.
- **Integration role:** Provides complete account state so `userdel` operates in a realistic shadow-enabled environment.
- **Risks:** Missing or mismatched entries can cause failures before the group-deletion logic is exercised.
- **Study notes:** Authentication state is not the target here; this file mainly prevents setup-level errors during the test.

