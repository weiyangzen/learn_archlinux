# Research: sources/base-system/shadow/tests/usertools/usermod/02_usermod-p_no_shadow_entry/config/etc/gshadow

Source group: `group-008022-546b01850c97`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/usermod/02_usermod-p_no_shadow_entry/config/etc/group`
- Purpose: Group database fixture for a `usermod` test case where user `foo` exists and is referenced across supplementary groups.
- Important symbols/config:
  - Format `name:x:GID:members`.
  - `foo` primary group exists as `foo:x:1000:`.
  - `foo` is a member of several groups (`adm`, `lp`, `fax`, `floppy`, `users`), giving realistic membership state.
- Dependencies: Must stay UID/GID-consistent with `passwd` (`foo` uses GID 1000) and name-consistent with `gshadow` group names.
- Integration role: Provides baseline group membership so password-update behavior can be tested without unrelated account-resolution failures.
- Risks:
  - Drift vs `gshadow` member/admin fields can create ambiguity about expected reconciliation behavior.
  - If `foo` group/GID mismatches `passwd`, failures may be misattributed to password logic.
- Study notes: Useful to verify whether `usermod -p` touches only auth files (`passwd`/`shadow`) and leaves group data unchanged.

### `sources/base-system/shadow/tests/usertools/usermod/02_usermod-p_no_shadow_entry/config/etc/gshadow`
- Purpose: Secure group database counterpart to `group`, used to validate behavior under split group metadata.
- Important symbols/config:
  - Format `group:passwd:admins:members`.
  - Most entries use `*` (locked/no direct group password use); some use `x` (`crontab`, `Debian-exim`).
  - `foo` appears in selected admin/member slots (`disk`, `fax`, `cdrom`, `floppy`, `tty`), not perfectly mirroring `group`.
- Dependencies: Name alignment with `group`; semantic coupling with NSS/group parsing rules in test environment.
- Integration role: Ensures test runs in an environment where both classic and shadow group stores exist, exercising realistic tool behavior.
- Risks:
  - Inconsistencies with `group` can produce side effects if tooling attempts sync/validation.
  - Non-empty admin/member fields may affect commands that implicitly normalize group records.
- Study notes: Compare parser/update paths that read `group` only vs both `group`+`gshadow`.

### `sources/base-system/shadow/tests/usertools/usermod/02_usermod-p_no_shadow_entry/config/etc/passwd`
- Purpose: Core account fixture showing `foo` present in `passwd` with a local password field.
- Important symbols/config:
  - Format `name:passwd:UID:GID:GECOS:home:shell`.
  - `foo:blahblahblah:1000:1000::/home/foo:/bin/false` is the key test subject.
  - Most system accounts use `x` in password field, indicating shadow-backed auth.
- Dependencies: Must align with `group`/`gshadow` on user/group naming and with `shadow` for shadow-managed accounts.
- Integration role: Creates the precondition “user exists in `passwd`” while companion `shadow` intentionally lacks `foo`.
- Risks:
  - Presence of non-`x` password text for `foo` may change code path (direct passwd-file auth field handling).
  - `/bin/false` shell could affect unrelated login-based test helpers if reused outside this case.
- Study notes: Critical for understanding fallback behavior when shadow entry is missing but passwd entry is editable.

### `sources/base-system/shadow/tests/usertools/usermod/02_usermod-p_no_shadow_entry/config/etc/shadow`
- Purpose: Shadow auth fixture intentionally missing `foo`, defining the negative condition in this scenario.
- Important symbols/config:
  - Format `name:hash:lastchg:min:max:warn:inactive:expire:flag`.
  - `root` has a real hash; many system users use `*`; `Debian-exim` uses `!` (locked).
  - No `foo` line is present.
- Dependencies: Coupled to `passwd` user list; mismatch is deliberate for this test.
- Integration role: Forces `usermod -p` path to handle “passwd entry exists, shadow entry absent” behavior.
- Risks:
  - If test harness auto-generates missing shadow entries, this fixture’s intended edge case is neutralized.
  - Behavior may vary by build/runtime options (e.g., shadow support toggles), causing portability-sensitive expectations.
- Study notes: This file is the key trigger for the case name `no_shadow_entry`; verify expected outcome (error vs fallback vs create) in adjacent test assertions/scripts.

