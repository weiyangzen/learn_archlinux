# Research: sources/base-system/shadow/tests/usertools/01/03_useradd_additional_options/gshadow

Source group: `group-007275-4db53949c78a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/01/03_useradd_additional_options/group`
- **Purpose**: Fixture for `/etc/group` state in a `useradd` additional-options test scenario.
- **Important symbols/config**: Standard `name:x:GID:members` format; includes many system groups plus `test3:x:1000:`. No secondary members listed in any group.
- **Dependencies**: Must stay consistent with `gshadow` (same group names) and with `passwd`/`shadow` via user primary GIDs.
- **Integration role**: Acts as expected or input group database for test harness validating user/group creation behavior.
- **Risks**: Drift between `group` and `gshadow` entries can cause false failures; Debian-specific groups make fixture distro-flavored.
- **Study notes**: `test3` exists as both user and group id `1000`, matching common user-private-group behavior.

### FILE: `sources/base-system/shadow/tests/usertools/01/03_useradd_additional_options/gshadow`
- **Purpose**: Fixture for `/etc/gshadow` paired with the above `group` file.
- **Important symbols/config**: `name:passwd:admins:members`; mostly `*` (no group password), `crontab`/`Debian-exim` use `x`, and `test3:!::` indicates locked/disabled group password.
- **Dependencies**: One-to-one name alignment with `group`; semantics interpreted by shadow tools.
- **Integration role**: Validates that group-security metadata is preserved/produced correctly when `useradd` options are exercised.
- **Risks**: Special password markers (`*`, `x`, `!`) are easy to misread; mismatched markers across platforms can change expectations.
- **Study notes**: Empty admin/member fields across all groups simplify assertions to existence and password-marker state.

### FILE: `sources/base-system/shadow/tests/usertools/01/03_useradd_additional_options/passwd`
- **Purpose**: Fixture for `/etc/passwd` in the same useradd test case.
- **Important symbols/config**: `name:x:UID:GID:gecos:home:shell`; contains `test3:x:1000:1000:comment test3:/nonexistenthomedir:/bin/bash`.
- **Dependencies**: `UID/GID` must match `group` and `shadow`; `test3` row ties to `shadow` password/aging state.
- **Integration role**: Encodes expected account attributes under “additional options” (comment, home path, shell, IDs).
- **Risks**: Hardcoded distro/system accounts can be brittle outside Debian-like environments; nonstandard home path (`/nonexistenthomedir`) may be intentional for assertion but surprising.
- **Study notes**: Clear signal that test focuses on option propagation beyond mere account creation (GECOS/home/shell details).

### FILE: `sources/base-system/shadow/tests/usertools/01/03_useradd_additional_options/shadow`
- **Purpose**: Fixture for `/etc/shadow` corresponding to the passwd fixture.
- **Important symbols/config**: `name:hash:lastchg:min:max:warn:inactive:expire:reserved`; `test3:!:@TODAY@:0:99999:7:12:13183:` uses `!` (locked password) and `@TODAY@` placeholder.
- **Dependencies**: Requires template substitution (`@TODAY@`) by test harness; username alignment with `passwd`.
- **Integration role**: Verifies password lock and aging/expiry fields produced by `useradd` additional options.
- **Risks**: Date placeholder handling is critical; if not expanded deterministically, test becomes flaky. Legacy hash for root (`$1$...`, MD5-crypt) may trigger policy/tooling warnings in modern contexts.
- **Study notes**: This file is the strongest indicator that tests assert account aging semantics, not just entry creation.

