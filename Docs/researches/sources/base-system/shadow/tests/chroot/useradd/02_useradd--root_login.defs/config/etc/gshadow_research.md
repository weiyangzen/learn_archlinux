# Research: sources/base-system/shadow/tests/chroot/useradd/02_useradd--root_login.defs/config/etc/gshadow

Source group: `group-004750-516f0e1e143f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose**: Baseline group database fixture for the chrooted `useradd` test (`02_useradd--root_login.defs`), defining pre-existing groups before test actions.
- **Important symbols/config**:
  - Format: `group_name:x:GID:members`.
  - Includes core system groups (`root`, `daemon`, `bin`, etc.), admin/device groups (`sudo`, `audio`, `video`, `plugdev`), and service groups (`www-data`, `Debian-exim`).
  - Key IDs: `root`=`0`, regular shared `users`=`100`, `nogroup`=`65534`.
- **Dependencies**:
  - Must align with `passwd` primary GIDs and `gshadow` group names.
  - Consumed by libc/NSS in chroot when `useradd` resolves names/GIDs.
- **Integration role**:
  - Provides deterministic “existing group universe” so `useradd` behavior around default/explicit groups can be asserted reproducibly.
- **Risks**:
  - Hardcoded Debian-like group set may make tests distro-assumption-heavy.
  - Any mismatch with `passwd`/`gshadow` can cause test failures unrelated to target logic.
- **Study notes**:
  - Useful to compare with expected post-test state to detect unintended GID allocation or group creation.

### `config/etc/gshadow`
- **Purpose**: Secure group metadata counterpart for the same fixture; needed for tools expecting both `group` and `gshadow`.
- **Important symbols/config**:
  - Format: `group:passwd:admins:members`.
  - Most entries use `*` (locked/no usable group password).
  - `crontab` and `Debian-exim` use `x` placeholder, indicating shadowed/managed password semantics.
- **Dependencies**:
  - Name set should mirror `group` exactly.
  - Used by shadow utilities (`gpasswd`, potentially `useradd` group-update paths).
- **Integration role**:
  - Prevents errors in chroot test paths that validate or update secure group records.
- **Risks**:
  - Divergence from `group` entries can break account-management operations.
  - Mixed `*`/`x` conventions may hide parser-edge behavior if tests assume one style.
- **Study notes**:
  - Check whether this specific test mutates only `group` or both files; shadow suite often verifies synchronization.

### `config/etc/passwd`
- **Purpose**: Initial account database fixture inside chroot for `useradd` root/login.defs behavior testing.
- **Important symbols/config**:
  - Format: `user:x:UID:GID:GECOS:home:shell`.
  - Contains privileged/system/service accounts only; no normal interactive user except `root`.
  - `nobody` at `65534:65534`; `Debian-exim` has `/bin/false`.
- **Dependencies**:
  - Primary GIDs must exist in `group`.
  - Password field `x` expects hashes/locks in `shadow`.
- **Integration role**:
  - Defines starting UID/GID namespace and shell/home defaults that can influence `useradd` allocation and validation.
- **Risks**:
  - UID/GID floor assumptions are implicit; differing `login.defs` policies may alter expected new UID selection.
  - Missing accounts common on other distros is intentional but can reduce portability of expectations.
- **Study notes**:
  - For this test family, inspect `login.defs` fixture to understand how new user defaults are derived relative to this baseline.

### `config/etc/shadow`
- **Purpose**: Password-aging and hash fixture paired with `passwd`, enabling realistic auth metadata during test execution.
- **Important symbols/config**:
  - Format: `user:hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - `root` has an actual MD5-crypt hash (`$1$...`), others mostly locked with `*`; `Debian-exim` uses `!`.
  - Aging defaults commonly `0:99999:7`.
- **Dependencies**:
  - Usernames must match `passwd`.
  - Shadow semantics used by `useradd`/shadow library when creating or updating entries.
- **Integration role**:
  - Ensures account creation logic is tested in an environment with pre-existing shadow policy patterns.
- **Risks**:
  - Legacy MD5 hash for root is weak by modern standards (acceptable in fixture, risky if reused outside tests).
  - Stale `lastchg` day counts are fixed values; tests relying on current date could become brittle.
- **Study notes**:
  - Distinguish lock markers: `*` vs `!` may matter in downstream auth/account-state checks.

