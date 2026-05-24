# Research: sources/base-system/shadow/tests/grouptools/groupadd/20_groupadd_add_existing_GID/config/etc/gshadow

Source group: `group-006087-8731944537e2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/groupadd/20_groupadd_add_existing_GID/config/etc/group`
- **Purpose:** Static `/etc/group` fixture for a `groupadd` test case focused on handling an already-used GID.
- **Important symbols/configuration:** Group entries are `name:passwd:GID:members`; key test-relevant entry is `foo:x:1000:` (GID 1000 already occupied). Includes many standard system groups plus `users` (100) and `nogroup` (65534).
- **Dependencies:** Must stay aligned with [`gshadow`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/groupadd/20_groupadd_add_existing_GID/config/etc/gshadow ) for group names; indirectly relates to `passwd` primary GIDs for existing users.
- **Integration role:** Baseline identity DB consumed by shadow `groupadd` test harness; establishes collision condition before command execution.
- **Risks:** If `foo` or GID `1000` is changed/removed, test intent (“existing GID”) can silently break. Inconsistencies with `gshadow` can cause failures unrelated to GID logic.
- **Study notes:** `x` indicates encrypted group password stored elsewhere (`gshadow`) or unused.

### FILE: `sources/base-system/shadow/tests/grouptools/groupadd/20_groupadd_add_existing_GID/config/etc/gshadow`
- **Purpose:** Companion secure group database fixture for the same test environment.
- **Important symbols/configuration:** Format `group:passwd:admins:members`; most entries use `*` (locked/no login-style password), some use `x` (`crontab`, `Debian-exim`), and `foo:*::` exists to match `/etc/group`.
- **Dependencies:** Name-level one-to-one mapping with [`group`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/groupadd/20_groupadd_add_existing_GID/config/etc/group ) is required by shadow tools.
- **Integration role:** Ensures group metadata consistency so `groupadd` behavior is tested under realistic shadow-enabled conditions.
- **Risks:** Missing `foo` here while present in `/etc/group` can trigger consistency errors and mask target behavior.
- **Study notes:** Empty admin/member fields (`::`) mean no explicit group admins/members in fixture.

### FILE: `sources/base-system/shadow/tests/grouptools/groupadd/20_groupadd_add_existing_GID/config/etc/passwd`
- **Purpose:** User account fixture providing a complete account namespace during test execution.
- **Important symbols/configuration:** Format `user:passwd:UID:GID:gecos:home:shell`; includes standard system/service users. No user has primary GID 1000; `Debian-exim` uses UID/GID 102.
- **Dependencies:** References group IDs defined in [`group`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/groupadd/20_groupadd_add_existing_GID/config/etc/group ) (e.g., 60, 12, 33, 102, 65534).
- **Integration role:** Provides realistic passwd state so `groupadd` runs with typical NSS files present, not just isolated group files.
- **Risks:** If primary GIDs drift away from group definitions, tests may fail for unrelated account-integrity reasons.
- **Study notes:** Most shells are `/bin/sh`; service accounts include non-login shells (`/bin/false`) as expected in fixture data.

### FILE: `sources/base-system/shadow/tests/grouptools/groupadd/20_groupadd_add_existing_GID/config/etc/shadow`
- **Purpose:** Secure password-aging fixture matching `/etc/passwd` users.
- **Important symbols/configuration:** Format `user:hash:lastchg:min:max:warn:inactive:expire:reserved`; mostly `*` (locked), root has MD5-style hash prefix `$1$...`, `Debian-exim` has `!` (disabled password).
- **Dependencies:** Must remain username-synchronized with [`passwd`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/groupadd/20_groupadd_add_existing_GID/config/etc/passwd ).
- **Integration role:** Supplies complete shadow-enabled account context so group tool tests execute in a realistic filesystem DB set.
- **Risks:** Username mismatches with `/etc/passwd` can trigger tool warnings/errors and obscure groupadd GID-collision behavior.
- **Study notes:** Aging values are mostly uniform (`0:99999:7`), indicating fixture prioritizes structural validity over policy variation.

