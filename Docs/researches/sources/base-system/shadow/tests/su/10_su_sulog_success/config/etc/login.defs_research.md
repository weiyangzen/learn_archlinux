# Research: sources/base-system/shadow/tests/su/10_su_sulog_success/config/etc/login.defs

Source group: `group-006965-0c45cdebc8cb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose:** Static group database fixture for `su` test environment; provides deterministic GID/name mapping.
- **Important symbols/config:** System groups plus test-specific `myuser:x:424242:`; `nogroup` at `65534`; typical Debian-like low-numbered groups.
- **Dependencies:** Must align with `passwd` primary GIDs and `gshadow` group entries.
- **Integration role:** Supplies supplementary/primary group resolution during `su` execution and logging paths that may include account/group metadata.
- **Risks:** Divergence from `passwd`/`gshadow` can cause NSS lookup or permission behavior differences; large synthetic UID/GID values may hide overflow/validation issues in older code.
- **Study notes:** Check one-to-one presence with `gshadow` and verify `myuser` GID consistency across fixtures.

### `config/etc/gshadow`
- **Purpose:** Shadowed group credential/administration fixture paired with `group`.
- **Important symbols/config:** Most entries use `*` (locked/no group password); `crontab`, `Debian-exim`, `myuser` use `x`.
- **Dependencies:** Must stay in sync with `group` names and ordering expectations in tests.
- **Integration role:** Ensures group security metadata exists so `su` test runs under a realistic “shadow groups enabled” setup.
- **Risks:** Mixed `*`/`x` semantics can change behavior across libc/tools; missing counterpart entries can break group DB parsing in strict environments.
- **Study notes:** Confirm test does not rely on group-password auth paths, since values here are mostly non-usable.

### `config/etc/login.defs`
- **Purpose:** Main behavioral config fixture for login/shadow utilities; this file is central to the `sulog` success scenario.
- **Important symbols/config:**
  - `SULOG_FILE /var/log/sulog` (key target for this test).
  - `SYSLOG_SU_ENAB no` (forces focus away from syslog, toward sulog file behavior).
  - `SU_NAME su`, `ENV_SUPATH`, `ENV_PATH`, `TTYGROUP/TTYPERM`, password-aging defaults.
- **Dependencies:** Consumed by shadow `su` and related utilities; PAM may override many options (noted in comments).
- **Integration role:** Defines how `su` logging should be emitted in this test fixture, especially file-based logging path and related toggles.
- **Risks:** Test may be environment-sensitive if PAM stack or build options bypass/override `login.defs`; absolute log path requires writable/log-ready test root.
- **Study notes:** For this case, prioritize observing `su` code paths reading `SULOG_FILE` and interactions with `SYSLOG_SU_ENAB`.

### `config/etc/passwd`
- **Purpose:** User account fixture used for identity lookup during `su` tests.
- **Important symbols/config:**
  - `root` present with login shell.
  - `myuser:x:424242:424242::/home:/bin/bash` likely primary non-root test actor.
  - `testsuite::424243:424243::/home:/bin/bash` has empty password field in `passwd`.
- **Dependencies:** Must align with `shadow` for password auth and with `group` for primary GID mapping.
- **Integration role:** Provides account metadata (`uid/gid/shell/home`) used by `su` target/source identity resolution.
- **Risks:** `testsuite` lacks a corresponding `shadow` entry in this fixture, which can trigger account-resolution edge behavior depending on NSS/shadow policy.
- **Study notes:** Verify which account the test invokes (`myuser` vs `testsuite`) to understand whether missing-shadow-entry paths are in scope.

### `config/etc/shadow`
- **Purpose:** Secret credential fixture for shadow-password authentication in `su` test.
- **Important symbols/config:**
  - `root` and `myuser` have `$1$...` hashes (MD5-crypt format).
  - Many system accounts are `*` (locked), `Debian-exim` is `!` (disabled).
  - Aging fields are populated (`:0:99999:7` style).
- **Dependencies:** Paired with `passwd`; usernames must match for successful auth lookup.
- **Integration role:** Determines whether `su` authentication can succeed and therefore whether successful activity reaches `sulog`.
- **Risks:** Legacy MD5-crypt hashes are weak by modern standards (acceptable for fixtures, risky if reused elsewhere); missing `testsuite` shadow entry can cause auth/path variability.
- **Study notes:** Focus on which hashed account is used by the test and whether success criteria are auth success plus `SULOG_FILE` write.

