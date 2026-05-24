# Research: sources/base-system/shadow/tests/failures/pwck/05_pwck_sort_system_passwd_rename_failure/config/etc/gshadow

Source group: `group-005421-01573d0eda6b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/pwck/05_pwck_sort_system_passwd_rename_failure/config/etc/group`
- **Purpose:** Test fixture for group database content used alongside `passwd`/`shadow` in a `pwck` failure scenario.
- **Important symbols/configuration:** Standard `/etc/group` format `name:x:GID:members`; mostly system groups (low GIDs), `nogroup` at `65534`, and user group `foo:x:1000:foo`.
- **Dependencies:** Must stay coherent with `gshadow` group names and with `passwd` primary GIDs (`foo` uses GID `1000`; many service users map to existing low-numbered groups).
- **Integration role:** Provides the group-side identity map so the test can focus on rename-failure behavior rather than missing-group corruption.
- **Risks:** Fixture is distro-shaped (Debian-style groups), so behavior may differ if tooling assumes another baseline; ordering expectations can matter if sort/normalize code is under test.
- **Study notes:** Check whether test assertions depend on exact group order vs only semantic validity.

## FILE: `sources/base-system/shadow/tests/failures/pwck/05_pwck_sort_system_passwd_rename_failure/config/etc/gshadow`
- **Purpose:** Shadow-group companion file for the same fixture.
- **Important symbols/configuration:** `/etc/gshadow` format `name:passwd:admins:members`; most entries use `*` (no usable group password), while `crontab`/`Debian-exim` use `x`; `foo` includes member `foo`.
- **Dependencies:** Should mirror all group names from `group`; membership/admin fields should stay consistent with intended group semantics.
- **Integration role:** Ensures `pwck`/related checks see a complete group+gshadow pair, reducing unrelated validation noise.
- **Risks:** Any name mismatch with `group` can trigger different failures than rename handling; mixed `*`/`x` password markers may exercise parser edge paths.
- **Study notes:** Verify test harness does not accidentally treat `x` here as an error condition; in fixtures it is often intentional compatibility data.

## FILE: `sources/base-system/shadow/tests/failures/pwck/05_pwck_sort_system_passwd_rename_failure/config/etc/passwd`
- **Purpose:** Main account database fixture for the `pwck` rename-failure test case.
- **Important symbols/configuration:** `/etc/passwd` format `user:x:UID:GID:gecos:home:shell`; includes classic system users plus `Debian-exim` (`UID/GID 102`) and regular user `foo` (`1000`); `nobody` uses `65534`.
- **Dependencies:** Must align with `shadow` usernames and with `group` GIDs. Shell/home choices (`/bin/false`, `/nonexistent`) reflect service-account conventions.
- **Integration role:** Input likely intended for `pwck -s`/system-account sorting path (inferred from directory name), while filesystem-side rename operation is expected to fail.
- **Risks:** UID order is not strictly monotonic near tail (`65534` appears before `102` and `1000`), which can intentionally trigger sort/write behavior; if altered, test may stop covering the intended code path.
- **Study notes:** Confirm whether expected output checks for attempted rewrite/sort before rename failure is injected.

## FILE: `sources/base-system/shadow/tests/failures/pwck/05_pwck_sort_system_passwd_rename_failure/config/etc/shadow`
- **Purpose:** Password-aging/auth companion for `passwd` entries in the same scenario.
- **Important symbols/configuration:** `/etc/shadow` format `user:hash:lastchg:min:max:warn:inactive:expire:reserved`; `root` has an MD5-style hash, most system accounts are `*` (locked), and some (`Debian-exim`, `foo`) use `!` (disabled password).
- **Dependencies:** Username set must match `passwd` exactly for clean `pwck` cross-file checks.
- **Integration role:** Completes account metadata so test exercises file-update/rename failure rather than missing-shadow-entry errors.
- **Risks:** Legacy hash format for `root` is weak by modern standards, but acceptable in isolated test data; changing lock markers (`*` vs `!`) can alter validation behavior.
- **Study notes:** If debugging failures, first verify one-to-one `passwd`↔`shadow` name parity, then focus on rename syscall failure injection path.

