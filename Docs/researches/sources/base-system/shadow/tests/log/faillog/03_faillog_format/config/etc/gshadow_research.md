# Research: sources/base-system/shadow/tests/log/faillog/03_faillog_format/config/etc/gshadow

Source group: `group-006314-c2c0de8da78f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/log/faillog/03_faillog_format/config/etc/group`
- **Purpose**: Fixture `group` database for the `faillog` formatting test; defines canonical group names, GIDs, and member lists used by NSS-style lookups.
- **Important symbols/config**: Standard system groups (`root`, `daemon`, `adm`, etc.), service group (`Debian-exim`), test user group (`foo:x:1000:`), and shared memberships for `foo`/`root` in groups like `adm`, `lp`, `fax`, `floppy`, `users`.
- **Dependencies**: Must align with `passwd` primary GIDs and with `gshadow` entries (same group names/order expectations in many tools).
- **Integration role**: Supplies group-name resolution and supplementary-group context when log/identity output is rendered in tests.
- **Risks**: Intentional inconsistencies with `gshadow` membership could confuse assumptions if a test unexpectedly validates strict parity; missing/extra group names would break deterministic fixture behavior.
- **Study notes**: Good example of Debian-like baseline identities plus one local test account (`foo`) to exercise non-system membership formatting.

### `sources/base-system/shadow/tests/log/faillog/03_faillog_format/config/etc/gshadow`
- **Purpose**: Secure group database companion to `group`; used to model admin/member fields and password markers in tests.
- **Important symbols/config**: Predominantly `*` locked group passwords; some groups use `x` (`crontab`, `Debian-exim`); admin/member columns vary (`fax:*:foo:foo`, `cdrom:*:foo:foo`, `tty:*::foo`).
- **Dependencies**: Should correspond to groups defined in `group`; semantics depend on shadow-utils parsing of `gshadow` field layout (`name:passwd:admins:members`).
- **Integration role**: Enables tests to cover formatting/handling of group shadow data without requiring real system secrets.
- **Risks**: Divergence from `group` memberships (e.g., `users:*::` vs `users` listing `foo` in `group`) can be either intentional edge coverage or a hidden fixture trap.
- **Study notes**: Presence of both `*` and `x` password markers is useful for verifying parser behavior across lock/reference styles.

### `sources/base-system/shadow/tests/log/faillog/03_faillog_format/config/etc/passwd`
- **Purpose**: Fixture `passwd` database defining users, UIDs/GIDs, gecos/home/shell for faillog-related output tests.
- **Important symbols/config**: System users (`root` UID 0 through service accounts), `nobody` UID/GID 65534, service user `Debian-exim` with `/bin/false`, test account `foo:x:1000:1000::/home/foo:/bin/sh`.
- **Dependencies**: Primary GIDs must exist in `group`; password placeholder `x` expects actual credential policy in `shadow`.
- **Integration role**: Primary identity source for UID-to-name mapping and account metadata when formatting log-related output.
- **Risks**: UID/GID mismatches or missing peers in `group`/`shadow` would cause lookup failures or fallback formatting differences.
- **Study notes**: Mix of login-capable shell (`/bin/sh`) and non-login service shell (`/bin/false`) likely supports coverage of account-type handling.

### `sources/base-system/shadow/tests/log/faillog/03_faillog_format/config/etc/shadow`
- **Purpose**: Fixture `shadow` database for password and aging metadata consumed during authentication/log tooling tests.
- **Important symbols/config**: `root` has MD5-crypt hash (`$1$...`), most system users are locked with `*`, `Debian-exim` uses `!`, test user `foo:pass:12977:0:99999:7:::` uses literal `pass` for deterministic testability.
- **Dependencies**: Usernames must match `passwd`; field semantics follow shadow format (`name:hash:lastchg:min:max:warn:inactive:expire:reserved`).
- **Integration role**: Provides controlled credential-state variants (valid hash, locked, disabled marker, plain token) to exercise formatting and possibly state reporting paths.
- **Risks**: Plaintext-like `foo` password is insecure outside a test fixture; fixed day counts (`12977`, `12991`) can make date-derived outputs brittle if tests depend on locale/time conversions.
- **Study notes**: This file is likely the key driver for edge-case coverage in `faillog` formatting because it encodes multiple lock/password-state representations.

