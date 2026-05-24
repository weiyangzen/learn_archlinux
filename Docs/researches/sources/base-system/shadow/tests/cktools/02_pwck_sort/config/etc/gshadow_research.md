# Research: sources/base-system/shadow/tests/cktools/02_pwck_sort/config/etc/gshadow

Source group: `group-004831-e3ab39c8c7ba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/cktools/02_pwck_sort/config/etc/group`
- **Purpose**: Test fixture for `/etc/group` used by `shadow` cktools case `02_pwck_sort`, likely to validate ordering and cross-file consistency behavior.
- **Important symbols/config**: Standard `name:passwd:GID:members` entries; notable cases include `users:x:100:foo` and `foo:x:1000:` plus high-ID system group `nogroup:x:65534:`.
- **Dependencies**: Must align with `gshadow` group names and with `passwd` primary GIDs (4th field in passwd).
- **Integration role**: Provides group database input for sort/check tooling, including mixed system/service/user groups and member mapping.
- **Risks/edge cases**: Ordering is not strictly numeric/name-sorted; if the test expects canonical sort, this file should trigger reorder diagnostics. Cross-file drift is possible if `gshadow` or `passwd` edits are not synchronized.
- **Study notes**: Verify how `pwck`/companion tools treat non-sorted group entries, duplicate/overlapping membership semantics, and whether member `foo` in `users` is validated against passwd presence.

### FILE: `sources/base-system/shadow/tests/cktools/02_pwck_sort/config/etc/gshadow`
- **Purpose**: Companion secure group database fixture for the same sort/check test.
- **Important symbols/config**: `name:passwd:admins:members` format; mostly locked entries (`*`), with `crontab:x::` and `Debian-exim:x::` as notable non-`*` password markers.
- **Dependencies**: Group names should mirror `/etc/group`; field semantics depend on group administration/password checks.
- **Integration role**: Enables consistency checks between group and gshadow (name parity, ordering parity, credential marker handling).
- **Risks/edge cases**: Differences in password marker conventions (`*`, `x`) may intentionally exercise parser/check logic; unsorted entries can expose sort validation rules.
- **Study notes**: Confirm whether the test asserts strict one-to-one name order with `/etc/group` or only membership/name consistency.

### FILE: `sources/base-system/shadow/tests/cktools/02_pwck_sort/config/etc/passwd`
- **Purpose**: `/etc/passwd` fixture intentionally arranged non-canonically for sort-related validation.
- **Important symbols/config**: `name:x:UID:GID:gecos:home:shell`; includes service/system accounts plus `foo:x:1000:1000:::/bin/false`. `sync` has UID `4` but GID `65534`, useful for cross-group validation.
- **Dependencies**: Must match `/etc/shadow` usernames; primary GIDs should exist in `/etc/group`.
- **Integration role**: Main account database input for `pwck`-style checks (format, ordering, referential integrity).
- **Risks/edge cases**: Entry order is visibly unsorted (`daemon`, `list`, `bin`, `root`, ...), likely deliberate to test sort detection/fix paths. Missing home/gecos values for some accounts may test permissive parsing.
- **Study notes**: Track expected canonical sort criterion (UID vs lexical username) in this test suite before interpreting failures.

### FILE: `sources/base-system/shadow/tests/cktools/02_pwck_sort/config/etc/shadow`
- **Purpose**: `/etc/shadow` fixture paired with passwd for account/password-aging checks in the same scenario.
- **Important symbols/config**: `name:hash:lastchg:min:max:warn:inactive:expire:reserved`; mostly `*` locked hashes, root has an MD5-style hash, `Debian-exim` and `foo` use `!` (disabled login).
- **Dependencies**: Username set/order should correspond to `/etc/passwd`; aging fields interact with pwck validation logic.
- **Integration role**: Supplies secure password metadata for integrity and sort consistency checks.
- **Risks/edge cases**: Mixed lock markers (`*` vs `!`) may intentionally probe tool behavior; ordering mirrors passwd’s non-canonical arrangement, likely central to this test.
- **Study notes**: Validate whether test expectations include exact passwd-shadow ordering parity in addition to username set equality.

