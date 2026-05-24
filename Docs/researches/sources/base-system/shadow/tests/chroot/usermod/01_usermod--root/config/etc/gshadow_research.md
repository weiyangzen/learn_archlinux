# Research: sources/base-system/shadow/tests/chroot/usermod/01_usermod--root/config/etc/gshadow

Source group: `group-004778-7676963e7e63`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/chroot/usermod/01_usermod--root/config/etc/group`
- **Purpose**: Baseline `/etc/group` fixture for a chrooted `usermod --root` test; defines group namespace and GID mappings before mutation.
- **Important symbols/config**: Standard `name:x:GID:members` format. Includes core system groups (`root`, `daemon`, `tty`, etc.), admin-related groups (`sudo`, `staff`), and service groups (`www-data`, `Debian-exim`).
- **Dependencies**: Must stay consistent with `passwd` primary GIDs and with `gshadow` group names.
- **Integration role**: Acts as authoritative group DB input for shadow tools under test; `usermod` behavior (e.g., supplementary group edits) depends on these entries existing and matching.
- **Risks**: Any name/GID mismatch versus `passwd`/`gshadow` can cause test failures unrelated to `usermod` logic. Empty member lists reduce coverage of member-list rewrite behavior.
- **Study notes**: `nogroup` uses `65534`; many Debian-style legacy groups are present, indicating distro-like realism rather than minimal synthetic data.

### `sources/base-system/shadow/tests/chroot/usermod/01_usermod--root/config/etc/gshadow`
- **Purpose**: Secure group metadata fixture paired with `/etc/group` for the same chroot test.
- **Important symbols/config**: `name:passwd:admins:members` format. Most entries use `*` (locked/no group password). `crontab` and `Debian-exim` use `x`.
- **Dependencies**: Group name set should mirror `/etc/group` exactly for shadow suite consistency.
- **Integration role**: Ensures shadow-aware tools that consult `gshadow` can run in chroot without missing-file or missing-entry edge cases.
- **Risks**: Divergence from `/etc/group` would surface as synchronization or parser/update errors. Mixed `*`/`x` values may be deliberate and should not be normalized casually.
- **Study notes**: No explicit admins/members set in `gshadow`; fixture is focused on structural validity, not delegated group administration paths.

### `sources/base-system/shadow/tests/chroot/usermod/01_usermod--root/config/etc/passwd`
- **Purpose**: Baseline account database for the chroot test environment.
- **Important symbols/config**: `name:x:UID:GID:gecos:home:shell`. Includes `root` and typical system/service users (`daemon`, `www-data`, `Debian-exim`, `nobody`), mostly non-login shells (`/bin/sh`, `/bin/false`).
- **Dependencies**: Primary GIDs must exist in `/etc/group`; usernames must align with `/etc/shadow`.
- **Integration role**: Primary target for `usermod` operations (UID/GID/home/shell/comment updates) when `--root` is applied.
- **Risks**: Missing users commonly referenced by tests would make failures ambiguous. If shell/home defaults are changed, expected-output assertions may break.
- **Study notes**: Dataset is intentionally service-account heavy; useful for validating non-interactive account handling rather than human-user workflows.

### `sources/base-system/shadow/tests/chroot/usermod/01_usermod--root/config/etc/shadow`
- **Purpose**: Password-aging and credential state fixture paired with `passwd`.
- **Important symbols/config**: `name:passwd:lastchg:min:max:warn:inactive:expire:reserved`.  
  - `root` has a real hash (`$1$...` indicates MD5-crypt format).  
  - Most system accounts use `*` (disabled login).  
  - `Debian-exim` uses `!` (locked).
- **Dependencies**: Username set must match `/etc/passwd`; tool behavior may depend on lock/hash markers and aging fields.
- **Integration role**: Enables `usermod` tests that touch shadow attributes under chroot while preserving realistic account states.
- **Risks**: Inconsistent lock markers (`*` vs `!`) can alter auth/lock semantics; changing day counters (`12977`, `12991`) may affect date-sensitive assertions.
- **Study notes**: Aging policy is uniform (`0:99999:7`) across entries, suggesting fixture prioritizes deterministic parsing/update paths over policy diversity.

