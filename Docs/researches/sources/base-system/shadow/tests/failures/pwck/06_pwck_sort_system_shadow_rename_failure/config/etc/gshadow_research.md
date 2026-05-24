# Research: sources/base-system/shadow/tests/failures/pwck/06_pwck_sort_system_shadow_rename_failure/config/etc/gshadow

Source group: `group-005424-c58359d7f991`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/failures/pwck/06_pwck_sort_system_shadow_rename_failure/config/etc/group`
- **Purpose:** Fixture `/etc/group` for a `pwck` failure test case; provides baseline group database content during a scenario named around “sort system shadow rename failure.”
- **Important symbols/config:** Standard `name:passwd:GID:members` entries; includes core system groups (`root`, `daemon`, `mail`, etc.), high GID `nogroup:65534`, service groups (`crontab`, `Debian-exim`), and test user group `foo:x:1000:foo`.
- **Dependencies:** Must stay coherent with `gshadow` group names and with `passwd` primary GIDs (`foo` uses GID 1000; `sync`/`nobody` map to GID 65534).
- **Integration role:** One of the four canonical account DB files used by shadow-utils checks; likely loaded alongside `gshadow/passwd/shadow` in this failure harness.
- **Risks:** Ordering is not purely numeric by GID (`nogroup` appears before `crontab`/`Debian-exim`/`foo`), which can exercise sort/normalization behavior; any name/GID drift from other files can change expected failure mode.
- **Study notes:** This file looks Debian-like with an injected `foo` account to create deterministic non-system coverage.

## `sources/base-system/shadow/tests/failures/pwck/06_pwck_sort_system_shadow_rename_failure/config/etc/gshadow`
- **Purpose:** Companion secure group DB fixture for the same failure test.
- **Important symbols/config:** `group:password:admins:members` format; mostly `*` (no usable group password), with `crontab` and `Debian-exim` using `x`; `foo:*::foo` mirrors member assignment in `group`.
- **Dependencies:** Group names and member lists should match `/etc/group`; parser behavior depends on valid 4-field records for all lines.
- **Integration role:** Validates consistency checks between public and shadowed group databases when test harness runs account verification tools.
- **Risks:** Password marker differences (`*` vs `x`) may be intentional edge conditions; accidental mismatch with `/etc/group` can produce failures unrelated to rename/sort path under test.
- **Study notes:** Entry order mirrors `group`, preserving cross-file positional expectations if tooling compares sequentially.

## `sources/base-system/shadow/tests/failures/pwck/06_pwck_sort_system_shadow_rename_failure/config/etc/passwd`
- **Purpose:** Primary user database fixture that `pwck` validates against `/etc/shadow` (and indirectly groups).
- **Important symbols/config:** `name:passwd:UID:GID:GECOS:home:shell`; contains root/system users plus `Debian-exim` and test user `foo` (`UID/GID 1000`, shell `/bin/false`).
- **Dependencies:** Usernames must align with `/etc/shadow`; primary GIDs should exist in `/etc/group` (`1000 -> foo`, `65534 -> nogroup`).
- **Integration role:** Drives account-order and identity mapping used by `pwck`; likely the source ordering that shadow-side sorting logic references.
- **Risks:** Any username omission/addition relative to `shadow` changes failure semantics; locked/non-login shells are expected and should not be treated as corruption.
- **Study notes:** File includes realistic Debian service accounts, which helps keep test behavior close to production parsing paths.

## `sources/base-system/shadow/tests/failures/pwck/06_pwck_sort_system_shadow_rename_failure/config/etc/shadow`
- **Purpose:** Secure password-aging fixture paired with `passwd`, central to `pwck` consistency checks and the named sort/rename failure scenario.
- **Important symbols/config:** `name:hash:lastchg:min:max:warn:inactive:expire:reserved`; `root` has a real hash, most system users `*`, and `Debian-exim`/`foo` use `!` (locked).
- **Dependencies:** Username set/order should correspond to `passwd`; aging fields are uniform (`12977/0/99999/7`) except root `lastchg`.
- **Integration role:** Target file likely involved in “sort system shadow” operation; rename failure in this test name suggests the harness exercises write-temp-and-rename behavior after validation/sorting.
- **Risks:** Real hash material in fixtures can be sensitive in other contexts (even if historical/test-only); ordering or field-count edits can alter parser path and mask the intended rename-failure condition.
- **Study notes:** Presence of both `*` and `!` lock styles gives coverage across multiple “non-login” encodings while preserving passwd-shadow name parity.

