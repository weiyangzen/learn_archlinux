# Research: sources/base-system/shadow/tests/usertools/useradd/19_useradd_usage-K_invalid1/config/etc/gshadow

Source group: `group-007770-253bf3e8e27c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/useradd/19_useradd_usage-K_invalid1/config/etc/group`
- **Purpose**: Fixture `group` database for a `useradd` test case (`usage -K invalid1` inferred from path), providing baseline groups and GIDs.
- **Important symbols/config**: Standard `/etc/group` format `name:x:GID:members`; mostly empty member lists; notable IDs include `users:100`, `nogroup:65534`, `crontab:101`, `Debian-exim:102`.
- **Dependencies**: Must align with `gshadow` group names and GIDs; referenced indirectly by `useradd`/NSS parsing logic during test execution.
- **Integration role**: Defines the group namespace into which `useradd` validates options and potential group assignments.
- **Risks**: Debian-flavored fixture may encode distro assumptions; mismatched edits vs `gshadow` can produce false failures unrelated to `-K` parsing.
- **Study notes**: Check whether the test expects strict numeric/group lookup behavior when invalid `-K` values are supplied.

### `sources/base-system/shadow/tests/usertools/useradd/19_useradd_usage-K_invalid1/config/etc/gshadow`
- **Purpose**: Companion secure group database fixture for the same test environment.
- **Important symbols/config**: `/etc/gshadow` format `name:passwd:admins:members`; mostly `*` locked entries; `crontab` and `Debian-exim` use `x`.
- **Dependencies**: Must remain name-synchronized with `group`; consumed when shadow group support is enabled in the tested binaries/libs.
- **Integration role**: Ensures group-security file presence is realistic so `useradd` runs in a full shadow-style config context.
- **Risks**: Divergence from `group` can trigger consistency errors and mask the intended `-K invalid` behavior.
- **Study notes**: If debugging failures, validate parser path for `*` vs `x` password markers is not the failing branch.

### `sources/base-system/shadow/tests/usertools/useradd/19_useradd_usage-K_invalid1/config/etc/passwd`
- **Purpose**: Baseline account database fixture for the test sandbox.
- **Important symbols/config**: Standard `/etc/passwd` fields; only system/service users present; no regular non-system user accounts; `nobody` uses UID/GID `65534`.
- **Dependencies**: Must align with `shadow` (same account names) and with `group` for primary GIDs.
- **Integration role**: Supplies existing UID/name space against which `useradd` performs uniqueness and default-policy checks.
- **Risks**: Inconsistent UID/GID mappings across fixture files can create unrelated test breakage; shell/home choices may affect side-path validation in some builds.
- **Study notes**: Useful for confirming whether `-K` invalid-option handling occurs before any account allocation logic.

### `sources/base-system/shadow/tests/usertools/useradd/19_useradd_usage-K_invalid1/config/etc/shadow`
- **Purpose**: Password-aging/authentication fixture paired with `passwd` for shadow-enabled account handling.
- **Important symbols/config**: `/etc/shadow` fields include encrypted root password, many locked service accounts (`*`), `Debian-exim` disabled (`!`), common aging values (`0:99999:7`).
- **Dependencies**: One-to-one account name alignment with `passwd`; parsed by shadow-aware account management code.
- **Integration role**: Makes the test environment close to real systems where `useradd` coexists with shadow aging data.
- **Risks**: Real hash material in fixtures can be sensitive in some contexts; name mismatch with `passwd` causes hard failures unrelated to `-K`.
- **Study notes**: Since this is a usage/invalid-argument case, expected behavior should likely fail early before mutating or deeply validating shadow aging fields.

