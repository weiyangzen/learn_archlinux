# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/06_chpasswd_usage/config/etc/gshadow

Source group: `group-007579-25a4b9fa6f7c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/06_chpasswd_usage/config/etc/group`

- **Purpose**: Baseline `/etc/group` fixture for the `chpasswd-PAM/06_chpasswd_usage` test environment; defines canonical system groups and GIDs.
- **Important symbols/config**: Standard Debian-like group map (`root:0`, `sudo:27`, `users:100`, `nogroup:65534`) plus service groups (`www-data`, `Debian-exim`, `shadow`, `utmp`).
- **Dependencies**: Must align with `/etc/passwd` primary GIDs and `/etc/gshadow` group names; test tooling likely mounts/reads this file as part of NSS/PAM-backed account state.
- **Integration role**: Provides group namespace resolution when `chpasswd` runs in test context; ensures account metadata is complete enough for PAM/account checks.
- **Risks**: Any name/GID mismatch versus `passwd`/`gshadow` can cause false negatives unrelated to `chpasswd` logic; distro-specific IDs may reduce portability of fixture assumptions.
- **Study notes**: Most member lists are empty, indicating focus is account existence and IDs, not supplemental membership behavior.

## FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/06_chpasswd_usage/config/etc/gshadow`

- **Purpose**: Secure-group companion fixture to `/etc/group`; supplies locked/placeholder group-password fields for test completeness.
- **Important symbols/config**: Nearly all entries use `*` (no valid group password), while `crontab` and `Debian-exim` use `x`; no admins/members listed.
- **Dependencies**: Group names must match `/etc/group` exactly; PAM/group utilities may read both files in tandem.
- **Integration role**: Ensures group shadow database exists so test behavior reflects realistic shadow-utils expectations, not missing-file edge cases.
- **Risks**: Divergence from `/etc/group` (missing or extra entries) can break lookup semantics and mask the actual test target.
- **Study notes**: `*`/`x` choices here are mostly fixture metadata; this case appears not to test group password flows directly.

## FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/06_chpasswd_usage/config/etc/passwd`

- **Purpose**: Baseline `/etc/passwd` user database fixture for usage-path testing of `chpasswd` under PAM.
- **Important symbols/config**: System/service users only; shells mostly `/bin/sh`, with `root` on `/bin/bash`, and `Debian-exim` on `/bin/false`. UID/GID pairs are conventional (`root 0:0`, `nobody 65534:65534`).
- **Dependencies**: Primary GIDs must exist in `/etc/group`; user names must exist in `/etc/shadow` for password-aging/auth fields.
- **Integration role**: Supplies account identities that `chpasswd` may target/validate; also defines login shell/home metadata that PAM/account modules may inspect.
- **Risks**: Missing interactive non-root users may limit scenario coverage; rigid Debian-style user set may not represent other distro defaults.
- **Study notes**: Presence of many daemon accounts suggests fixture is meant to resemble a minimal real system image, not a synthetic tiny dataset.

## FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/06_chpasswd_usage/config/etc/shadow`

- **Purpose**: Password/aging fixture paired with `/etc/passwd`, enabling `chpasswd` to operate on real shadow entries.
- **Important symbols/config**:  
  - `root` has an MD5-crypt hash (`$1$...`), indicating legacy hash format.  
  - Most system accounts use `*` (locked/no login).  
  - `Debian-exim` uses `!` (explicitly disabled).  
  - Aging fields commonly `lastchg:12977`, `min:0`, `max:99999`, `warn:7`.
- **Dependencies**: One-to-one name mapping with `/etc/passwd`; PAM/`chpasswd` behavior depends on this file plus PAM config and crypt backend support.
- **Integration role**: Core state mutated/read by password-change tests; validates parsing and handling of locked vs hashed accounts.
- **Risks**: Legacy MD5 hash may trigger warnings or policy differences on modern systems (yescrypt/SHA512 defaults), potentially affecting reproducibility if host policy leaks into test.
- **Study notes**: Fixture emphasizes account-state diversity (`hash`, `*`, `!`) more than strong-security defaults, which is appropriate for behavioral coverage.

