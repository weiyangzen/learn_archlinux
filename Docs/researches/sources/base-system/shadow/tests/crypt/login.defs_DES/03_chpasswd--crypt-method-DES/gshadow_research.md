# Research: sources/base-system/shadow/tests/crypt/login.defs_DES/03_chpasswd--crypt-method-DES/gshadow

Source group: `group-005132-8fb7330941da`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `group` (03_chpasswd--crypt-method-DES/group)
- **Purpose:** Fixture for `/etc/group` during a `shadow` crypt test scenario (`chpasswd` + `login.defs` DES setting).
- **Important symbols/config:**
  - Standard Debian-style system groups (`root`, `daemon`, `sudo`, `www-data`, etc.) with fixed GIDs.
  - Password field is `x`, indicating group secrets are expected in `gshadow`.
- **Dependencies:** Must stay name/GID-consistent with `passwd` primary GIDs and `gshadow` group names.
- **Integration role:** Provides baseline group database for test execution in an isolated fixture root.
- **Risks:** Drift between this file and `passwd`/`gshadow` (missing group names, changed GIDs) can cause false test failures unrelated to crypt method behavior.
- **Study notes:** Mostly static account topology; no user membership lists are populated.

### `gshadow` (03_chpasswd--crypt-method-DES/gshadow)
- **Purpose:** Fixture for `/etc/gshadow`, complementing `group` in the same crypt-method test.
- **Important symbols/config:**
  - Most entries use `*` (locked/no usable group password).
  - `crontab` and `Debian-exim` use `x` in password slot (special marker value in this fixture).
  - Admin/member fields are empty (`::`).
- **Dependencies:** Group names must match `group` exactly for parser consistency.
- **Integration role:** Supplies secure-group metadata expected by shadow tools even when group passwords are not central to the test.
- **Risks:** Unclear marker semantics (`*` vs `x`) can be misread if test logic assumes one canonical lock value.
- **Study notes:** File appears intentionally minimal; likely present to satisfy full NSS/shadow environment requirements.

### `passwd` (03_chpasswd--crypt-method-DES/passwd)
- **Purpose:** Fixture for `/etc/passwd` user database in the DES `chpasswd` test setup.
- **Important symbols/config:**
  - Password column is `x` for all listed users, delegating hashes to `shadow`.
  - Includes standard system users plus `Debian-exim`.
  - Shell choices include `/bin/sh`, `/bin/bash`, `/bin/false`, and `/bin/sync`.
- **Dependencies:** Username and UID/GID mappings must align with `shadow` and `group`.
- **Integration role:** Provides account identity metadata (UID/GID/home/shell) while password material is tested via `shadow`.
- **Risks:** Missing accounts referenced in `shadow` or GID mismatches can break test harness behavior before crypt assertions run.
- **Study notes:** Notably lacks many groups as users (expected); this is normal for Debian-like base fixtures.

### `shadow` (03_chpasswd--crypt-method-DES/shadow)
- **Purpose:** Core password-aging and hash fixture for the DES crypt-method test.
- **Important symbols/config:**
  - `root` has an existing MD5-style hash (`$1$...`) at fixture start.
  - Most service accounts are locked (`*` or `!`).
  - `nobody` uses templated tokens: `@PASS_DES test@` and `@TODAY@`, indicating runtime substitution by the test framework.
  - Aging fields commonly set to `0:99999:7`.
- **Dependencies:** Must align with `passwd` usernames; token replacement logic must be provided by surrounding test scripts.
- **Integration role:** Primary assertion surface for `chpasswd` behavior under DES policy (hash format and date updates likely validated here).
- **Risks:** If token expansion fails, parser/runtime errors or misleading failures occur; mixed initial hash algorithms (MD5 root vs DES placeholder) can confuse interpretation if not scoped to target account.
- **Study notes:** This file carries the dynamic test intent; placeholders identify the account/value expected to change during execution.

