# Research: sources/base-system/shadow/tests/log/lastlog/16_lastlog_extra_arg/config/etc/gshadow

Source group: `group-006566-a30dd212e1f9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/log/lastlog/16_lastlog_extra_arg/config/etc/group`
- **Purpose:** Test fixture for Unix group database used by `shadow` lastlog test case `16_lastlog_extra_arg`.
- **Important symbols/configuration:** Standard `/etc/group` format `name:passwd:GID:members`; includes core system groups (`root`, `daemon`, `shadow`, `utmp`, `users`, `nogroup`) and Debian-style service groups (`www-data`, `Debian-exim`).
- **Dependencies:** Consumed by libc/NSS group lookup (`getgr*`) and any tool in the test that resolves primary/secondary groups.
- **Integration role:** Provides GID namespace that must align with `/etc/passwd` primary GIDs and `/etc/gshadow` group names.
- **Risks:** Member lists are mostly empty, so tests depending on supplementary group membership are not covered; fixture is distro-specific (Debian-like IDs), which can hide portability issues.
- **Study notes:** Validate name/GID parity against `passwd` and `gshadow`; note presence of privileged groups (`shadow`, `utmp`) relevant to login/account tooling behavior.

### FILE: `sources/base-system/shadow/tests/log/lastlog/16_lastlog_extra_arg/config/etc/gshadow`
- **Purpose:** Shadowed group credential fixture paired with `/etc/group`.
- **Important symbols/configuration:** `/etc/gshadow` format `name:passwd:admins:members`; most entries use `*` (no valid group password), while `crontab` and `Debian-exim` use `x` placeholder.
- **Dependencies:** Parsed by shadow-aware group tools (`gpasswd`, `newgrp`, library routines) when group-password/admin semantics are involved.
- **Integration role:** Must keep one-to-one group name coverage with `/etc/group`; acts as secure sidecar for group auth metadata.
- **Risks:** Mixed `*` and `x` conventions may matter if tests assert exact lock semantics; empty admin/member fields limit coverage of delegated group administration paths.
- **Study notes:** Check whether target test exercises gshadow parsing at all; if not, this file is mostly consistency scaffolding.

### FILE: `sources/base-system/shadow/tests/log/lastlog/16_lastlog_extra_arg/config/etc/passwd`
- **Purpose:** User account fixture for identity lookup during lastlog-related test execution.
- **Important symbols/configuration:** `/etc/passwd` fields `name:x:UID:GID:GECOS:home:shell`; contains root/system/service accounts and `Debian-exim`; shells vary (`/bin/bash`, `/bin/sh`, `/bin/false`, `/bin/sync`).
- **Dependencies:** Core input for user resolution (`getpwnam/getpwuid`), UID iteration, home/shell metadata used by login/account utilities.
- **Integration role:** Defines UID/GID map that must match `/etc/shadow` usernames and `/etc/group` GIDs.
- **Risks:** Limited user set (no regular non-system interactive user except root) narrows behavioral coverage; service-account-heavy fixture may miss edge cases around normal users.
- **Study notes:** For lastlog tests, UID presence/order is typically key; verify expected target user exists and has corresponding shadow entry.

### FILE: `sources/base-system/shadow/tests/log/lastlog/16_lastlog_extra_arg/config/etc/shadow`
- **Purpose:** Password-aging/authentication fixture paired with `/etc/passwd`.
- **Important symbols/configuration:** `/etc/shadow` format `name:hash:lastchg:min:max:warn:inactive:expire:flag`; root has MD5-crypt hash (`$1$...`), many accounts are locked with `*`, `Debian-exim` locked with `!`; aging values mostly `12977/12991`, `min=0`, `max=99999`, `warn=7`.
- **Dependencies:** Used by shadow library and account tools for auth lock-state and aging policy evaluation.
- **Integration role:** Must contain matching usernames for passwd entries to avoid lookup/auth inconsistencies in test harness.
- **Risks:** Legacy MD5 hash for root is weak by modern standards (acceptable in fixture but security-irrelevant unless reused); lock marker differences (`*` vs `!`) can subtly change expected auth behavior.
- **Study notes:** If test is argument-validation focused (`extra_arg`), this file may be incidental, but still critical for baseline account resolution and deterministic parsing paths.

