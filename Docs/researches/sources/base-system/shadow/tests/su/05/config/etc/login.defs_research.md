# Research: sources/base-system/shadow/tests/su/05/config/etc/login.defs

Source group: `group-006952-a80192334753`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/su/05/config/etc/group`
- **Purpose**: Group database fixture for `su` test case `05`; defines baseline system groups plus a test-specific group for `myuser`.
- **Important symbols/config**:
  - Standard low GID system groups (`root`, `daemon`, `tty`, etc.).
  - `myuser:x:424242:` aligns with test user’s primary GID in `passwd`.
  - `users:x:100:` and `nogroup:x:65534:` provide common fallback/group-resolution cases.
- **Dependencies**: Consumed with `passwd`/`gshadow` by NSS/shadow utilities during identity and supplementary-group lookup.
- **Integration role**: Establishes deterministic group mapping for `su` behavior under test (ownership, permissions, group membership visibility).
- **Risks**:
  - No supplementary members listed; tests relying on secondary groups would need explicit entries.
  - UID/GID values are nonstandard high test IDs; good for isolation, but assumptions in scripts may break if hardcoded elsewhere.
- **Study notes**: Verify whether test `05` expects only primary-group behavior or also checks supplementary groups.

### `sources/base-system/shadow/tests/su/05/config/etc/gshadow`
- **Purpose**: Shadowed group-password fixture paired with `etc/group`.
- **Important symbols/config**:
  - Most entries use `*` (group password login effectively disabled).
  - `crontab`, `Debian-exim`, `myuser` use `x` placeholder, indicating password state delegated/placeholder semantics.
- **Dependencies**: Must stay name-synchronized with `group`; parsed by shadow/group management paths.
- **Integration role**: Provides complete group auth metadata so `su`/related calls don’t fail due to missing `gshadow`.
- **Risks**:
  - `group`/`gshadow` drift can cause lookup warnings or auth edge-case failures.
  - Mixed `*` vs `x` semantics may be intentional but can confuse expectations if tests assert exact lock behavior.
- **Study notes**: Cross-check the test harness for strict validation of `gshadow` consistency vs permissive parsing.

### `sources/base-system/shadow/tests/su/05/config/etc/login.defs`
- **Purpose**: Policy fixture controlling legacy shadow/login defaults used by `su` test execution environment.
- **Important symbols/config**:
  - `SYSLOG_SU_ENAB no`, `SYSLOG_SG_ENAB yes` affects logging expectations.
  - `SU_NAME su`, `ENV_SUPATH`, `ENV_PATH` influence command identity and environment after `su`.
  - `FAILLOG_ENAB yes`, `FTMP_FILE /var/log/btmp`, `LOGIN_RETRIES 5`, `LOGIN_TIMEOUT 60`.
  - `TTYGROUP tty`, `TTYPERM 0600`; `DEFAULT_HOME yes`.
  - Password-aging and UID/GID allocation ranges included but mostly incidental for `su`.
- **Dependencies**: Read by shadow tools; many controls are PAM-obsoleted (as comments note), so effective behavior depends on PAM stack in test harness.
- **Integration role**: Stabilizes `su` runtime policy knobs so tests can assert expected env/logging/permission side effects.
- **Risks**:
  - Real behavior may differ if PAM modules override/ignore settings.
  - Logging-related assertions can be brittle when host/test container logging differs.
- **Study notes**: If a test fails around env or logging, first confirm whether `su` path under test honors `login.defs` or PAM equivalents.

### `sources/base-system/shadow/tests/su/05/config/etc/passwd`
- **Purpose**: User/account fixture for `su` case `05`.
- **Important symbols/config**:
  - `root` uses `/bin/bash`.
  - Test principal `myuser:x:424242:424242::/home:/bin/bash`.
  - `testsuite::424243:424243::/home:/bin/bash` has **empty password field in passwd**.
  - Service/system users mostly `/bin/sh`; `Debian-exim` has `/bin/false`.
- **Dependencies**: Must align with `shadow` for password auth and with `group` for primary GID resolution.
- **Integration role**: Defines candidate source/target identities for `su` transitions, including shell and home behavior.
- **Risks**:
  - `testsuite` exists in `passwd` but not in `shadow` in this fixture; this mismatch is likely intentional but can trigger auth-path edge cases.
  - Shared `/home` (not per-user path) may affect tests that expect user-specific home expansion.
- **Study notes**: Determine whether `testsuite` is used to test missing-shadow-entry handling or non-password auth paths.

### `sources/base-system/shadow/tests/su/05/config/etc/shadow`
- **Purpose**: Password-aging/auth fixture paired with `passwd`.
- **Important symbols/config**:
  - `root` and `myuser` have MD5-style hashes (`$1$...`), with aging fields `:0:99999:7`.
  - Most system accounts are locked with `*`; `Debian-exim` uses `!` (also locked).
  - No `testsuite` entry present.
- **Dependencies**: Consumed with `passwd`; auth behavior also mediated by PAM configuration in the test environment.
- **Integration role**: Controls which accounts can authenticate via password during `su` tests (`myuser` appears intentionally usable).
- **Risks**:
  - MD5 hashes are weak by modern standards; acceptable in test fixtures but should never be reused in real systems.
  - Missing `testsuite` shadow entry can cause account-auth resolution differences across implementations.
- **Study notes**: Check test assertions for explicit handling of absent shadow records and locked-account markers (`*` vs `!`).

