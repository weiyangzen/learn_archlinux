# Research: sources/base-system/shadow/tests/usertools/useradd/11_useradd_usage-d_invalid2/config/etc/gshadow

Source group: `group-007738-955dde7031b8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/useradd/11_useradd_usage-d_invalid2/config/etc/group`
- **Purpose**: Baseline group database fixture for a `useradd` test case (`usage -d invalid2`), giving deterministic existing groups/GIDs.
- **Important symbols/config**: Standard Debian-like system groups (`root`, `daemon`, `users`, `nogroup`) plus service groups (`www-data`, `crontab`, `Debian-exim`). GIDs include low system IDs and `65534` (`nogroup`).
- **Dependencies**: Must stay consistent with `gshadow` group names and with `passwd` primary GIDs.
- **Integration role**: `useradd` reads this to validate/resolve group context while testing invalid `-d` usage behavior.
- **Risks**: Any mismatch with `gshadow`/`passwd` can fail tests for the wrong reason (account DB integrity vs `-d` argument handling).
- **Study notes**: No member lists are populated; this keeps focus on structural validity, not supplemental group membership behavior.

### `sources/base-system/shadow/tests/usertools/useradd/11_useradd_usage-d_invalid2/config/etc/gshadow`
- **Purpose**: Shadowed group-password companion fixture for `group`.
- **Important symbols/config**: Most entries use `*` (locked/no usable group password); `crontab` and `Debian-exim` use `x`. Empty admin/member fields throughout.
- **Dependencies**: 1:1 group-name alignment with `group` is required by shadow tools.
- **Integration role**: Ensures group-shadow parsing succeeds during `useradd` test setup/runtime.
- **Risks**: Divergent entries from `group` would create parsing/synchronization failures unrelated to tested `-d` invalid usage.
- **Study notes**: Presence of mixed password markers (`*`, `x`) may intentionally mirror real distro data and exercise tolerant parsing.

### `sources/base-system/shadow/tests/usertools/useradd/11_useradd_usage-d_invalid2/config/etc/passwd`
- **Purpose**: Baseline passwd fixture defining existing users, UIDs/GIDs, homes, and shells.
- **Important symbols/config**: Core system accounts plus service users (`www-data`, `Debian-exim`), `nobody` at `65534`, and varied shells (`/bin/sh`, `/bin/false`, `/bin/sync`).
- **Dependencies**: Primary GIDs must exist in `group`; usernames must align with `shadow`.
- **Integration role**: Provides pre-existing account namespace so `useradd` behavior for invalid `-d` is tested against realistic occupancy.
- **Risks**: UID/GID/name drift vs `shadow` or `group` can trigger account DB consistency errors that mask target CLI-usage checks.
- **Study notes**: Home directories are mostly service defaults; useful when reasoning about how invalid `-d` interacts with existing account conventions.

### `sources/base-system/shadow/tests/usertools/useradd/11_useradd_usage-d_invalid2/config/etc/shadow`
- **Purpose**: Password-aging/auth fixture paired with `passwd`.
- **Important symbols/config**: `root` has a hash; most system users have `*` (disabled login); `Debian-exim` has `!` (locked). Aging fields mostly `12977/12991:0:99999:7`.
- **Dependencies**: Username parity with `passwd` is mandatory.
- **Integration role**: Lets `useradd` run in a full shadow-enabled environment while the test focuses on invalid `-d` handling.
- **Risks**: Missing/extra users vs `passwd` cause lookup/consistency failures that can invalidate test intent.
- **Study notes**: Aging values appear static fixture-era data; likely irrelevant to this specific usage test but needed for complete NSS/shadow file realism.

