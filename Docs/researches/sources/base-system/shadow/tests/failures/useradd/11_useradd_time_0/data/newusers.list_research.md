# Research: sources/base-system/shadow/tests/failures/useradd/11_useradd_time_0/data/newusers.list

Source group: `group-005506-7f81dd8e81bb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/useradd/11_useradd_time_0/data/group`
- **Purpose:** Fixture for `/etc/group` state in a failure-oriented `useradd` test case.
- **Important symbols/config:** Standard system groups plus `foo:x:1000:`; `users:x:100:foo`; extra `foo` memberships in `adm`, `lp`, `fax`, `floppy`.
- **Dependencies:** Must align with `gshadow` membership/admin lists and with `passwd`/`shadow` identities.
- **Integration role:** Provides group DB input the test harness loads before running the failing scenario.
- **Risks/edge signals:** Cross-file inconsistencies exist (e.g., `users` contains `foo` here but not in `gshadow`; `tty` differs too), which may be intentional corruption for failure-path coverage.
- **Study notes:** Field format is `name:passwd:gid:members`; verify group-name resolution against `newusers.list` primary group requests.

## FILE: `sources/base-system/shadow/tests/failures/useradd/11_useradd_time_0/data/gshadow`
- **Purpose:** Fixture for `/etc/gshadow` paired with the above `group`.
- **Important symbols/config:** Mostly `*` locked group passwords; `foo:!::` (locked); `crontab` and `Debian-exim` use `x`; explicit admin/member entries for some groups.
- **Dependencies:** Semantically coupled to `group` (same group names, compatible membership/admin data).
- **Integration role:** Exercises secure-group handling during account/group updates in failure mode.
- **Risks/edge signals:** Deliberate mismatches vs `group` (`tty`, `users`, and admin/member placements) can trigger validation or sync-failure paths.
- **Study notes:** Field format `group:passwd:admins:members`; check how tooling reacts when `group` and `gshadow` disagree.

## FILE: `sources/base-system/shadow/tests/failures/useradd/11_useradd_time_0/data/newusers.list`
- **Purpose:** Input record for account creation/update tooling in this scenario.
- **Important symbols/config:** `foo:fooPass::bar:User Foo - Gecos Field::/bin/sh` has empty UID and home; primary group token is `bar`.
- **Dependencies:** Depends on group-name lookup (`bar`) and existing identity records in `passwd`/`shadow`.
- **Integration role:** Drives the operation under test with minimally specified fields.
- **Risks/edge signals:** `bar` is not present in provided `group`, which is a strong failure trigger; empty fields force defaulting behavior.
- **Study notes:** Parse order is `login:password:uid:gid:gecos:home:shell`; this case is good for testing group-resolution and default handling.

## FILE: `sources/base-system/shadow/tests/failures/useradd/11_useradd_time_0/data/passwd`
- **Purpose:** Fixture for `/etc/passwd` baseline before running the failure test.
- **Important symbols/config:** Existing `foo` account: `foo:x:1000:1000::/tmp/foo:/bin/foobar`; mostly Debian-like system accounts.
- **Dependencies:** Must correlate with `shadow` entry for `foo` and `group` GID `1000` (`foo` group).
- **Integration role:** Establishes pre-existing user state, likely to test update/conflict behavior.
- **Risks/edge signals:** `foo` already exists (possible duplicate-user path); shell `/bin/foobar` may be nonstandard/nonexistent in test env.
- **Study notes:** Field format `name:passwd:uid:gid:gecos:home:shell`; compare `foo` with `newusers.list` (same login, different requested shell/home defaults).

## FILE: `sources/base-system/shadow/tests/failures/useradd/11_useradd_time_0/data/shadow`
- **Purpose:** Fixture for `/etc/shadow` corresponding to `passwd`.
- **Important symbols/config:** `foo:!::0:99999:7:12:13849:` has locked password (`!`), **empty lastchg**, min `0`, inactive `12`, expire `13849`.
- **Dependencies:** One-to-one account mapping with `passwd`; timing fields influence account-aging logic.
- **Integration role:** Encodes the time/aging state likely central to `11_useradd_time_0`.
- **Risks/edge signals:** Empty `lastchg` plus explicit aging/expiry values is a high-probability trigger for time-field edge handling; locked account state adds another branch.
- **Study notes:** Field order `login:passwd:lastchg:min:max:warn:inactive:expire:flag`; this file is the key artifact for analyzing “time_0” semantics.

