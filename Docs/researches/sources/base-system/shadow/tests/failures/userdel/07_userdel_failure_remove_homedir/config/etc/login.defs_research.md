# Research: sources/base-system/shadow/tests/failures/userdel/07_userdel_failure_remove_homedir/config/etc/login.defs

Source group: `group-005549-1c0ba019bbe1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/failures/userdel/07_userdel_failure_remove_homedir/config/etc/group`
- Purpose: Group database fixture for a `userdel` failure-case test; provides a realistic Debian-like baseline plus the target test group.
- Important symbols/config: `foo:x:1000:foo` is key (primary group for user `foo`, with `foo` listed as member). System groups/GIDs are conventional and stable.
- Dependencies: Must stay consistent with `passwd` (`foo` has GID 1000) and `gshadow` (`foo` group entry must exist).
- Integration role: Lets `userdel` exercise account/group cleanup logic under normal group topology.
- Risks: Any mismatch of group name/GID/member list across files can change behavior from “home removal failure” to earlier account-validation failure.
- Study notes: `USERGROUPS_ENAB yes` in `login.defs` makes this file relevant to possible user-private-group deletion side effects.

### `sources/base-system/shadow/tests/failures/userdel/07_userdel_failure_remove_homedir/config/etc/gshadow`
- Purpose: Secure group metadata companion to `group`; needed for shadow-utils consistency.
- Important symbols/config: `foo:*::foo` mirrors the `foo` group and keeps membership explicit; most groups use locked password marker `*`.
- Dependencies: Must align 1:1 by group name with `group`; parser behavior depends on valid `gshadow` format.
- Integration role: Prevents test failures caused by incomplete group-shadow state, so failure isolates `userdel` home-dir removal path.
- Risks: Desynchronization with `group` can cause unexpected errors/warnings unrelated to the intended scenario.
- Study notes: `crontab`/`Debian-exim` entries use `x` here, which is fixture-specific and worth preserving exactly for reproducibility.

### `sources/base-system/shadow/tests/failures/userdel/07_userdel_failure_remove_homedir/config/etc/login.defs`
- Purpose: Global shadow-utils config fixture used by `userdel` during test execution.
- Important symbols/config: `USERGROUPS_ENAB yes` (can trigger removal of user’s primary group), `USERDEL_CMD` is commented out (avoids external cleanup hooks), standard UID/GID ranges and logging defaults.
- Dependencies: Read directly by shadow tools (`useradd/usermod/userdel`); behavior can shift if defaults change.
- Integration role: Provides deterministic policy context so test focuses on built-in `userdel` logic.
- Risks: Large legacy config contains many non-test-critical knobs; edits can introduce incidental behavioral drift.
- Study notes: For this case, the most relevant controls are group-removal policy and absence of custom `USERDEL_CMD`.

### `sources/base-system/shadow/tests/failures/userdel/07_userdel_failure_remove_homedir/config/etc/passwd`
- Purpose: User/account fixture with target account `foo` to delete.
- Important symbols/config: `foo:x:1000:1000::/home/foo:/bin/false` defines UID/GID/home for the deletion target; system users provide realistic background state.
- Dependencies: `foo` must match `shadow` (password entry) and `group`/`gshadow` (GID/group name 1000).
- Integration role: Supplies the canonical home path (`/home/foo`) that `userdel -r` attempts to remove in this failure scenario.
- Risks: Changing `foo` home, UID/GID, or shell can alter tested code path and invalidate expected failure semantics.
- Study notes: `/bin/false` indicates non-login service-like account, reducing unrelated auth/login interactions.

### `sources/base-system/shadow/tests/failures/userdel/07_userdel_failure_remove_homedir/config/etc/shadow`
- Purpose: Shadow password fixture completing account database integrity.
- Important symbols/config: `foo:!:...` locks `foo` password; `x` in `passwd` requires corresponding shadow entries.
- Dependencies: Must remain synchronized with `passwd` usernames; field structure must parse cleanly for shadow-utils.
- Integration role: Ensures `userdel` operates in a valid shadow-enabled environment rather than failing on auth DB inconsistencies.
- Risks: Missing/invalid shadow rows would shift failure cause away from home-directory removal.
- Study notes: Password-aging fields are mostly inert for deletion tests; presence/format consistency is the key factor.

