# Research: sources/base-system/shadow/tests/cktools/pwck/32_pwck_quiet/config/etc/gshadow

Source group: `group-005026-f7293933f04c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/cktools/pwck/32_pwck_quiet/config/etc/group`
- **Purpose**: Test fixture for `/etc/group` content in a `pwck` quiet-mode scenario.
- **Important symbols/config**: Standard `name:passwd:GID:members` entries; most passwords are `x`; no explicit member lists; includes system GIDs (`0..102`) and `nogroup` (`65534`).
- **Dependencies**: Should align with `gshadow` group names and with `passwd` primary GIDs.
- **Integration role**: Provides group database context for account consistency checks (even when focus is `pwck`).
- **Risks/edge signals**: `passwd` references GID `103` (`Debian-exim2`, `Debian-exim3`), but this group file has no GID `103`, which is likely intentional invalid data for diagnostics.
- **Study notes**: Good file to cross-check name/GID integrity against `passwd` and `gshadow`; supplemental memberships are intentionally empty to reduce noise.

### `sources/base-system/shadow/tests/cktools/pwck/32_pwck_quiet/config/etc/gshadow`
- **Purpose**: Companion secure group database fixture.
- **Important symbols/config**: `name:passwd:admins:members`; most passwords are `*` (locked), but `crontab` and `Debian-exim` use `x`.
- **Dependencies**: Name-level pairing with `group`; semantics depend on shadow-group parsing rules.
- **Integration role**: Ensures group shadow data is present/parseable while account checks run.
- **Risks/edge signals**: `x` in gshadow password field is unusual compared with common `*`/`!` locking patterns; could be intentional to test parser tolerance.
- **Study notes**: Compare 1:1 group-name coverage with `group`; here it appears aligned.

### `sources/base-system/shadow/tests/cktools/pwck/32_pwck_quiet/config/etc/passwd`
- **Purpose**: Primary negative/edge-case fixture for `pwck`.
- **Important symbols/config**: Standard `login:x:UID:GID:GECOS:home:shell`; contains deliberate anomalies:
  - Duplicate login name: `Debian-exim` appears twice.
  - Duplicate UID: `102` used by `Debian-exim` and `Debian-exim3`.
  - Missing primary group reference: GID `103` users exist, but no matching GID in `group`.
- **Dependencies**: Must be consistent with `shadow` (login presence) and `group` (GID existence).
- **Integration role**: Likely main trigger source for quiet-mode behavior validation (what is suppressed vs still reported).
- **Risks/edge signals**: Ambiguous identity mapping from duplicate names/UIDs can produce multiple diagnostics; good stress case for deterministic reporting.
- **Study notes**: This is the key file for understanding expected `pwck` findings in test `32_pwck_quiet`.

### `sources/base-system/shadow/tests/cktools/pwck/32_pwck_quiet/config/etc/shadow`
- **Purpose**: Shadow-auth fixture paired with `passwd`.
- **Important symbols/config**: `login:hash:lastchg:min:max:warn:inactive:expire:flag`; `root` has an MD5-style hash (`$1$...`), most service users are locked with `*`, `Debian-exim` uses `!`.
- **Dependencies**: Login names should match `passwd` entries.
- **Integration role**: Enables `pwck` to check passwd/shadow account consistency and lock-state parsing.
- **Risks/edge signals**: Only one `Debian-exim` shadow entry while `passwd` has `Debian-exim`, `Debian-exim2`, `Debian-exim3` and a duplicate `Debian-exim`; this likely drives missing-shadow and duplicate-user checks.
- **Study notes**: Focus on name matching behavior under duplicate/extra passwd identities; this file is intentionally simpler than passwd to expose mismatches.

