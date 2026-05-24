# Research: sources/base-system/shadow/tests/su/07/config/etc/login.defs

Source group: `group-006958-79866cd530d7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/su/07/config/etc/group`

- **Purpose**: Static group database fixture for `shadow/tests/su/07`; provides deterministic GID/name mapping and supplementary group membership context for `su` behavior under test.
- **Important symbols/config**:
  - Standard system groups (`root`, `tty`, `sudo`, `users`, etc.) with expected low GIDs.
  - Custom test principal: `myuser:x:424242:`.
  - `nogroup` at `65534`, consistent with Debian-like layouts.
- **Dependencies**:
  - Must align with `passwd` primary GIDs and `gshadow` group names.
  - Read by libc/NSS path used by `su`/PAM/account lookup.
- **Integration role**:
  - Defines group universe for identity resolution and possible supplementary-group checks during `su` test execution.
- **Risks**:
  - `testsuite` user (in `passwd`) has GID `424243`, but that group is absent here; behavior depends on whether test expects missing-primary-group edge handling.
  - Any mismatch with `gshadow` can cause parser or membership inconsistency.
- **Study notes**:
  - Verify whether test case 07 is explicitly validating robustness against incomplete group records.

---

### `sources/base-system/shadow/tests/su/07/config/etc/gshadow`

- **Purpose**: Secure group database fixture paired with `group`; controls group passwords/admin/member lists for test isolation.
- **Important symbols/config**:
  - Most entries are `*` (locked/disabled group password).
  - `crontab`, `Debian-exim`, `myuser` use `x` placeholder.
  - No explicit admins/members (`::` fields empty) across entries.
- **Dependencies**:
  - Name parity with `/etc/group` is required.
  - Parsed by shadow utilities when group security metadata is consulted.
- **Integration role**:
  - Prevents ambient host `gshadow` effects; ensures deterministic handling of group auth metadata during `su` tests.
- **Risks**:
  - Mixed `*` vs `x` could exercise differing semantics; if unintentional, may introduce ambiguity.
  - Missing `testsuite` group counterpart mirrors inconsistency in `group`.
- **Study notes**:
  - Check whether `su/07` touches any code path that reads `gshadow` versus only `group`.

---

### `sources/base-system/shadow/tests/su/07/config/etc/login.defs`

- **Purpose**: Policy/config fixture for login/shadow tools, including `su`-relevant defaults.
- **Important symbols/config**:
  - `SYSLOG_SU_ENAB no`, `SYSLOG_SG_ENAB yes`.
  - `SU_NAME su` (affects displayed argv for `su -` shell).
  - `ENV_SUPATH` and `ENV_PATH` explicitly set.
  - `TTYGROUP tty`, `TTYPERM 0600`.
  - Auth/account defaults: `PASS_MAX_DAYS 99999`, `LOGIN_RETRIES 5`, `LOGIN_TIMEOUT 60`.
  - `DEFAULT_HOME yes`, `USERGROUPS_ENAB yes`.
- **Dependencies**:
  - Consumed by shadow suite binaries (`su`, `login`, account tools), with many behaviors possibly superseded by PAM stack.
  - Interacts indirectly with `/etc/pam.d/*` (not provided here).
- **Integration role**:
  - Establishes deterministic `su` runtime policy knobs for this test sandbox.
- **Risks**:
  - Commented notes indicate many options are PAM-obsoleted; real effect depends on test harness PAM setup.
  - If test expects syslog side effects, `SYSLOG_SU_ENAB no` suppresses them.
- **Study notes**:
  - Distinguish which `su` code paths still read `login.defs` directly vs deferred to PAM in this shadow version.

---

### `sources/base-system/shadow/tests/su/07/config/etc/passwd`

- **Purpose**: User account fixture for `su` test, defining UID/GID, home, shell.
- **Important symbols/config**:
  - `root` uses `/bin/bash`.
  - `myuser:x:424242:424242::/home:/bin/bash` is primary non-root test actor.
  - `testsuite::424243:424243::/home:/bin/bash` has empty password field in `passwd`.
  - Service/system users mostly `/bin/sh`; `Debian-exim` uses `/bin/false`.
- **Dependencies**:
  - Must align with `shadow` for password/auth state.
  - GID references must exist in `group` for complete identity mapping.
- **Integration role**:
  - Supplies principals that `su` switches from/to; controls shell selection and account validity characteristics.
- **Risks**:
  - `testsuite` lacks a corresponding `shadow` entry in provided file set, likely intentional edge case but can cause lookup/auth failures depending on code path.
  - `testsuite`/`myuser` homes both `/home` (not per-user), which may matter if tests touch cwd/home logic.
- **Study notes**:
  - Determine whether case 07 targets passwd-only user handling or missing-shadow failure behavior.

---

### `sources/base-system/shadow/tests/su/07/config/etc/shadow`

- **Purpose**: Secure password/auth-aging fixture backing `passwd` for `su` authentication tests.
- **Important symbols/config**:
  - `root` and `myuser` have MD5-crypt hashes (`$1$...`).
  - Most system accounts `*` (locked/no login); `Debian-exim` is `!` (explicitly locked).
  - Aging fields present (`lastchg`, min/max/warn).
- **Dependencies**:
  - Must pair with `passwd` usernames; parsed by shadow auth logic/PAM modules.
- **Integration role**:
  - Controls whether `su` authentication can succeed for specific accounts and under what password/lock conditions.
- **Risks**:
  - `testsuite` user exists in `passwd` but not in `shadow`; behavior depends on PAM/config and may intentionally trigger denial/error path.
  - Legacy MD5 hashes are weak cryptographically, acceptable for fixtures but unsuitable outside test data.
- **Study notes**:
  - If reproducing failures, focus first on account presence parity across `passwd`/`shadow` and lock markers (`*` vs `!`).

