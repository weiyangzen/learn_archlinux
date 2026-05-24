# Research: sources/base-system/shadow/tests/failures/pwck/09_pwck_create_shadow_entry_time_0/config/etc/gshadow

Source group: `group-005433-12b41daca212`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/pwck/09_pwck_create_shadow_entry_time_0/config/etc/group`
- **Purpose:** Baseline `/etc/group` fixture for a `pwck` failure test; defines primary/supplementary groups that must align with `passwd` GIDs and `gshadow` entries.
- **Important symbols/configuration:** Standard `name:x:GID:members` format; includes system groups plus `foo:x:1000:` used by users in `passwd`.
- **Dependencies:** Must stay consistent with `/etc/gshadow` (same group names) and with `/etc/passwd` user primary GIDs (`foo`/`bar` both use GID 1000).
- **Integration role:** Provides group-side truth so the test can isolate password/shadow consistency behavior rather than group creation issues.
- **Risks:** If group list diverges from `gshadow`, `pwck`/related checks may fail for the wrong reason and mask the intended scenario.
- **Study notes:** `bar` has no dedicated group entry (expected here because primary GID is `foo`=1000); this is normal in many setups.

### FILE: `sources/base-system/shadow/tests/failures/pwck/09_pwck_create_shadow_entry_time_0/config/etc/gshadow`
- **Purpose:** Secure group database fixture paired to `/etc/group` for the same test case.
- **Important symbols/configuration:** `group:passwd:admins:members`; mostly `*` (locked/no usable group password), with `crontab` and `Debian-exim` using `x`.
- **Dependencies:** Must mirror `/etc/group` group names 1:1 for integrity checks.
- **Integration role:** Prevents group-shadow mismatches from becoming the dominant failure in a test focused on user shadow entry handling.
- **Risks:** `x` vs `*` semantics can differ by tooling expectations; any missing or extra group here could change test outcome.
- **Study notes:** No explicit admin/member lists are set; this keeps fixture minimal and deterministic.

### FILE: `sources/base-system/shadow/tests/failures/pwck/09_pwck_create_shadow_entry_time_0/config/etc/passwd`
- **Purpose:** User account fixture that intentionally sets up a passwd/shadow inconsistency.
- **Important symbols/configuration:** Includes users `foo` (`UID 1000`, `GID 1000`) and `bar` (`UID 1001`, `GID 1000`); both have `/bin/sh`, home `/home`.
- **Dependencies:** Each passwd user should have a corresponding `/etc/shadow` entry; this file depends on `/etc/group` for valid primary GIDs.
- **Integration role:** Introduces the key trigger condition: `bar` exists in passwd but has no shadow entry.
- **Risks:** Generic `/home` path for both users is unusual but likely intentional for fixture simplicity; could confuse unrelated tests if reused broadly.
- **Study notes:** This is the strongest signal for the test name: `pwck` likely needs to create a missing shadow record for `bar`.

### FILE: `sources/base-system/shadow/tests/failures/pwck/09_pwck_create_shadow_entry_time_0/config/etc/shadow`
- **Purpose:** Secure password-aging fixture paired to `/etc/passwd`, intentionally incomplete.
- **Important symbols/configuration:** `user:hash:lastchg:min:max:warn:inactive:expire:reserved`; `foo` is locked (`!`), system users mostly `*`, root has a hash.
- **Dependencies:** Must correspond to `/etc/passwd` usernames; missing entries are what `pwck` validates/fixes.
- **Integration role:** Omits `bar` entry to force `pwck` remediation path; filename suggests created entry should use `lastchg=0` in this scenario.
- **Risks:** Historic day counts (`12977`, `12991`) are fixed test data; behavior may vary if tool logic depends on current date defaults.
- **Study notes:** Inference from fixture naming: this case likely asserts that auto-created shadow entries use time `0` rather than “today” when generated during repair.

