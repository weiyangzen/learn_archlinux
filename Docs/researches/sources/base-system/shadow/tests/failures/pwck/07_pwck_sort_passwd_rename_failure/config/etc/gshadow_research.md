# Research: sources/base-system/shadow/tests/failures/pwck/07_pwck_sort_passwd_rename_failure/config/etc/gshadow

Source group: `group-005427-b9bfc02b8278`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/failures/pwck/07_pwck_sort_passwd_rename_failure/config/etc/group`
- **Purpose:** Test fixture for group database input in a `pwck` failure scenario (`sort_passwd_rename_failure` path suggests the failure is about rewrite/rename behavior, not primarily group parsing).
- **Important symbols/config:** Standard `/etc/group` format `name:passwd:GID:members`; mostly `x` in password field (shadowed group passwords), with system groups plus `foo:x:1000:foo`.
- **Dependencies:** Should align with `gshadow` group names and GIDs referenced by `/etc/passwd` users (`foo` uses GID 1000, `nobody/sync` use 65534 via `nogroup`).
- **Integration role:** Provides canonical group map so `pwck`/related checks can run while the test focuses on passwd-file update failure semantics.
- **Risks/edge cases in fixture:** Many groups have no listed members (normal), and several groups are present without matching passwd users (also normal); if test assertions assume strict user-group symmetry, that would be fragile.
- **Study notes:** Group ordering is mostly ascending by GID, helpful for deterministic compare/output in tests.

## `sources/base-system/shadow/tests/failures/pwck/07_pwck_sort_passwd_rename_failure/config/etc/gshadow`
- **Purpose:** Shadow companion for group metadata in the same failure test fixture.
- **Important symbols/config:** `/etc/gshadow` format `name:passwd:admins:members`; most entries use `*` (disabled group password), while `crontab` and `Debian-exim` use `x`; `foo:*::foo` mirrors `/etc/group` membership.
- **Dependencies:** Must stay name-synchronized with `/etc/group` (same group set/order here), and member lists should be coherent with group file semantics.
- **Integration role:** Enables tools that expect shadow-group backing when `/etc/group` uses `x` placeholders.
- **Risks/edge cases in fixture:** Mixed `*` vs `x` password tokens may be intentional coverage; changing them could alter parser/consistency-check behavior.
- **Study notes:** This file appears structurally consistent with `group`, so likely not the direct fault trigger in this test case.

## `sources/base-system/shadow/tests/failures/pwck/07_pwck_sort_passwd_rename_failure/config/etc/passwd`
- **Purpose:** Primary passwd input for `pwck` in a scenario named `sort_passwd_rename_failure`.
- **Important symbols/config:** Standard `/etc/passwd` fields; includes system users, `Debian-exim`, and `foo` test account. UIDs are largely ascending, with shells like `/bin/sh`, `/bin/false`, and service paths.
- **Dependencies:** Usernames must match `/etc/shadow` entries; GIDs must exist in `/etc/group` (`foo:1000`, `nobody/sync:65534`).
- **Integration role:** Likely the file `pwck` attempts to normalize/sort/rewrite, making it central to a rename-failure test path.
- **Risks/edge cases in fixture:** Presence of non-login shells and empty gecos fields is normal but useful branch coverage; any introduced username mismatch with shadow would shift test from rename-failure to consistency-failure behavior.
- **Study notes:** Data looks intentionally realistic and mostly coherent, suggesting the targeted failure is operational (file replacement) rather than semantic corruption.

## `sources/base-system/shadow/tests/failures/pwck/07_pwck_sort_passwd_rename_failure/config/etc/shadow`
- **Purpose:** Shadow password companion for passwd entries in this fixture.
- **Important symbols/config:** `/etc/shadow` format with aging fields; `root` has an MD5-style hash (`$1$...`), many system users use `*`, and `Debian-exim`/`foo` use `!` (locked).
- **Dependencies:** Must contain the same account names as `/etc/passwd` (it does for listed users), with compatible account states for checker logic.
- **Integration role:** Supports `pwck` account validation while passwd rewrite/rename behavior is exercised.
- **Risks/edge cases in fixture:** Legacy hash format for `root` is insecure by modern standards, but acceptable in a test fixture; changing lock markers (`*` vs `!`) can affect expected diagnostics.
- **Study notes:** Shadow aging values are uniform for most accounts, which reduces noise and helps isolate filesystem-operation failure behavior in the test.

