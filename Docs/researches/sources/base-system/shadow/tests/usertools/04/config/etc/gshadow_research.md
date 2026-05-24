# Research: sources/base-system/shadow/tests/usertools/04/config/etc/gshadow

Source group: `group-007324-d3175156d223`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/base-system/shadow/tests/usertools/04/config/etc/group](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/04/config/etc/group)

- **Purpose**: Test fixture for `/etc/group` in `shadow` usertools test scenario `04`; provides a deterministic set of system groups and GIDs.
- **Important symbols/configuration**: Standard `name:passwd:GID:members` format; almost all entries use `x` in password field (expecting group secret in `gshadow`); includes canonical low-number system groups plus `users:100`, `crontab:101`, `Debian-exim:102`, and `nogroup:65534`.
- **Dependencies**: Must align with `passwd` primary GIDs and `gshadow` group names for consistent NSS/group parsing behavior.
- **Integration role**: Acts as the group database input when tests run tools that resolve group IDs/names or verify account/group consistency.
- **Risks**: If consumed outside isolated tests, static legacy distro-like IDs may collide with host assumptions; mismatch with companion files can cause false negatives in parser/account tests.
- **Study notes**: Pay attention to sentinel IDs (`0`, `100`, `65534`) and to groups that exist without listed members (common for system groups).

### [sources/base-system/shadow/tests/usertools/04/config/etc/gshadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/04/config/etc/gshadow)

- **Purpose**: Companion secure group database fixture for `/etc/group`.
- **Important symbols/configuration**: `group:passwd:admins:members` format; most passwords are `*` (locked/no group password), while `crontab` and `Debian-exim` use `x`; admin/member lists are empty throughout.
- **Dependencies**: Name-level correspondence with `/etc/group` is required by tooling that expects split group metadata across both files.
- **Integration role**: Lets tests exercise group password/locking semantics and parser handling of empty admin/member fields.
- **Risks**: Non-uniform password markers (`*` vs `x`) may be intentional edge coverage; changing them can silently alter expected behavior.
- **Study notes**: Verify whether test `04` asserts exact token values in field 2, not just parseability.

### [sources/base-system/shadow/tests/usertools/04/config/etc/passwd](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/04/config/etc/passwd)

- **Purpose**: Fixture for account identity data (`/etc/passwd`) used by user/group management tests.
- **Important symbols/configuration**: `name:passwd:UID:GID:GECOS:home:shell`; `passwd` field is `x` for all entries (shadow-backed). Contains mostly system accounts, `root` with `/bin/bash`, many service users with `/bin/sh`, and `Debian-exim` with `/bin/false`; includes `nobody:65534`.
- **Dependencies**: Primary GIDs should map to `/etc/group`; account names should map to `/etc/shadow` for password/aging state.
- **Integration role**: Input for UID/GID lookup, shell validation, and account enumeration in usertools tests.
- **Risks**: Sparse user set and distro-specific service accounts can limit portability of assertions; accidental divergence from `shadow` file names breaks auth-related checks.
- **Study notes**: Note the explicit non-login shell (`/bin/false`) and mostly non-interactive service accounts, suggesting tests target system-user behavior.

### [sources/base-system/shadow/tests/usertools/04/config/etc/shadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/04/config/etc/shadow)

- **Purpose**: Secure password/aging fixture (`/etc/shadow`) paired with the `passwd` dataset.
- **Important symbols/configuration**: `name:hash:lastchg:min:max:warn:inactive:expire:reserved`; `root` has a real hash (`$1$...`, MD5-crypt style), most others are `*` (locked), `Debian-exim` is `!` (disabled). Aging values are mostly `12977/12991`, `min=0`, `max=99999`, `warn=7`.
- **Dependencies**: Username alignment with `/etc/passwd` is critical; auth tools/readers depend on marker semantics (`*`, `!`, hashed value).
- **Integration role**: Enables tests of password-state interpretation (valid hash vs locked vs disabled) and shadow aging-field parsing.
- **Risks**: Uses legacy hash style and fixed historical day counts; if tests compare against current-time logic, date interpretation can be brittle.
- **Study notes**: Distinguish lock markers carefully: `*` often “no login via password,” `!` explicit disabled state; tests may rely on that distinction.

