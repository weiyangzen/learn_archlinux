# Research: sources/base-system/shadow/tests/log/faillog/01_faillog_no_faillog/config/etc/gshadow

Source group: `group-006308-6b47ffc271d9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/log/faillog/01_faillog_no_faillog/config/etc/group`
- **Purpose**: Static `/etc/group` fixture for the `faillog` test case (`01_faillog_no_faillog`), providing deterministic group database content.
- **Important symbols/config**: Standard 4-field group lines (`name:passwd:GID:members`), with mixed system and local groups, including explicit memberships for `foo` and `root` (e.g., `adm`, `lp`, `fax`, `floppy`, `users`).
- **Dependencies**: Must align with `/etc/passwd` primary GIDs and `/etc/gshadow` group names; group names and GIDs are expected to be parseable by shadow tools.
- **Integration role**: Supplies NSS/group resolution context for login/account tooling in this test sandbox; helps validate behavior independent of host system groups.
- **Risks**: Any group-name/GID drift vs companion files can cause false failures unrelated to faillog logic; supplementary membership differences can alter permission-path behavior in tests.
- **Study notes**: Includes realistic Debian-like baseline plus `foo` local user/group to exercise non-system account paths.

### `sources/base-system/shadow/tests/log/faillog/01_faillog_no_faillog/config/etc/gshadow`
- **Purpose**: Companion secure group database fixture for the same test environment.
- **Important symbols/config**: 4-field format (`group:passwd:admins:members`), mostly locked (`*`), with a few `x` entries (`crontab`, `Debian-exim`), and selective admin/member assignments (`sys`, `adm`, `fax`, `cdrom`, etc.).
- **Dependencies**: Group names must match `/etc/group`; member/admin usernames must exist in `/etc/passwd`.
- **Integration role**: Lets shadow/group-management code paths see consistent gshadow metadata while running faillog-focused tests.
- **Risks**: Mismatch with `/etc/group` membership can create ambiguity depending on tool precedence; unusual `x`/`*` mix may be intentional but can confuse assumptions in custom parsers.
- **Study notes**: Useful for validating that faillog-related tests do not accidentally depend on writable/active group passwords.

### `sources/base-system/shadow/tests/log/faillog/01_faillog_no_faillog/config/etc/passwd`
- **Purpose**: `/etc/passwd` fixture defining system and test users for the scenario.
- **Important symbols/config**: Standard 7-field entries; includes service accounts, `root`, `nobody`, `Debian-exim`, and local `foo` (`uid/gid 1000`, shell `/bin/false`).
- **Dependencies**: Primary GIDs should exist in `/etc/group`; corresponding password state is in `/etc/shadow`.
- **Integration role**: Provides canonical user identity map consumed by login/auth/account tools under test.
- **Risks**: If UID/GID or username diverges from shadow/group files, tests may fail in setup rather than faillog logic; disabled shell for `foo` can affect login-path expectations.
- **Study notes**: Fixture intentionally resembles distro defaults to keep parser/account behavior realistic.

### `sources/base-system/shadow/tests/log/faillog/01_faillog_no_faillog/config/etc/shadow`
- **Purpose**: Secure password-aging/auth-state fixture paired with `/etc/passwd`.
- **Important symbols/config**: Root has hashed password; many system users locked with `*`; `Debian-exim` and `foo` use `!` (disabled). Aging fields are populated with large max-age defaults.
- **Dependencies**: Usernames must match `/etc/passwd`; authentication tools read this for lock state and password validity metadata.
- **Integration role**: Ensures deterministic auth outcomes while the test targets faillog behavior when faillog data/file is absent.
- **Risks**: Hash/lock semantics (`*` vs `!`) differ across tools; if tests assume login capability for `foo` or service users, this fixture intentionally prevents it.
- **Study notes**: Strong indicator that this test isolates faillog handling from successful interactive authentication paths.

