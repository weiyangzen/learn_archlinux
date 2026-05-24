# Research: sources/base-system/shadow/tests/cktools/pwck/11_pwck_missing_field_shadow_local/config/etc/gshadow

Source group: `group-004968-aacf2149d472`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/cktools/pwck/11_pwck_missing_field_shadow_local/config/etc/group`
- **Purpose**: Local `/etc/group` fixture for the test environment.
- **Important symbols/config**: Standard `name:passwd:GID:members` format; most entries use `x` in password field; `foo:x:1000:` matches test user’s primary group.
- **Dependencies**: GID references from `passwd` must exist here (`0,1,2,3,8,12,13,34,60,65534,1000` are present). Group names should align with `gshadow`.
- **Integration role**: Provides baseline group database so `pwck` test can focus on passwd/shadow behavior without missing-group noise.
- **Risks**: Large group list includes many groups not used by passwd entries; that is valid, but fixture drift vs `gshadow` could introduce unrelated failures.
- **Study notes**: `nogroup:x:65534:` is important because `sync` uses GID `65534`.

### `sources/base-system/shadow/tests/cktools/pwck/11_pwck_missing_field_shadow_local/config/etc/gshadow`
- **Purpose**: Companion secure group database fixture.
- **Important symbols/config**: `group:passwd:admins:members`; most entries are `*::` (locked/no admins/no members). `crontab` and `Debian-exim` use `x::`.
- **Dependencies**: Group-name parity with `/etc/group` is expected and present.
- **Integration role**: Completes local account DB set; prevents missing-`gshadow` conditions from obscuring the intended `pwck` scenario.
- **Risks**: If parser/validator also checks group password semantics, mixed `*`/`x` values could matter; likely intentional fixture detail.
- **Study notes**: Empty admin/member fields are represented by trailing `::`.

### `sources/base-system/shadow/tests/cktools/pwck/11_pwck_missing_field_shadow_local/config/etc/passwd`
- **Purpose**: Minimal `/etc/passwd` fixture with system users plus `foo`.
- **Important symbols/config**: `x` in password field means credentials come from `shadow`; `foo:x:1000:1000::/home:/bin/sh` has empty GECOS.
- **Dependencies**: Every username should exist in `shadow` (they do). Primary GIDs should exist in `group` (they do).
- **Integration role**: Primary input for `pwck`; establishes valid user records so the test can isolate a shadow-format defect.
- **Risks**: Sparse user set is good for isolation, but any added user requires synchronized `shadow` update.
- **Study notes**: `sync` uses shell `/bin/sync` and GID `65534` (mapped to `nogroup`).

### `sources/base-system/shadow/tests/cktools/pwck/11_pwck_missing_field_shadow_local/config/etc/shadow`
- **Purpose**: Shadow fixture targeted by this test case.
- **Important symbols/config**: Standard shadow fields; `*` for disabled service accounts, `!` for locked `foo`, hashed root password present.
- **Dependencies**: Username set matches `passwd`.
- **Integration role**: **Core fault injection** file for `11_pwck_missing_field_shadow_local`.
- **Risks**: `foo:!:12977:0:99999:7::` appears to have **one field missing** (8 fields instead of 9), unlike other lines ending with `:::`. This is likely the exact condition under test.
- **Study notes**: Shadow format expects 9 colon-separated fields; trailing empty fields must still be represented by colons.

