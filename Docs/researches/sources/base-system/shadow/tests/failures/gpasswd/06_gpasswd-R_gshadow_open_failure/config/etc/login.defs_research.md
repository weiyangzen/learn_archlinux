# Research: sources/base-system/shadow/tests/failures/gpasswd/06_gpasswd-R_gshadow_open_failure/config/etc/login.defs

Source group: `group-005239-c28a49eba2b9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/failures/gpasswd/06_gpasswd-R_gshadow_open_failure/config/etc/group`
- **Purpose**: Fixture `/etc/group` for a `gpasswd` failure test case (`-R` alternate root + expected `gshadow` open failure).
- **Important symbols/config**: Standard system groups plus `foo:x:1000:` as a non-system test group; mostly empty member lists.
- **Dependencies**: Must align with `gshadow` group names and GIDs for parser consistency in shadow tools.
- **Integration role**: Baseline group database inside the test root (`config/etc`) that `gpasswd` reads when run with `-R`.
- **Risks**: Divergence from `gshadow` or malformed lines can cause parse/consistency failures unrelated to the intended open-failure path.
- **Study notes**: Presence of `foo` suggests a deterministic target group for mutation-oriented tests.

## `sources/base-system/shadow/tests/failures/gpasswd/06_gpasswd-R_gshadow_open_failure/config/etc/gshadow`
- **Purpose**: Companion secure group database for the same fixture; central file for the “open failure” scenario.
- **Important symbols/config**: Entries mirror `group`; most passwords are `*` (disabled), while `crontab` and `Debian-exim` use `x`.
- **Dependencies**: Name/entry parity with `/etc/group` is required by shadow utilities.
- **Integration role**: Primary write/read target for `gpasswd`; this test likely manipulates accessibility of this file to trigger failure.
- **Risks**: Any entry mismatch with `/etc/group` can mask the intended failure mode by causing different validation errors first.
- **Study notes**: For this case, file-level accessibility semantics are more important than per-entry content.

## `sources/base-system/shadow/tests/failures/gpasswd/06_gpasswd-R_gshadow_open_failure/config/etc/login.defs`
- **Purpose**: Full login/shadow defaults bundled into the fixture root to provide deterministic tool behavior under `-R`.
- **Important symbols/config**: `MAIL_DIR`, `SYSLOG_SU_ENAB/SYSLOG_SG_ENAB`, `UID/GID_MIN/MAX`, `PASS_*`, `USERGROUPS_ENAB`, path settings (`ENV_SUPATH`, `ENV_PATH`).
- **Dependencies**: Parsed by shadow suite utilities; values can influence defaults and warnings even when not directly testing auth.
- **Integration role**: Environmental config so `gpasswd` and related helpers run against realistic policy defaults in isolated test root.
- **Risks**: Large legacy config surface can introduce non-target warnings/behavior drift if parser expectations change across versions.
- **Study notes**: Mostly Debian-style template; many items are comments/obsolete and serve realism more than test-specific logic.

## `sources/base-system/shadow/tests/failures/gpasswd/06_gpasswd-R_gshadow_open_failure/config/etc/passwd`
- **Purpose**: Minimal account database fixture for system principals.
- **Important symbols/config**: Standard system users; no `foo` user entry; shells mostly `/bin/sh`, service account `Debian-exim` uses `/bin/false`.
- **Dependencies**: Cross-file consistency with `/etc/shadow` for listed users.
- **Integration role**: Supports NSS-style local identity resolution while `gpasswd` operates in alternate root.
- **Risks**: Missing users for referenced groups can be benign but may affect tests that validate membership/user existence strictly.
- **Study notes**: Absence of a normal non-root interactive user keeps fixture narrow and reduces unrelated account-state effects.

## `sources/base-system/shadow/tests/failures/gpasswd/06_gpasswd-R_gshadow_open_failure/config/etc/shadow`
- **Purpose**: Password-aging/auth metadata fixture paired with `passwd`.
- **Important symbols/config**: `root` has a hash; most system accounts use `*` (no login); `Debian-exim` locked with `!`; uniform aging fields.
- **Dependencies**: Must match usernames in `/etc/passwd`; parsed by shadow libs/tools.
- **Integration role**: Completes realistic `/etc` auth dataset in chroot-like test root, preventing unrelated lookup/auth parsing failures.
- **Risks**: Embedded root hash is test data but should remain confined to fixture context; mismatches with `passwd` can derail test intent.
- **Study notes**: Aging fields are standardized, indicating focus is not password policy but filesystem/path failure handling around `gshadow`.

