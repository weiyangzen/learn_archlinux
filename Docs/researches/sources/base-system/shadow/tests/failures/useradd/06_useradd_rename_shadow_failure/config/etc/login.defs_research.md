# Research: sources/base-system/shadow/tests/failures/useradd/06_useradd_rename_shadow_failure/config/etc/login.defs

Source group: `group-005483-12fad202d152`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/useradd/06_useradd_rename_shadow_failure/config/etc/group`
- **Purpose**: Baseline `/etc/group` fixture for a `useradd` failure-path test (`rename_shadow_failure` scenario).
- **Important symbols/config**: Standard system groups plus `users` (GID 100), `nogroup` (65534), service groups like `crontab` (101) and `Debian-exim` (102). No explicit member lists.
- **Dependencies**: Must stay consistent with [`gshadow`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/useradd/06_useradd_rename_shadow_failure/config/etc/gshadow ) for group-name alignment.
- **Integration role**: Provides group namespace and GID ranges that `useradd` logic can query during account creation and transactional updates.
- **Risks**: Any mismatch with `gshadow` can change failure behavior and make the test assert the wrong failure point.
- **Study notes**: The fixture resembles Debian-style defaults, useful for reproducible system-account edge behavior.

### FILE: `sources/base-system/shadow/tests/failures/useradd/06_useradd_rename_shadow_failure/config/etc/gshadow`
- **Purpose**: Shadow-group companion fixture for `/etc/group`.
- **Important symbols/config**: Most entries use locked `*`; `crontab` and `Debian-exim` use `x`. Empty admin/member fields across entries.
- **Dependencies**: Name-level 1:1 mapping expected against [`group`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/useradd/06_useradd_rename_shadow_failure/config/etc/group ).
- **Integration role**: Participates in atomic group database update paths that shadow-utils must keep synchronized.
- **Risks**: Divergence from `group` can produce errors unrelated to the intended `useradd` shadow-rename failure.
- **Study notes**: Useful for checking whether tests validate rollback/consistency when one account DB file operation fails.

### FILE: `sources/base-system/shadow/tests/failures/useradd/06_useradd_rename_shadow_failure/config/etc/login.defs`
- **Purpose**: Policy/config fixture controlling defaults used by shadow tools during user operations.
- **Important symbols/config**:
  - `UID_MIN 1000`, `UID_MAX 60000`
  - `GID_MIN 100`, `GID_MAX 60000`
  - `MAIL_DIR /var/mail`
  - Password aging: `PASS_MAX_DAYS 99999`, `PASS_MIN_DAYS 0`, `PASS_WARN_AGE 7`
  - `USERGROUPS_ENAB yes`, `DEFAULT_HOME yes`
  - `ENV_SUPATH` and `ENV_PATH` explicitly defined
- **Dependencies**: Consumed by `useradd`/related shadow utilities; semantics depend on system PAM conventions documented in comments.
- **Integration role**: Determines ID allocation boundaries and default account metadata that shape test execution.
- **Risks**: If test expectations assume different UID/GID policies, account-creation behavior may drift.
- **Study notes**: Comments indicate many settings are PAM-obsoleted; active knobs for `useradd` here are mainly ID range/default-account fields.

### FILE: `sources/base-system/shadow/tests/failures/useradd/06_useradd_rename_shadow_failure/config/etc/passwd`
- **Purpose**: Public account database fixture used as pre-state for the failure test.
- **Important symbols/config**: Contains only system/service users plus `nobody`; no regular UID>=1000 users present; shells mostly `/bin/sh`; `Debian-exim` uses `/bin/false`.
- **Dependencies**: Entry names must align with [`shadow`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/useradd/06_useradd_rename_shadow_failure/config/etc/shadow ); UID/GID links reference groups from `group`.
- **Integration role**: `useradd` updates this file and corresponding shadow state; fixture defines deterministic “before” state.
- **Risks**: Name/UID mismatches with `shadow` or `group` can shift failures away from the target rename path.
- **Study notes**: Absence of normal users helps isolate behavior for adding a fresh non-system account.

### FILE: `sources/base-system/shadow/tests/failures/useradd/06_useradd_rename_shadow_failure/config/etc/shadow`
- **Purpose**: Secret credential/aging fixture paired with `/etc/passwd`.
- **Important symbols/config**: `root` has an MD5-crypt hash (`$1$...`), most service accounts are locked (`*`), `Debian-exim` is `!` locked; aging fields mostly `12977:0:99999:7`.
- **Dependencies**: Must stay aligned by username with [`passwd`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/useradd/06_useradd_rename_shadow_failure/config/etc/passwd ); influenced by defaults in `login.defs`.
- **Integration role**: Central file for the test’s named failure mode (“rename_shadow_failure”), likely where write/rename failure is induced.
- **Risks**: Real-looking hash content and fixed day counters can become brittle if tests start asserting exact serialized output rather than behavior.
- **Study notes**: Good candidate for validating transactional integrity: if shadow rename fails, passwd/group side effects should be checked for rollback consistency.

