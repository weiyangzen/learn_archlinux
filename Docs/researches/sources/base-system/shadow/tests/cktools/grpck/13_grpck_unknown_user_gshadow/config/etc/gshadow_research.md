# Research: sources/base-system/shadow/tests/cktools/grpck/13_grpck_unknown_user_gshadow/config/etc/gshadow

Source group: `group-004874-eb2853d6efe7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/cktools/grpck/13_grpck_unknown_user_gshadow/config/etc/group`

- Purpose: Provides the `/etc/group` side of a `grpck` test fixture with mostly standard system groups plus a custom `foo` group.
- Important symbols/config: Classic `name:passwd:gid:members` format; key entry is `foo:x:1000:daemon,bin`.
- Dependencies: Member names should exist in `/etc/passwd`; group names/members should stay consistent with `/etc/gshadow`.
- Integration role: Acts as the canonical group list that `grpck` cross-checks against `gshadow`.
- Risks/signals: If `gshadow` contains extra members or unknown users, this file becomes the comparison baseline that exposes drift.
- Study notes: `foo` here has only `daemon,bin`, which is intentionally narrower than `gshadow`’s `foo` membership.

## FILE: `sources/base-system/shadow/tests/cktools/grpck/13_grpck_unknown_user_gshadow/config/etc/gshadow`

- Purpose: Supplies the secure group database for the same fixture, intentionally containing a problematic member.
- Important symbols/config: `group:passwd:admins:members`; critical line is `foo:*::daemon,foo2,bin`.
- Dependencies: Group names must exist in `/etc/group`; listed members should exist in `/etc/passwd`.
- Integration role: Primary trigger for this scenario: `foo2` appears here but is not a known user in `passwd`.
- Risks/signals: Unknown user in gshadow member list (`foo2`) and membership mismatch vs `/etc/group` (`foo` has no `foo2`) are exactly the class of inconsistency `grpck` should report.
- Study notes: Most entries use `*`; a couple use `x` (`crontab`, `Debian-exim`), likely irrelevant to this specific unknown-user check.

## FILE: `sources/base-system/shadow/tests/cktools/grpck/13_grpck_unknown_user_gshadow/config/etc/passwd`

- Purpose: Defines valid user accounts for identity resolution in the fixture.
- Important symbols/config: Standard `name:x:uid:gid:gecos:home:shell`; includes `foo` (uid/gid 1000) but does not include `foo2`.
- Dependencies: Primary GIDs should map to groups in `/etc/group`; usernames should map to `/etc/shadow`.
- Integration role: Source of truth for whether group/gshadow member names are valid users during `grpck` checks.
- Risks/signals: Absence of `foo2` is intentional and drives the expected unknown-user finding from `gshadow`.
- Study notes: Dataset is minimal but coherent for system users; `foo` exists, so only `foo2` is anomalous.

## FILE: `sources/base-system/shadow/tests/cktools/grpck/13_grpck_unknown_user_gshadow/config/etc/shadow`

- Purpose: Completes account database realism with password/aging records for users in `passwd`.
- Important symbols/config: `name:hash:lastchg:min:max:warn:inactive:expire:reserved`; `foo` is locked (`!`), root has a hash, system users mostly `*`.
- Dependencies: Username set should align with `/etc/passwd` (it does for listed users).
- Integration role: Likely ancillary for this `grpck` case; not the direct source of the unknown group-member error.
- Risks/signals: No `foo2` entry, consistent with its nonexistence; if present, it would contradict the intended test condition.
- Study notes: This file mainly ensures fixture completeness and avoids unrelated account-db inconsistencies.

