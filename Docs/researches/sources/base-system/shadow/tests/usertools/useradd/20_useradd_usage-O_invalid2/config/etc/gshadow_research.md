# Research: sources/base-system/shadow/tests/usertools/useradd/20_useradd_usage-O_invalid2/config/etc/gshadow

Source group: `group-007774-91cc58843cec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose**: Static group database fixture for the `useradd` test case `20_useradd_usage-O_invalid2`; provides a realistic baseline of system and service groups.
- **Important symbols/config**: Standard `/etc/group` format `name:passwd:gid:members`. Includes core low GIDs (`root:0`, `daemon:1`, etc.), regular group (`users:100`), and high fallback group (`nogroup:65534`).
- **Dependencies**: Must stay consistent with `passwd` primary GIDs and with group names mirrored in `gshadow`.
- **Integration role**: `useradd` and NSS/group parsing code use this file to resolve group existence/GIDs during option parsing and account creation logic.
- **Risks**: Any mismatch with `gshadow` or `passwd` can turn a usage/option-validation test into a data-integrity failure, obscuring the intended assertion.
- **Study notes**: Presence of Debian-style service groups (`www-data`, `Debian-exim`) suggests fixture realism, not minimal synthetic data.

### `config/etc/gshadow`
- **Purpose**: Shadowed group credential/admin fixture paired with `group` for the same test scenario.
- **Important symbols/config**: `/etc/gshadow` format `name:passwd:admins:members`. Mostly `*` (locked/no group password), but `crontab` and `Debian-exim` use `x`, indicating delegation to group file semantics typical in historical setups.
- **Dependencies**: Entry names should align 1:1 with `/etc/group`; group-management utilities may require both files to parse cleanly.
- **Integration role**: Lets test environment exercise code paths expecting both visible and shadow group stores.
- **Risks**: Divergence from `group` (missing/extra names) can trigger group DB consistency errors unrelated to invalid `-O` usage handling.
- **Study notes**: Empty admin/member lists keep fixture focused on structural validity rather than membership behavior.

### `config/etc/passwd`
- **Purpose**: Account database fixture used as pre-existing user state for `useradd` behavior tests.
- **Important symbols/config**: `/etc/passwd` format `login:passwd:uid:gid:gecos:home:shell`. Includes only system/service users plus `nobody`; no normal interactive user baseline.
- **Dependencies**: Primary GIDs must exist in `group`; usernames should be represented in `shadow`.
- **Integration role**: `useradd` checks existing names/UID space/default shell/home conventions against this file.
- **Risks**: If UID/GID ranges or shells are altered, tests may unintentionally exercise policy defaults instead of usage-error handling.
- **Study notes**: Service-centric entries (`/bin/false` for `Debian-exim`, `/nonexistent` for `nobody`) help emulate hardened distro defaults.

### `config/etc/shadow`
- **Purpose**: Password-aging/authentication fixture paired with `passwd` for full account database realism.
- **Important symbols/config**: `/etc/shadow` format `login:hash:lastchg:min:max:warn:inactive:expire:reserved`. Most system users use `*` (login disabled); `Debian-exim` uses `!`; `root` has an actual hash and distinct `lastchg`.
- **Dependencies**: Username set should match `passwd`; tools that validate account integrity read both.
- **Integration role**: Supports `useradd` execution in environments where shadow-enabled account handling is expected.
- **Risks**: Username drift vs `passwd` can produce integrity/parsing failures before test reaches invalid-option assertion.
- **Study notes**: Aging fields are uniform (`0:99999:7`) for most entries, minimizing variability while preserving realistic structure.

