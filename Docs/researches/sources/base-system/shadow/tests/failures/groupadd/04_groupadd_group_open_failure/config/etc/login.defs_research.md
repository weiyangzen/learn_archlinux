# Research: sources/base-system/shadow/tests/failures/groupadd/04_groupadd_group_open_failure/config/etc/login.defs

Source group: `group-005269-47981550db66`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config/etc/group`
- **Purpose**: Baseline `/etc/group` fixture for the `groupadd` failure test case `04_groupadd_group_open_failure`.
- **Important symbols/config**: Standard Debian-like system groups with fixed GIDs (`root:0`, `users:100`, `nogroup:65534`, plus service groups like `www-data:33`, `Debian-exim:102`).
- **Dependencies**: Must stay aligned with `gshadow` group names and with `passwd` primary GIDs where users reference these groups.
- **Integration role**: Input database that `groupadd` reads/modifies; in this failure scenario, this file is the expected open target that should fail.
- **Risks**: Name/GID drift versus `gshadow` or `passwd` can create false failures unrelated to “open failure”. Missing newline/format errors could change failure mode.
- **Study notes**: Focus on whether test failure is caused by file-open mechanics (permissions/path/FD injection) versus semantic validation of group content.

## `config/etc/gshadow`
- **Purpose**: Shadow-group companion fixture to `/etc/group`.
- **Important symbols/config**: Entries mirror group names; most password fields are `*` (locked), while `crontab` and `Debian-exim` use `x`.
- **Dependencies**: Should remain name-synchronized with `/etc/group`; parser behavior depends on 4-field `name:passwd:admins:members` format.
- **Integration role**: `groupadd`/shadow tools may update both group databases transactionally.
- **Risks**: Any mismatch with `/etc/group` can shift behavior from open-failure path to consistency-check path.
- **Study notes**: For this test, content likely acts as valid background state; failure trigger is probably external to record values.

## `config/etc/login.defs`
- **Purpose**: Policy/config fixture consumed by shadow utilities during account/group operations.
- **Important symbols/config**: `GID_MIN 100`, `GID_MAX 60000`; `SYSLOG_*` toggles; password aging defaults; path/env defaults.
- **Dependencies**: Parsed by shadow tools (`groupadd` may read GID allocation bounds from here).
- **Integration role**: Supplies default behavior for ID allocation and utility policy while running the failure test.
- **Risks**: If `GID_MIN/MAX` changed, allocation behavior might differ and mask target failure. Obsolete keys are present but commented; parser tolerance matters.
- **Study notes**: In this case, GID range includes existing IDs and leaves room for new groups; open-failure should be independent of these values.

## `config/etc/passwd`
- **Purpose**: User database fixture providing system accounts and primary GID references.
- **Important symbols/config**: Service users (`daemon`, `www-data`, `Debian-exim`, etc.), mostly non-login shells; `nobody` uses `65534`.
- **Dependencies**: Primary GIDs should exist in `/etc/group`; paired auth state lives in `/etc/shadow`.
- **Integration role**: Context file for shadow suite completeness; not the direct target of `groupadd` group-file open failure.
- **Risks**: Inconsistent UID/GID mappings could introduce unrelated validation issues in broader tests.
- **Study notes**: This file appears intentionally minimal but coherent with provided `group` fixture.

## `config/etc/shadow`
- **Purpose**: Password-shadow fixture corresponding to `/etc/passwd`.
- **Important symbols/config**: `root` has a hash; most system accounts are locked (`*`); `Debian-exim` disabled (`!`); standard aging fields set.
- **Dependencies**: Entry names must match `/etc/passwd`.
- **Integration role**: Completes NSS/auth fixture set so tests run in realistic account-db environment.
- **Risks**: Real-looking hash material could be sensitive in other contexts; mismatch with `passwd` could divert failures.
- **Study notes**: For `groupadd` open-failure focus, this is supporting state, not likely the trigger surface.

