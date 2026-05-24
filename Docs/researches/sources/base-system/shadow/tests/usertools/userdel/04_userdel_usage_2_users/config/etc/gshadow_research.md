# Research: sources/base-system/shadow/tests/usertools/userdel/04_userdel_usage_2_users/config/etc/gshadow

Source group: `group-007990-91b534dfdf72`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/userdel/04_userdel_usage_2_users/config/etc/group`
- **Purpose**: Baseline group database fixture for a `userdel` usage test environment.
- **Important symbols/configuration**: Standard `/etc/group` format `name:passwd:GID:members`; mostly system groups (`0..102`, `65534`), empty member lists, includes `users:x:100:` and service groups like `crontab`/`Debian-exim`.
- **Dependencies**: Must stay consistent with `/etc/gshadow` group names/GIDs and with primary GIDs referenced from `/etc/passwd`.
- **Integration role**: Provides deterministic starting group state that `userdel` and related shadow tools read/modify during test execution.
- **Risks**: Any name/GID drift vs `gshadow` or `passwd` can cause test failures unrelated to `userdel` logic; Debian-like group set may encode distro assumptions.
- **Study notes**: No explicit non-system user group memberships are preloaded, so membership effects in this test likely come from setup steps outside this file.

### FILE: `sources/base-system/shadow/tests/usertools/userdel/04_userdel_usage_2_users/config/etc/gshadow`
- **Purpose**: Shadowed group security fixture paired with `group`.
- **Important symbols/configuration**: `/etc/gshadow` format `name:passwd:admins:members`; most entries use `*` (no usable group password), while `crontab` and `Debian-exim` use `x`.
- **Dependencies**: Requires one-to-one name alignment with `/etc/group`; shadow tools expect both files to be structurally compatible.
- **Integration role**: Ensures group-shadow parsing and writes are exercised in a realistic environment when `userdel` updates membership data.
- **Risks**: Inconsistent group presence/order vs `/etc/group` can break account-management flows; semantics of `*`/`x` are easy to misread if test expectations assume login behavior.
- **Study notes**: Admin/member columns are empty across the board, minimizing side effects from supplementary group ownership logic.

### FILE: `sources/base-system/shadow/tests/usertools/userdel/04_userdel_usage_2_users/config/etc/passwd`
- **Purpose**: Baseline account database fixture for the test environment.
- **Important symbols/configuration**: `/etc/passwd` format `user:x:UID:GID:gecos:home:shell`; contains root and service/system accounts only, plus `nobody` and `Debian-exim`.
- **Dependencies**: Primary GIDs must exist in `/etc/group`; every account should have corresponding `/etc/shadow` entry.
- **Integration role**: Source of account records that `userdel` will enumerate/delete; provides controlled UID/GID namespace before test-specific user creation/deletion.
- **Risks**: Missing regular users in this snapshot means test users are likely created dynamically; if setup steps fail, `userdel` behavior under test may not be reached.
- **Study notes**: Shells (`/bin/sh`, `/bin/false`) and homes are service-oriented; this is a “minimal system accounts” fixture, not a live-user dataset.

### FILE: `sources/base-system/shadow/tests/usertools/userdel/04_userdel_usage_2_users/config/etc/shadow`
- **Purpose**: Password-aging/authentication shadow fixture corresponding to `passwd`.
- **Important symbols/configuration**: `/etc/shadow` format `user:hash:lastchg:min:max:warn:inactive:expire:reserved`; root has an MD5-style hash (`$1$...`), most others are `*` (non-login), `Debian-exim` is `!` (locked).
- **Dependencies**: Must maintain strict account-name parity with `/etc/passwd`; parsed by shadow library/tools during `userdel`.
- **Integration role**: Validates that deletion paths handle shadow entries correctly, not just `passwd` rows.
- **Risks**: Hash/token conventions (`$1$`, `*`, `!`) can vary in policy interpretation across environments; broken parity with `passwd` causes hard failures.
- **Study notes**: Aging fields are uniform (`0:99999:7`) for non-root accounts, reducing variability so tests can focus on account-removal mechanics.

