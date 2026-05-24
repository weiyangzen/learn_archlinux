# Research: sources/base-system/shadow/tests/failures/gpasswd/08_gpasswd_group_openRO_failure/config/etc/login.defs

Source group: `group-005245-bc744a995b09`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/gpasswd/08_gpasswd_group_openRO_failure/config/etc/group`
- **Purpose**: Group database fixture for a `gpasswd` failure-path test (`group_openRO_failure`), providing realistic baseline groups plus a test group `foo`.
- **Important symbols/config**:
  - Standard `/etc/group` format: `name:passwd_placeholder:gid:members`.
  - `foo:x:1000:` is the likely mutation target in this scenario.
  - Mostly empty member lists, so membership edits are easy to diff.
- **Dependencies**: Consumed with matching [`gshadow`](#file-sourcesbase-systemshadowtestsfailuresgpasswd08_gpasswd_group_openro_failureconfigetcgshadow), and indirectly influenced by UID/GID policy in `login.defs`.
- **Integration role**: Primary file `gpasswd` must read/modify; this fixture likely gets mounted or copied into a test root where write permissions are manipulated to trigger open/write failure.
- **Risks**:
  - Hard-coded distro-like GIDs can make assumptions brittle across test harnesses.
  - If `foo` semantics change elsewhere, this case may stop testing the intended edge.
- **Study notes**: Compare how test setup sets file mode/ownership on this file versus `gshadow`; that determines whether failure is at open, lock, or write phase.

### FILE: `sources/base-system/shadow/tests/failures/gpasswd/08_gpasswd_group_openRO_failure/config/etc/gshadow`
- **Purpose**: Secure group database companion fixture to `/etc/group`.
- **Important symbols/config**:
  - `/etc/gshadow` format: `group:password:admins:members`.
  - Most entries use `*` (locked/no valid password); `crontab` and `Debian-exim` use `x`, creating mixed password-marker coverage.
  - `foo:*::` mirrors `foo` in `/etc/group`.
- **Dependencies**: Must stay synchronized by group name with `/etc/group`; `gpasswd` typically updates both files atomically.
- **Integration role**: In a read-only/open-failure test, this file helps verify whether failure handling preserves consistency and avoids partial updates.
- **Risks**:
  - Drift between `/etc/group` and `/etc/gshadow` entries can cause failures unrelated to read-only behavior.
- **Study notes**: Track whether the tested code path opens `group` first or `gshadow` first; that impacts rollback/error expectations.

### FILE: `sources/base-system/shadow/tests/failures/gpasswd/08_gpasswd_group_openRO_failure/config/etc/login.defs`
- **Purpose**: Global shadow/login policy fixture included to emulate a normal system config for shadow utilities during test execution.
- **Important symbols/config**:
  - `GID_MIN 100`, `GID_MAX 60000`, `UID_MIN 1000`, `UID_MAX 60000`.
  - Logging/auth-related toggles (`SYSLOG_SU_ENAB`, `SYSLOG_SG_ENAB`, `LOGIN_RETRIES`, etc.).
  - Many deprecated/PAM-obsoleted options commented out.
- **Dependencies**: Parsed by shadow tools; behavior may vary with PAM/NSS environment, but file provides deterministic defaults in test root.
- **Integration role**: Mostly environmental stability; not the direct failure trigger, but prevents unrelated defaults from influencing `gpasswd` execution.
- **Risks**:
  - Large legacy config can hide which keys are actually used by the tested binary version.
- **Study notes**: For this failure case, prioritize options that could affect group operations/logging; most password/login knobs are likely incidental.

### FILE: `sources/base-system/shadow/tests/failures/gpasswd/08_gpasswd_group_openRO_failure/config/etc/passwd`
- **Purpose**: User account fixture for name/UID/GID resolution during `gpasswd` test runs.
- **Important symbols/config**:
  - Standard system users plus `Debian-exim`.
  - No `foo` user entry (while `foo` group exists), useful for testing pure group operations independent of a same-name user.
- **Dependencies**: Works with `/etc/shadow` and `/etc/group` for identity lookups.
- **Integration role**: Provides baseline NSS-style identities so `gpasswd` can validate invoker/targets in a realistic account database.
- **Risks**:
  - Missing users expected by some test invocations could cause auth/lookup failures that mask file-permission failure intent.
- **Study notes**: Verify which account the harness executes as; that account’s presence/privilege in this file matters for error precedence.

### FILE: `sources/base-system/shadow/tests/failures/gpasswd/08_gpasswd_group_openRO_failure/config/etc/shadow`
- **Purpose**: Secure password fixture paired with `/etc/passwd` to support authentication/state checks during utility execution.
- **Important symbols/config**:
  - `root` has a legacy MD5-style hash (`$1$...`), others mostly locked with `*` or `!`.
  - Aging fields are populated (`lastchg:min:max:warn`), consistent with realistic system data.
- **Dependencies**: Must align with `/etc/passwd` usernames.
- **Integration role**: Enables tools to run in an environment resembling a full `/etc` set even if this specific test targets group-file write/open failure.
- **Risks**:
  - Sensitive-looking hash material in fixtures may trigger policy/security scanners despite being test data.
- **Study notes**: Likely auxiliary in this case; focus on whether auth is bypassed or required before the read-only group-file failure is reached.

