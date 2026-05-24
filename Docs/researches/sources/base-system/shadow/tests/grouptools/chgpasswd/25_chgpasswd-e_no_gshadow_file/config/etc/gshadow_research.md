# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/25_chgpasswd-e_no_gshadow_file/config/etc/gshadow

Source group: `group-005726-f89fab9f80f4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/grouptools/chgpasswd/25_chgpasswd-e_no_gshadow_file/config/etc/group`
- **Purpose:** Test fixture for group database input used by `chgpasswd` test case `25_chgpasswd-e_no_gshadow_file`.
- **Important symbols/config:**
  - Standard `/etc/group` fields: `name:passwd:GID:members`.
  - Most groups use placeholder `x`, but `lp` uses `foo` and `nogroup` uses `bar` (non-`x` explicit group-password fields, likely intentional test data).
  - Includes low/system GIDs plus higher IDs (`users:100`, `crontab:101`, `Debian-exim:102`).
- **Dependencies:** Must stay consistent with companion `passwd`/`gshadow` fixtures for shared names/GIDs.
- **Integration role:** Baseline group state consumed by shadow test harness before/after `chgpasswd` operations.
- **Risks:** Name/GID drift versus `passwd` or `gshadow`, or accidental normalization of `foo`/`bar`, can invalidate what behavior this case is trying to isolate.
- **Study notes:** The unusual password-field values are key markers; track whether test assertions depend on preserving or transforming them.

### `sources/base-system/shadow/tests/grouptools/chgpasswd/25_chgpasswd-e_no_gshadow_file/config/etc/gshadow`
- **Purpose:** Secure group database fixture paired with `/etc/group`.
- **Important symbols/config:**
  - `/etc/gshadow` format: `name:passwd:admins:members`.
  - Most entries use `*` (locked/no usable password).
  - `crontab` and `Debian-exim` use `x` instead of `*`, making them notable outliers.
  - Admin/member lists are empty throughout (`::`).
- **Dependencies:** Entry names should mirror `/etc/group`; test logic may create/remove this file despite the case name indicating “no gshadow file.”
- **Integration role:** Provides pre-state for tools that update both group and gshadow metadata.
- **Risks:** If this file is unexpectedly present/absent at runtime, test semantics change; `x` vs `*` differences may affect expected encrypted-password handling.
- **Study notes:** Confirm in surrounding test script whether this fixture is deleted to simulate “no gshadow” before invoking `chgpasswd -e`.

### `sources/base-system/shadow/tests/grouptools/chgpasswd/25_chgpasswd-e_no_gshadow_file/config/etc/passwd`
- **Purpose:** User account fixture supplying user-to-primary-group mappings during group-password tests.
- **Important symbols/config:**
  - Standard `/etc/passwd` format with service/system accounts.
  - UIDs/GIDs align with typical Debian-style system accounts (`www-data`, `backup`, `Debian-exim`, etc.).
  - `nobody` and `Debian-exim` included as edge-style service identities (`/nonexistent`, `/bin/false`).
- **Dependencies:** GIDs should correspond to entries in `/etc/group`; account names also appear in `/etc/shadow`.
- **Integration role:** Ensures group-related operations run in a realistic NSS-like account context.
- **Risks:** Broken UID/GID coherence can cause misleading failures unrelated to `chgpasswd` behavior.
- **Study notes:** This file appears mostly control data; no obvious per-user group membership lists are set in `/etc/group` members field.

### `sources/base-system/shadow/tests/grouptools/chgpasswd/25_chgpasswd-e_no_gshadow_file/config/etc/shadow`
- **Purpose:** Password-aging/authentication fixture for accounts referenced in `/etc/passwd`.
- **Important symbols/config:**
  - Standard `/etc/shadow` fields: `name:hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - `root` has an MD5-style hash (`$1$...`), most system users are locked with `*`, `Debian-exim` uses `!`.
  - Aging values are mostly uniform (`0:99999:7`) across system users.
- **Dependencies:** Must match account names from `/etc/passwd`.
- **Integration role:** Primarily environmental realism for shadow suite; not directly group-password storage, but needed by tooling expecting complete account databases.
- **Risks:** Real-looking hash material in fixtures can be misinterpreted as sensitive; inconsistent lock markers (`*` vs `!`) may affect auth-path assumptions in adjacent tests.
- **Study notes:** For this group test, `/etc/shadow` is likely incidental context, but still important for deterministic account-tool behavior.

