# Research: sources/base-system/shadow/tests/usertools/useradd/41_useradd_default_default_SKEL/config/etc/gshadow

Source group: `group-007858-593c35d28814`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/41_useradd_default_default_SKEL/config/etc/group`
- **Purpose**: Static test fixture for system group database used by `useradd` test case `41_useradd_default_default_SKEL`.
- **Important symbols/config**:
  - Canonical low-ID system groups (`root`=0, `daemon`=1, …).
  - Regular/shared groups like `users:x:100:` and `nogroup:x:65534:`.
  - Service-specific groups (`www-data`, `crontab`, `Debian-exim`), matching Debian-style defaults.
  - `x` in password field indicates shadowed group password (`/etc/gshadow`).
- **Dependencies**:
  - Must stay consistent with [`.../etc/gshadow`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/useradd/41_useradd_default_default_SKEL/config/etc/gshadow ).
  - GIDs must align with primary GIDs referenced in [`.../etc/passwd`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/useradd/41_useradd_default_default_SKEL/config/etc/passwd ).
- **Integration role**: Provides baseline namespace for group allocation and default group behavior during user creation tests.
- **Risks**:
  - Any accidental GID duplication/reordering can change allocator behavior and break deterministic assertions.
  - Fixture is distro-specific (Debian-like), so assumptions may not generalize.
- **Study notes**: Compare this file with expected post-`useradd` state to see whether new group creation/reuse behavior is under test.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/41_useradd_default_default_SKEL/config/etc/gshadow`
- **Purpose**: Shadow group metadata companion for the same `useradd` fixture.
- **Important symbols/config**:
  - Format: `group:passwd:admins:members`.
  - Most groups use `*` (non-usable group password), while `crontab` and `Debian-exim` use `x` (intentional edge/value variation).
  - Empty admin/member lists across entries.
- **Dependencies**:
  - One-to-one group-name alignment with [`.../etc/group`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/useradd/41_useradd_default_default_SKEL/config/etc/group ).
- **Integration role**: Ensures `useradd`/libshadow path reads a realistic group-shadow setup rather than plain `/etc/group` only.
- **Risks**:
  - Name mismatches or missing entries vs `/etc/group` can cause parser/consistency failures.
  - Non-`*` entries (`x`) may trigger alternate code paths; edits here can silently alter test coverage.
- **Study notes**: Useful for validating whether the test covers group-password handling or only account/group creation basics.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/41_useradd_default_default_SKEL/config/etc/passwd`
- **Purpose**: Baseline user account database for the test sandbox.
- **Important symbols/config**:
  - Root account: `uid=0 gid=0 shell=/bin/bash`.
  - Standard system/service accounts and homes (`daemon`, `www-data`, `Debian-exim`, etc.).
  - `nobody` and `sync` use `gid=65534` (`nogroup`).
  - Service login shells mostly `/bin/sh`; `Debian-exim` uses `/bin/false`.
- **Dependencies**:
  - Primary GIDs must exist in [`.../etc/group`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/useradd/41_useradd_default_default_SKEL/config/etc/group ).
  - Account names must align with [`.../etc/shadow`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/useradd/41_useradd_default_default_SKEL/config/etc/shadow ).
- **Integration role**: Starting account set against which `useradd` behavior (UID choice, home/skel behavior, defaults) is evaluated.
- **Risks**:
  - UID/GID shifts can affect “next available ID” outcomes.
  - Incomplete passwd↔shadow pairing can produce failures unrelated to target behavior.
- **Study notes**: Track the highest existing UID/GID and special shells to infer expected new-account defaults in this test.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/41_useradd_default_default_SKEL/config/etc/shadow`
- **Purpose**: Password aging/authentication shadow data corresponding to fixture accounts.
- **Important symbols/config**:
  - Root has an actual hash (`$1$...`, MD5-crypt style), others mostly `*` (locked/unusable).
  - `Debian-exim` uses `!` (explicitly locked).
  - Aging fields commonly `lastchg:12977`, `min=0`, `max=99999`, `warn=7`.
- **Dependencies**:
  - Must remain name-synchronized with [`.../etc/passwd`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/useradd/41_useradd_default_default_SKEL/config/etc/passwd ).
- **Integration role**: Gives `useradd` test a realistic auth backend so account creation can be validated with shadow-file updates enabled.
- **Risks**:
  - Real hash material in fixture can be mistaken as secure default; it is test data only.
  - Changing lock markers (`*` vs `!`) may alter login/expiry semantics and test expectations.
- **Study notes**: Distinguish account-lock semantics from account existence; this fixture is primarily about user DB state, not interactive authentication.

