# Research: sources/base-system/shadow/tests/chage/11_chsh_usage_invalid_user/config/etc/gshadow

Source group: `group-004579-9eea488dbdbb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/chage/11_chsh_usage_invalid_user/config/etc/group`
- **Purpose:** Group database fixture for the test environment; provides deterministic GID/name mapping used when account lookups are performed.
- **Important symbols/config:**
  - Standard system groups (`root`, `daemon`, `sudo`, `users`, `nogroup`, etc.).
  - Custom group `myuser:x:424242:` is present.
- **Dependencies:** Must align with `passwd` primary GIDs and with `gshadow` group names.
- **Integration role:** Supports NSS-style resolution during `chsh`/account validation paths; users in `passwd` with GID `424242` resolve to group name `myuser`.
- **Risks:** No `passwd` user named `myuser` exists (only `myuser1..7`), which is likely intentional for “invalid user” coverage but can confuse assumptions in tests that expect name parity.
- **Study notes:** This file mostly establishes identity context; behavior-critical edge cases are more concentrated in `passwd`/`shadow`.

## FILE: `sources/base-system/shadow/tests/chage/11_chsh_usage_invalid_user/config/etc/gshadow`
- **Purpose:** Secure group database counterpart to `group`; required for shadow-utils code paths that read group passwords/admin/member lists.
- **Important symbols/config:**
  - Most entries are locked (`*`) with empty admin/member lists.
  - `crontab`, `Debian-exim`, `myuser` use `x` placeholder.
- **Dependencies:** Name set should mirror `group`; consumers may check consistency between `group` and `gshadow`.
- **Integration role:** Prevents missing-file/format failures and keeps the fixture realistic for tools linked with libshadow behavior.
- **Risks:** Mixed `*` vs `x` password markers may trigger differing interpretations in strict parsers, though usually acceptable in tests.
- **Study notes:** No explicit members are listed; primary-group linkage comes from `passwd` GID fields, not from `gshadow` member lists.

## FILE: `sources/base-system/shadow/tests/chage/11_chsh_usage_invalid_user/config/etc/passwd`
- **Purpose:** Core user-account fixture defining usernames, UIDs/GIDs, homes, and login shells for test scenarios.
- **Important symbols/config:**
  - System/service users plus custom users `myuser1` … `myuser7`.
  - Custom users map to GID `424242` (group `myuser`) but have distinct UIDs `424242..424248`.
  - Shells vary between `/bin/bash`, `/bin/sh`, and `/bin/false` for service account.
- **Dependencies:** Username keys must match `shadow`; GIDs should exist in `group`.
- **Integration role:** Drives user-existence checks and per-user shell metadata that `chsh` validates/updates.
- **Risks:** Absence of a `passwd` entry named exactly `myuser` is a likely negative-test trigger; if a test accidentally targets `myuser`, lookup must fail by design.
- **Study notes:** Multiple near-identical users (`myuser1..7`) suggest shared fixture reuse across tests, not only invalid-user handling.

## FILE: `sources/base-system/shadow/tests/chage/11_chsh_usage_invalid_user/config/etc/shadow`
- **Purpose:** Password/aging fixture paired with `passwd`; supplies credential state and aging-policy fields.
- **Important symbols/config:**
  - System accounts mostly locked (`*`), `Debian-exim` disabled (`!`).
  - `myuser1..7` have populated hashes and intentionally varied aging fields:
    - `myuser2` uses non-default min/max/warn.
    - `myuser3..7` vary inactive/expire-related columns (`::0:`, `::1:`, `:0::`, `:1::`).
- **Dependencies:** Must have one entry per `passwd` username; field positions are consumed by shadow-utils parsers.
- **Integration role:** Enables consistent parsing of account state even if `chsh` is the primary command under test; shared fixture can support broader account-policy code paths.
- **Risks:** Dense aging-field permutations can introduce incidental coupling if tests assume default aging semantics.
- **Study notes:** For this specific invalid-user scenario, most aging variation is likely background data, but it is useful to verify parser robustness and prevent regression in shared setup.

