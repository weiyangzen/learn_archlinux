# Research: sources/base-system/shadow/tests/failures/newusers/10_newusers_time_0/data/newusers.list

Source group: `group-005407-1fd78a58d9da`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/failures/newusers/10_newusers_time_0/data/group`
- **Purpose:** Group database fixture for a `newusers` failure test case (`time_0` scenario).
- **Important symbols/config:** Standard `/etc/group` format `name:x:gid:members`; notable entries are `bar:x:1000:` (likely `foo`’s primary group by GID) and supplemental memberships for `foo` in `adm`, `lp`, `fax`, `floppy`, `users`.
- **Dependencies:** Must stay coherent with [`passwd`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/newusers/10_newusers_time_0/data/passwd) (UID/GID mapping) and [`gshadow`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/newusers/10_newusers_time_0/data/gshadow) (shadow group membership/admin data).
- **Integration role:** Baseline group state used when `newusers` processes [`newusers.list`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/newusers/10_newusers_time_0/data/newusers.list).
- **Risks:** Several entries appear intentionally inconsistent versus `gshadow` (for example `users` contains `foo` here but not in `gshadow`), which is useful for failure coverage but fragile if test intent is unclear.
- **Study notes:** Primary group members often do not appear in `/etc/group` member lists; membership can be implied via passwd GID.

## `sources/base-system/shadow/tests/failures/newusers/10_newusers_time_0/data/gshadow`
- **Purpose:** Shadow-group fixture paired with `group` for access control/admin metadata.
- **Important symbols/config:** `/etc/gshadow` format `group:passwd:admins:members`; mostly `*` locked passwords, with `x` for `crontab` and `Debian-exim`; `foo` appears as admin/member in a few groups (`fax`, `cdrom`, `disk`, `tty`).
- **Dependencies:** Must correspond to [`group`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/newusers/10_newusers_time_0/data/group); divergence may trigger validation or merge-path behavior in shadow tools.
- **Integration role:** Exercises how `newusers`/related shadow-utils behave when group and gshadow are not perfectly aligned.
- **Risks:** Inconsistencies (extra memberships/admins not present in `group`) can cause non-obvious failures and make root-cause attribution harder.
- **Study notes:** `*`/`x` semantics are implementation-sensitive across tools; treat this as fixture data, not production best practice.

## `sources/base-system/shadow/tests/failures/newusers/10_newusers_time_0/data/newusers.list`
- **Purpose:** Batch input file consumed by `newusers`.
- **Important symbols/config:** Single record: `foo:fooPass::bar:User Foo - Gecos Field::/bin/sh`. Empty UID and home fields request defaults/auto-allocation; GID/group is symbolic (`bar`).
- **Dependencies:** Drives updates in [`passwd`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/newusers/10_newusers_time_0/data/passwd), [`shadow`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/newusers/10_newusers_time_0/data/shadow), and potentially group files.
- **Integration role:** Minimal repro input for this failure case.
- **Risks:** Contains cleartext password input (`fooPass`) in fixture; acceptable for tests, unsafe outside isolated test data.
- **Study notes:** Field order and empty-field behavior are key to interpreting expected outputs.

## `sources/base-system/shadow/tests/failures/newusers/10_newusers_time_0/data/passwd`
- **Purpose:** Account database fixture after/for `newusers` processing.
- **Important symbols/config:** `/etc/passwd` format `user:x:uid:gid:gecos:home:shell`; `foo:x:1000:1000:User Foo - Gecos Field::/bin/sh` matches `newusers.list` intent (`gid` points to group `bar` with GID 1000).
- **Dependencies:** Must align with [`group`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/newusers/10_newusers_time_0/data/group) for primary group and with [`shadow`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/newusers/10_newusers_time_0/data/shadow) for password/aging fields.
- **Integration role:** Confirms whether account creation/update succeeded structurally.
- **Risks:** Empty home directory field for `foo` may be intentional but can affect downstream assumptions in tools expecting non-empty home paths.
- **Study notes:** `foo` primary group is represented by numeric GID, not by explicit membership list in `/etc/group`.

## `sources/base-system/shadow/tests/failures/newusers/10_newusers_time_0/data/shadow`
- **Purpose:** Password-aging fixture corresponding to `passwd`.
- **Important symbols/config:** `/etc/shadow` format `user:hash:lastchg:min:max:warn:inactive:expire:reserved`; `foo` uses tokenized hash `@PASS_SHA512 fooPass@` and `lastchg` is `0` (consistent with `time_0` naming).
- **Dependencies:** Must pair 1:1 with [`passwd`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/newusers/10_newusers_time_0/data/passwd) usernames; hash token likely depends on test harness substitution logic.
- **Integration role:** Core artifact for validating password hashing and deterministic aging-time behavior in failure-path testing.
- **Risks:** If token substitution is skipped/misconfigured, literal placeholder text may break authentication-path assertions; mixed hash styles in fixture (e.g., legacy `$1$` for root) can confuse naive parsers.
- **Study notes:** `lastchg=0` is a strong signal this case is testing time-dependent behavior deterministically, not normal runtime timestamps.

