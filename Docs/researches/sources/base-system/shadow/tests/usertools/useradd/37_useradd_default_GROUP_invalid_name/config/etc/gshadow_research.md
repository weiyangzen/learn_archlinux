# Research: sources/base-system/shadow/tests/usertools/useradd/37_useradd_default_GROUP_invalid_name/config/etc/gshadow

Source group: `group-007842-36494f41d2ee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/37_useradd_default_GROUP_invalid_name/config/etc/group`

- **Purpose:** Baseline `/etc/group` fixture for a `useradd` test case focused on invalid `GROUP` default handling.
- **Important symbols/configuration:** Standard `name:x:GID:members` records; key groups include `root` (GID 0), `users` (GID 100), `nogroup` (65534), and service/system groups (`daemon`, `www-data`, `Debian-exim`).
- **Dependencies:** Parsed by shadow-utils group resolution logic (`getgr*` behavior via libc/NSS in test environment) and expected to align with `/etc/gshadow`.
- **Integration role:** Defines valid group namespace against which an invalid default group name should fail or trigger fallback behavior in `useradd`.
- **Risks:** Any accidental typo or GID mismatch here can change failure mode (e.g., “invalid name” vs “group not found” semantics), making the test assert the wrong behavior.
- **Study notes:** No user member lists are populated; this keeps focus on group existence/lookup rather than membership side effects.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/37_useradd_default_GROUP_invalid_name/config/etc/gshadow`

- **Purpose:** Companion secure group database for the same test fixture.
- **Important symbols/configuration:** `name:passwd:admins:members` format; most entries use `*` (locked/no usable group password), while `crontab` and `Debian-exim` use `x`.
- **Dependencies:** Must stay name-synchronized with `/etc/group`; shadow-utils consistency checks (`grpck`-style expectations) rely on this.
- **Integration role:** Ensures the test runs in a realistic shadow-enabled environment where group metadata exists in both public and secure stores.
- **Risks:** Divergence from `/etc/group` can cause precondition failures unrelated to `useradd` default `GROUP` validation.
- **Study notes:** Empty admin/member fields across entries reduce confounders from privileged group administration behavior.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/37_useradd_default_GROUP_invalid_name/config/etc/passwd`

- **Purpose:** Baseline account database used while exercising `useradd` behavior.
- **Important symbols/configuration:** Canonical system accounts plus `nobody`; fields are `name:x:UID:GID:gecos:home:shell`. `Debian-exim` has `/bin/false`.
- **Dependencies:** Coupled with `/etc/shadow` for password state and with `/etc/group` via primary GIDs.
- **Integration role:** Provides a stable UID/GID namespace so the test isolates handling of an invalid default group name instead of account-collision paths.
- **Risks:** If primary GIDs here stop matching defined groups, useradd behavior may fail earlier due to DB inconsistency.
- **Study notes:** No regular human user entries; this indicates fixture is system-account-centric to minimize unrelated policy interactions.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/37_useradd_default_GROUP_invalid_name/config/etc/shadow`

- **Purpose:** Secure password-aging fixture aligned to the provided `/etc/passwd`.
- **Important symbols/configuration:** `name:hash:lastchg:min:max:warn:inactive:expire:reserved`; most system accounts use `*`, `Debian-exim` uses `!`, root has an actual hash.
- **Dependencies:** One-to-one name mapping with `/etc/passwd`; consumed by shadow-utils authentication/account aging logic.
- **Integration role:** Keeps the environment shadow-consistent so `useradd` test outcomes are attributable to group-default validation, not auth DB corruption.
- **Risks:** If entries are missing or out of sync with `/etc/passwd`, test failures may shift to account DB integrity errors.
- **Study notes:** Uniform aging values (`0:99999:7`) across most entries suggest fixture intent is structural validity, not password policy edge-case testing.

