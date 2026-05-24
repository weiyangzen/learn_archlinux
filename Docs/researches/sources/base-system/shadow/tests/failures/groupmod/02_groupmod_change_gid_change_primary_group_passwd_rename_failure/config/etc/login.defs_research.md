# Research: sources/base-system/shadow/tests/failures/groupmod/02_groupmod_change_gid_change_primary_group_passwd_rename_failure/config/etc/login.defs

Source group: `group-005293-e094e9a30538`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose:** Baseline group database for a `groupmod` failure test case.
- **Important symbols/configuration:** Contains standard system groups plus `foo:x:1000:`. GID `1000` is the key test value.
- **Dependencies:** Must stay consistent with `gshadow` group names and with `passwd` primary GIDs. `foo` here aligns with `foo` user primary GID `1000` in `passwd`.
- **Integration role:** Input state for a scenario where `groupmod` changes a group GID that is also a user’s primary group.
- **Risks:** If updates are non-atomic, `group` can diverge from `passwd`/`gshadow` after simulated rename failure.
- **Study notes:** Focus on whether post-failure state keeps `foo` unchanged across all account files.

### `config/etc/gshadow`
- **Purpose:** Shadowed group metadata paired with `group`.
- **Important symbols/configuration:** Mirrors group names including `foo:*::`; most entries use `*`, while some (`crontab`, `Debian-exim`) use `x`.
- **Dependencies:** One-to-one name coupling with `/etc/group`; `groupmod` operations should keep both files synchronized.
- **Integration role:** Validates that group-side metadata is not partially updated when the passwd-side rename step fails.
- **Risks:** Group rename/GID-change flows can leave `group` and `gshadow` mismatched if rollback is incomplete.
- **Study notes:** Check for exact name parity with `group` before and after failure injection.

### `config/etc/login.defs`
- **Purpose:** Global shadow/login defaults used by account-management tools during tests.
- **Important symbols/configuration:** `UID_MIN 1000`, `GID_MIN 100`, `GID_MAX 60000`, `USERGROUPS_ENAB yes`; broad defaults for password aging and login behavior.
- **Dependencies:** Parsed by shadow utilities (including account/group tooling) for policy defaults.
- **Integration role:** Provides realistic distro-like environment so `groupmod` behavior is exercised under normal config assumptions.
- **Risks:** Test sensitivity to policy defaults (e.g., allocation ranges) if changed; can alter behavior indirectly.
- **Study notes:** For this case, static IDs are preassigned, so `login.defs` is mostly environmental context, not the primary failure trigger.

### `config/etc/passwd`
- **Purpose:** User account database used to validate primary-group rewrites during `groupmod`.
- **Important symbols/configuration:** `foo:x:1000:1000:::/bin/false` makes `foo` group (`gid 1000`) the user’s primary GID.
- **Dependencies:** Primary GIDs must resolve to existing groups in `group`. Name/service accounts should remain untouched by this scenario.
- **Integration role:** Central to this test: path name indicates failure at passwd rename step while updating primary group mapping.
- **Risks:** Partial write/rename failure can corrupt or stale `passwd`, causing broken UID/GID mappings.
- **Study notes:** Verify atomicity guarantees: either old `passwd` preserved intact or fully updated version installed.

### `config/etc/shadow`
- **Purpose:** Password aging/authentication shadow file paired with `passwd`.
- **Important symbols/configuration:** `foo:!` and `Debian-exim:!` indicate locked passwords; most service accounts use `*`.
- **Dependencies:** Must remain username-aligned with `passwd`; not expected to change for a pure group/GID operation.
- **Integration role:** Stability control file to ensure unrelated auth data is unaffected by `groupmod` failure path.
- **Risks:** Unexpected edits here would indicate over-broad or unsafe update logic in tooling.
- **Study notes:** In this scenario, `shadow` should be a no-op reference artifact; any delta is suspicious.

