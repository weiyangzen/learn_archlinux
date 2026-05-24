# Research: sources/base-system/shadow/tests/usertools/useradd/49_useradd-G_invalid_group/config/etc/gshadow

Source group: `group-007890-6c8d7906dfd5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/49_useradd-G_invalid_group/config/etc/group`
- **Purpose:** Baseline group database fixture for `useradd` test case `49_useradd-G_invalid_group`; defines what groups are valid before invoking `useradd -G ...`.
- **Important symbols/config:** Standard `/etc/group` format `name:x:GID:members`; many system groups plus `users:100`, `nogroup:65534`, and service groups like `crontab:101`, `Debian-exim:102`.
- **Dependencies:** Must stay consistent with `gshadow` group-name set and (where applicable) service account GIDs in `passwd`.
- **Integration role:** `useradd` resolves supplementary groups from this file; invalid-group behavior depends on target name not existing here.
- **Risks:** If a “supposed invalid” group accidentally exists in this fixture, the test can silently flip from negative to positive path.
- **Study notes:** Good fixture for checking name lookup, numeric GID parsing, and edge IDs (`65534`) in group resolution logic.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/49_useradd-G_invalid_group/config/etc/gshadow`
- **Purpose:** Shadow-group companion fixture for the same test environment.
- **Important symbols/config:** `/etc/gshadow` entries are `group:passwd:admins:members`; mostly `*` (locked/no usable group password), with `crontab` and `Debian-exim` using `x`.
- **Dependencies:** Group names should mirror `/etc/group`; parser behavior may differ if names diverge.
- **Integration role:** Ensures toolchain sees a coherent secure-group database while testing `useradd -G` validation.
- **Risks:** Inconsistencies with `/etc/group` can trigger unrelated failures (integrity/parsing) and mask the invalid-group assertion.
- **Study notes:** Presence of empty admin/member lists across all groups keeps focus on existence validation, not membership semantics.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/49_useradd-G_invalid_group/config/etc/passwd`
- **Purpose:** Baseline user account database fixture in the same isolated test root.
- **Important symbols/config:** Standard system/service accounts; key fields are UID/GID/home/shell. Notably `nobody:65534:65534` and `Debian-exim:102:102`.
- **Dependencies:** Primary GIDs should exist in `/etc/group`; account names should have corresponding `shadow` entries.
- **Integration role:** Provides existing account namespace so `useradd` runs in realistic state and avoids creating collisions unrelated to `-G` validation.
- **Risks:** If UID/GID mappings drift from group file, errors may surface outside test intent.
- **Study notes:** This fixture is sparse (no regular human users), minimizing confounders for group-option error-path testing.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/49_useradd-G_invalid_group/config/etc/shadow`
- **Purpose:** Password-aging/authentication companion to `passwd` for the test fixture.
- **Important symbols/config:** Mostly `*` (disabled logins), `Debian-exim:!` (locked), root has a hash; aging fields set (`lastchg`, `min`, `max`, `warn`).
- **Dependencies:** Entry names must align with `/etc/passwd`.
- **Integration role:** Keeps NSS/auth files complete so `useradd` test executes in a valid shadow-enabled environment.
- **Risks:** Name mismatch with `passwd` can cause account DB integrity issues that distract from invalid-group behavior.
- **Study notes:** Authentication content is largely irrelevant to `-G` semantics, but structural correctness is important to avoid setup-induced failures.

