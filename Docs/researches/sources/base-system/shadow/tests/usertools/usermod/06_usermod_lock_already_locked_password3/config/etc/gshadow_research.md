# Research: sources/base-system/shadow/tests/usertools/usermod/06_usermod_lock_already_locked_password3/config/etc/gshadow

Source group: `group-008037-f194b83b2148`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose:** Baseline group database fixture for `usermod` test case `06_usermod_lock_already_locked_password3`; defines primary/supplementary group state before mutation.
- **Important symbols/config:** Standard `name:passwd:GID:members` format; `foo:x:1000:` creates a local user group; `users:x:100:foo`, `adm:x:4:root,foo`, `lp:x:7:foo,root`, etc. establish supplementary memberships relevant to “do not disturb unrelated data” checks.
- **Dependencies:** Parsed together with `passwd`, `shadow`, and `gshadow` by shadow-utils test harness and `usermod` code paths.
- **Integration role:** Provides group-side truth that should remain stable when test focuses on password locking behavior.
- **Risks/observations:** Group and gshadow membership are not fully aligned (for example `users`, `tty`), so tests may implicitly rely on tool tolerance for minor cross-file drift.
- **Study notes:** Track whether `usermod -L`/equivalent unexpectedly rewrites this file or normalizes memberships.

### `config/etc/gshadow`
- **Purpose:** Secure group database fixture paired with `group` for same test scenario.
- **Important symbols/config:** `name:passwd:admins:members`; mostly `*`-locked group passwords; notable `x` entries for `crontab` and `Debian-exim`; explicit admin/member examples (`fax:*:foo:foo`, `cdrom:*:foo:foo`).
- **Dependencies:** Consumed by group management internals when shadow group support is enabled.
- **Integration role:** Validates that password-lock operations on a user account do not corrupt secure group records.
- **Risks/observations:** Intentional-looking divergence from `group` membership can mask accidental rewrites unless assertions are file-specific.
- **Study notes:** Compare pre/post test for untouched group-password/admin/member fields, especially entries with non-`*` password field values.

### `config/etc/passwd`
- **Purpose:** Account database fixture including target user `foo` for lock-related behavior.
- **Important symbols/config:** `foo:!blahblahblah:1000:1000::/home/foo:/bin/false` already has `!` prefix (password appears pre-locked in passwd field); system/service users are standard Debian-like fixtures.
- **Dependencies:** Primary account source for `usermod`; interacts with `shadow` depending on shadow mode and entry presence.
- **Integration role:** Core evidence for “already locked password” condition under test.
- **Risks/observations:** Since `foo` is already locked, expected behavior is usually idempotent/no-op on lock operation; regressions may double-prefix or alter unrelated fields.
- **Study notes:** Verify whether test asserts exact string stability for `foo` password token and unchanged UID/GID/home/shell fields.

### `config/etc/shadow`
- **Purpose:** Shadow password fixture for system accounts in this scenario.
- **Important symbols/config:** Standard `name:hash:lastchg:min:max:warn:inactive:expire:flag`; `Debian-exim:!` is locked; most service accounts use `*`; **no `foo` entry is present**.
- **Dependencies:** Used by password-locking code paths when shadow entries exist.
- **Integration role:** Absence of `foo` likely forces fallback/edge-path behavior using `passwd` entry only (inference based on file contents and test name).
- **Risks/observations:** Missing shadow entry for target user can trigger creation attempts, error paths, or fallback logic differences across builds/configs.
- **Study notes:** Confirm whether this test is specifically checking idempotent lock handling when user is pre-locked in `passwd` and absent from `shadow`; that is the highest-value assertion point here.

