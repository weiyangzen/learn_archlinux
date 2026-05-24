# Research: sources/base-system/shadow/tests/usertools/usermod/10_usermod_usage/config/etc/gshadow

Source group: `group-008050-14bbd1eebb4a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/usertools/usermod/10_usermod_usage/config/etc/group`
- **Purpose**: Static `/etc/group` fixture for `usermod` usage tests; defines baseline group namespace and GIDs.
- **Important symbols/config**:
  - Format: `name:passwd_placeholder:gid:members`.
  - Core system groups (`root`=0, `daemon`=1, etc.) plus Debian-style service groups (`www-data`, `Debian-exim`).
  - `users:x:100:` gives a non-system baseline group.
  - `nogroup:x:65534:` covers overflow/anonymous mapping behavior.
- **Dependencies**:
  - Must align with `passwd` primary GIDs and with `gshadow` group-name entries.
- **Integration role**:
  - Input dataset for group-related `usermod` operations (primary/supplementary group changes).
- **Risks**:
  - Distro-specific IDs can make assumptions brittle if tests are reused outside this fixture context.
  - Empty member lists may hide edge cases for member mutation logic.
- **Study notes**:
  - Verify every username’s primary GID in `passwd` resolves to an existing group here.

## `sources/base-system/shadow/tests/usertools/usermod/10_usermod_usage/config/etc/gshadow`
- **Purpose**: Secure group metadata fixture paired to `/etc/group`.
- **Important symbols/config**:
  - Format: `group:password:admins:members`.
  - Most groups locked with `*`; `crontab` and `Debian-exim` use `x` (delegated/placeholder style).
- **Dependencies**:
  - One-to-one name correspondence with `/etc/group` is required for consistency.
- **Integration role**:
  - Lets tests exercise code paths that read/update both group databases, not just plain `/etc/group`.
- **Risks**:
  - If group names diverge from `/etc/group`, behavior can be undefined or test-failing in non-obvious ways.
- **Study notes**:
  - Pay attention to semantics differences of `*`, `x`, and `!`-style lock markers across tools.

## `sources/base-system/shadow/tests/usertools/usermod/10_usermod_usage/config/etc/passwd`
- **Purpose**: Baseline `/etc/passwd` fixture for account attributes touched by `usermod`.
- **Important symbols/config**:
  - Format: `user:passwd_placeholder:uid:gid:gecos:home:shell`.
  - Includes privileged/system/service users (`root`, `daemon`, `www-data`, `Debian-exim`) and `nobody` (65534).
  - Shell diversity (`/bin/bash`, `/bin/sh`, `/bin/false`) supports shell-change and validity scenarios.
- **Dependencies**:
  - Primary GIDs must exist in `/etc/group`; usernames should map to `/etc/shadow`.
- **Integration role**:
  - Main source for user identity fields modified by `usermod` (login, UID/GID, home, shell, gecos).
- **Risks**:
  - Missing regular human user accounts may limit coverage for non-system defaults.
- **Study notes**:
  - Cross-check UID/GID uniqueness and service-account conventions expected by test assertions.

## `sources/base-system/shadow/tests/usertools/usermod/10_usermod_usage/config/etc/shadow`
- **Purpose**: Password-aging/authentication fixture paired with `/etc/passwd`.
- **Important symbols/config**:
  - Format: `user:hash_or_lock:lastchg:min:max:warn:inactive:expire:reserved`.
  - `root` has an MD5-style hash (`$1$...`); many accounts use `*` (login disabled), `Debian-exim` uses `!` (locked).
  - Aging fields mostly `0:99999:7`, giving stable, permissive defaults for tests.
- **Dependencies**:
  - Username parity with `/etc/passwd` is required.
- **Integration role**:
  - Supports `usermod` scenarios that affect shadow-side data (password lock/unlock, aging metadata).
- **Risks**:
  - Embedded real-looking root hash can be risky if copied outside isolated tests.
  - Legacy hash format may not reflect modern defaults, potentially skewing expectation portability.
- **Study notes**:
  - Distinguish `*` vs `!` account states when interpreting authentication/lock behavior in test outcomes.

