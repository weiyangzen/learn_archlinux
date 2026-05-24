# Research: sources/base-system/shadow/tests/log/faillog/54_faillog-t-r_exclusive/config/etc/gshadow

Source group: `group-006502-7097da8f0ccd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/log/faillog/54_faillog-t-r_exclusive/config/etc/group`
- **Purpose**: Static `/etc/group` fixture for a `shadow` test scenario (`faillog` case), providing deterministic GID namespace and group-name resolution.
- **Important symbols/config**:
  - Format: `group_name:passwd_placeholder:GID:member_list`.
  - Uses `x` in password field (expects shadowed group secrets in `gshadow`).
  - Includes system groups (`root`=0, `daemon`=1, …), regular boundary-like entries (`users`=100), and high-ID fallback (`nogroup`=65534).
  - Additional distro-specific groups (`crontab`=101, `Debian-exim`=102).
- **Dependencies**:
  - Paired with `/etc/gshadow` for secure group password/admin metadata.
  - Consumed by libc NSS/group lookups and any `shadow` tooling that resolves primary/supplementary groups.
- **Integration role**:
  - Defines a stable group universe for account records in `/etc/passwd`; helps keep test behavior repeatable when tools map UID↔name/GID↔name.
- **Risks**:
  - Empty member lists everywhere may hide bugs in supplementary-group handling.
  - If test logic assumes modern distro group set, this older/minimal list may miss edge cases.
- **Study notes**:
  - Good fixture for UID/GID-range tests because IDs span low system IDs through `65534`.

### `sources/base-system/shadow/tests/log/faillog/54_faillog-t-r_exclusive/config/etc/gshadow`
- **Purpose**: Companion secure group database fixture for the same test.
- **Important symbols/config**:
  - Format: `group_name:encrypted_or_status:admins:members`.
  - Most groups use `*` (group password login disabled).
  - `crontab` and `Debian-exim` use `x` as placeholder instead of `*`, likely to exercise parsing/compat behavior.
  - No admins/members populated.
- **Dependencies**:
  - Must stay name-aligned with `/etc/group`; group tools may validate cross-file consistency.
- **Integration role**:
  - Provides authoritative group-secret policy while `/etc/group` provides public mapping.
- **Risks**:
  - Mixed markers (`*` vs `x`) could trigger parser-path differences; useful for tests but fragile if assumptions are undocumented.
- **Study notes**:
  - Presence of both markers suggests this fixture is intentionally not purely “locked” and may probe legacy handling.

### `sources/base-system/shadow/tests/log/faillog/54_faillog-t-r_exclusive/config/etc/passwd`
- **Purpose**: Canonical account list fixture used by `faillog` tests to map usernames, UIDs, primary GIDs, homes, and shells.
- **Important symbols/config**:
  - Format: `user:passwd_placeholder:UID:GID:GECOS:home:shell`.
  - `x` in password field delegates real password state to `/etc/shadow`.
  - Contains root + common system/service users; includes `nobody` (UID/GID 65534) and `Debian-exim` (102, shell `/bin/false`).
  - UID spread is mostly low system IDs plus boundary-like 65534.
- **Dependencies**:
  - Cross-references `/etc/group` via GID and `/etc/shadow` via username.
  - Consumed by NSS, login/account tools, and likely `faillog` user enumeration paths.
- **Integration role**:
  - Defines which accounts exist for the test and likely which UID ranges are in/out for `-t/-r` behavior.
- **Risks**:
  - Sparse user set may not cover modern high-UID regular-user cases.
  - Many service accounts with `/bin/sh` (historical style) may differ from hardened defaults on current systems.
- **Study notes**:
  - Useful for range/exclusion testing due to mix of contiguous low IDs and explicit high-ID sentinel (`65534`).

### `sources/base-system/shadow/tests/log/faillog/54_faillog-t-r_exclusive/config/etc/shadow`
- **Purpose**: Secure password-aging/auth-state fixture paired with `/etc/passwd` for the test case.
- **Important symbols/config**:
  - Format: `user:hash_or_status:lastchg:min:max:warn:inactive:expire:reserved`.
  - `root` has a real hash (`$1$...` MD5-crypt style), others mostly `*` (locked/no password), `Debian-exim` uses `!` (locked).
  - Aging fields mostly `min=0`, `max=99999`, `warn=7`; `lastchg` around `12977`/`12991`.
- **Dependencies**:
  - Username alignment with `/etc/passwd` is required; authentication/account-aging tools depend on these semantics.
- **Integration role**:
  - Enables deterministic auth-state handling while `faillog` logic operates over account identities/ranges.
- **Risks**:
  - MD5-crypt hash format is legacy and weak by modern standards (fine for fixture, risky if reused outside tests).
  - Different lock markers (`*` vs `!`) can change behavior across utilities; intentional but easy to misinterpret.
- **Study notes**:
  - This file appears designed to exercise multiple account states: active-hash (`root`), disabled (`*`), and explicitly locked (`!`).

