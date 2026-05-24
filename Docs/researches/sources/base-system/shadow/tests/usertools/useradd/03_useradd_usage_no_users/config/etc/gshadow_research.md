# Research: sources/base-system/shadow/tests/usertools/useradd/03_useradd_usage_no_users/config/etc/gshadow

Source group: `group-007706-78a37b9d7873`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/useradd/03_useradd_usage_no_users/config/etc/group`
- **Purpose:** Static `/etc/group` fixture for a `useradd` test scenario with only baseline/system groups (no per-user private groups).
- **Important symbols/config:** Classic 4-field group records `name:x:GID:members`; includes low system GIDs (`0..102`) plus `users:100` and `nogroup:65534`; member lists are empty throughout.
- **Dependencies:** Must stay consistent with companion `passwd`/`gshadow` fixtures (group names and GIDs referenced by user primary groups).
- **Integration role:** Supplies deterministic group namespace so `useradd` usage/output behavior can be validated without existing normal-user group noise.
- **Risks:** Any GID/name mismatch with `passwd` or `gshadow` can cause test failures unrelated to the behavior under test; distro-specific group set may reduce portability if reused elsewhere.
- **Study notes:** Presence of Debian-style service groups (`www-data`, `Debian-exim`) indicates Debian-like baseline assumptions in fixture design.

### `sources/base-system/shadow/tests/usertools/useradd/03_useradd_usage_no_users/config/etc/gshadow`
- **Purpose:** Secure-group companion fixture to `/etc/group` for the same test environment.
- **Important symbols/config:** 4-field `gshadow` records `group:passwd:admins:members`; most entries use `*` (locked/no group password), while `crontab` and `Debian-exim` use `x`; admin/member lists empty.
- **Dependencies:** Line-by-line group-name parity with `group` file is expected by shadow tooling.
- **Integration role:** Ensures `useradd` and linked libraries operate with both public and shadow group databases present, mirroring real systems.
- **Risks:** Divergence from `group` (missing/extra entries) can trigger parse/sync issues and mask true `useradd` behavior.
- **Study notes:** Mixed `*` vs `x` tokens are fixture details worth preserving unless test intent explicitly changes.

### `sources/base-system/shadow/tests/usertools/useradd/03_useradd_usage_no_users/config/etc/passwd`
- **Purpose:** `/etc/passwd` fixture representing a system with only root/service accounts and no regular human users.
- **Important symbols/config:** Standard 7-field records; system accounts mostly shell `/bin/sh`; `root` uses `/bin/bash`; `Debian-exim` uses `/bin/false`; includes `nobody:65534`.
- **Dependencies:** Username/GID linkage must match `group`; username presence must match `shadow`.
- **Integration role:** Establishes starting UID/GID landscape for `useradd` tests focused on behavior when no normal users already exist.
- **Risks:** If account set/order changes, expected UID-selection or usage-text side effects in tests may shift.
- **Study notes:** No obvious non-system UID range occupants (e.g., 1000+) reinforces “no users” scenario semantics.

### `sources/base-system/shadow/tests/usertools/useradd/03_useradd_usage_no_users/config/etc/shadow`
- **Purpose:** `/etc/shadow` fixture paired with `passwd`, providing password-aging and lock-state data.
- **Important symbols/config:** 9-field shadow records; most service accounts use `*` (login disabled), `Debian-exim` uses `!`; root has an MD5-style hash (`$1$...`) and aging values like `0:99999:7`.
- **Dependencies:** Username parity with `passwd` is mandatory for coherent auth/account database behavior.
- **Integration role:** Lets `useradd` tests run against realistic shadow-enabled account storage rather than passwd-only mode.
- **Risks:** Embedded hash/aging values are legacy-style and may be sensitive to policy assumptions in newer environments; mismatches with `passwd` break account resolution.
- **Study notes:** The fixture appears intentionally minimal for account-management tests, not authentication-hardening validation.

