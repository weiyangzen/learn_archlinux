# Research: sources/base-system/shadow/tests/chage/05_chsh_usage_2_users/config/etc/gshadow

Source group: `group-004561-477c03ef628b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/chage/05_chsh_usage_2_users/config/etc/group`
- Purpose: Static `/etc/group` fixture for a shadow-utils test scenario with multiple local users.
- Important symbols/configuration: Standard Debian-like system groups plus custom `myuser:x:424242:`; group record format is `name:passwd:GID:members`.
- Dependencies: Read by libc/NSS and shadow tools (`chsh`, `chage`, `usermod`, `login` paths in tests).
- Integration role: Provides the primary GID target (`424242`) used by `myuser1..myuser7` in `passwd`.
- Risks: No explicit member lists for test users (membership relies on primary GID only), which can hide supplementary-group behavior.
- Study notes: Fixture is minimal but intentionally realistic; includes many baseline system groups to avoid parser/lookup edge failures.

## `sources/base-system/shadow/tests/chage/05_chsh_usage_2_users/config/etc/gshadow`
- Purpose: Secure group database companion to `group` fixture.
- Important symbols/configuration: Most entries are locked with `*`; a few use `x` (`crontab`, `Debian-exim`, `myuser`); format is `group:passwd:admins:members`.
- Dependencies: Consumed by group-management/shadow tooling when privileged group metadata is needed.
- Integration role: Keeps group and gshadow namespaces aligned so tests can run against a coherent account DB set.
- Risks: Password field semantics (`*` vs `x`) are subtle and easy to misread in assertions.
- Study notes: Empty admins/members columns keep focus on account/shell-aging behavior rather than group administration logic.

## `sources/base-system/shadow/tests/chage/05_chsh_usage_2_users/config/etc/passwd`
- Purpose: User identity/shell fixture for multi-user behavior testing.
- Important symbols/configuration: `myuser1..myuser7` with UIDs `424242..424248`, shared GID `424242`, shell `/bin/bash`, home `/home`; standard system/service accounts are also present.
- Dependencies: Core input for account lookup (`getpwnam/getpwuid`) and shell-related commands (`chsh`) under test.
- Integration role: Defines the user set whose shell/aging policies are exercised via matching `shadow` rows.
- Risks: All test users share one home path (`/home`), which may mask per-user home-directory assumptions.
- Study notes: Using contiguous UIDs and a shared primary group makes per-user differences in `shadow` fields easier to isolate.

## `sources/base-system/shadow/tests/chage/05_chsh_usage_2_users/config/etc/shadow`
- Purpose: Password and aging-policy fixture paired with `passwd`.
- Important symbols/configuration: Format `user:hash:lastchg:min:max:warn:inactive:expire:reserved`; test users intentionally vary aging fields:
  - `myuser1`: baseline defaults.
  - `myuser2`: non-default `min=1`, `max=99996`, `warn=5`, shifted `lastchg`.
  - `myuser3/4`: explicit `expire` (`0` / `1`).
  - `myuser5/6/7`: explicit `inactive` (`0` / `1` / `1`).
- Dependencies: Used by shadow-utils aging/account-state logic (`chage` and related validation paths).
- Integration role: Supplies controlled edge cases for expiration/inactivity boundaries while keeping identity data stable in `passwd`.
- Risks: Includes real-looking MD5 crypt hashes (`$1$...`) and legacy-style values; if reused outside tests, security posture is weak.
- Study notes: This file carries most of the behavioral test signal; account-state permutations are encoded here, not in `passwd`/`group`.

