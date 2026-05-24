# Research: sources/base-system/shadow/man/tr/man5/passwd.5

Source group: `group-004506-5ea23821cda3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/man/tr/man5/passwd.5`

- **Purpose:** Turkish `man 5 passwd` page documenting `/etc/passwd` account database semantics for system administrators/users.
- **Important symbols/configuration:**
  - Record layout: `hesap:parola:UID:GID:GECOS:dizin:kabuk`
  - `parola` may be encrypted password or `*` placeholder.
  - Default shell behavior noted: unspecified shell falls back to `/bin/sh`; invalid shell blocks `login(1)`.
  - Emphasizes UID/GID mapping, GECOS informational field, home directory, login shell.
- **Dependencies/references:** Mentions `/etc/passwd`, `/etc/shadow`, `/etc/group`; references `login(1)`, `passwd(1)`, `su(1)`, `group(5)`, `shadow(5)`, plus remote/job tools (`rlogin`, `rsh`, `cron`, `at`).
- **Integration role:** Acts as localized operational guidance in the `shadow` docs set, complementing `shadow(5)` and account-management commands.
- **Risks/limitations:**
  - Security guidance is partly historical; statements around `*` and access paths reflect older service models.
  - Translation/man content is old (original 1998, TR translation 2004), so modern PAM/NSS behavior and hardening practices may differ.
  - Notes that locking via password field alone may not fully disable all execution paths.
- **Study notes:** Cross-check with current upstream `passwd(5)`/`shadow(5)` and distro auth stack docs before using as authoritative security policy.

## `sources/base-system/shadow/man/tr/man5/shadow.5`

- **Purpose:** Turkish `man 5 shadow` page describing `/etc/shadow` encrypted password storage and password-aging/account-expiry metadata.
- **Important symbols/configuration:**
  - Documents shadow entry fields (username, hash, last-change day, min/max age, warn, inactive, expire, reserved).
  - Time values are defined as “days since 1 Jan 1970”.
  - States `/etc/shadow` values override overlapping `/etc/passwd` data.
  - Requires restricted read permissions for non-root users.
- **Dependencies/references:** References `crypt(3)` for hash interpretation; tools `chage(1)`, `passwd(1)`, `login(1)`, `su(1)`, `pwconv(8)`, `pwunconv(8)`, `sulogin(8)`; files `/etc/passwd`, `/etc/shadow`.
- **Integration role:** Core localized reference for account aging/expiry policy semantics within the `shadow` toolchain documentation.
- **Risks/limitations:**
  - Hash-format description (`13–24` chars, specific alphabet) is legacy and not representative of modern modular hashes.
  - Old translation may omit newer fields/behaviors and current distro defaults.
- **Study notes:** Validate against current `shadow-utils` manpages and `login.defs` defaults when implementing or auditing password policy.

