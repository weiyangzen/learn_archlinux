# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/21_chpasswd_password_SHA256_rounds_9000/config/etc/gshadow

Source group: `group-007627-b1a5f472caf6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/chpasswd-PAM/21_chpasswd_password_SHA256_rounds_9000/config/etc/group`
- **Purpose**: Static `/etc/group` fixture for a `chpasswd` + PAM test environment; defines baseline group database the test run can rely on.
- **Important symbols/config**: Standard `name:x:GID:members` format; mostly empty membership lists; includes system groups plus test-relevant entries like `shadow`, `sudo`, `crontab`, `Debian-exim`.
- **Dependencies**: Must stay consistent with `/etc/passwd` primary GIDs and `/etc/gshadow` group names.
- **Integration role**: Provides deterministic group resolution for NSS/libc and shadow tools during test execution.
- **Risks**: Any UID/GID drift vs sibling fixture files can cause misleading failures unrelated to password hashing logic.
- **Study notes**: No explicit user supplementary memberships are present, minimizing permission-side variables in the test.

### `sources/base-system/shadow/tests/usertools/chpasswd-PAM/21_chpasswd_password_SHA256_rounds_9000/config/etc/gshadow`
- **Purpose**: Companion secure group database fixture for the same test sandbox.
- **Important symbols/config**: `group:passwd:admins:members`; most entries use `*` (locked/no valid group password), while `crontab` and `Debian-exim` use `x`.
- **Dependencies**: Name set should mirror `/etc/group` exactly for consistent group lookups.
- **Integration role**: Ensures tools that read `gshadow` (group password/admin semantics) behave deterministically under PAM test conditions.
- **Risks**: `x` vs `*` semantics can differ by tool path; accidental edits may introduce authentication behavior changes not tied to `chpasswd`.
- **Study notes**: Empty admin/member columns keep group-privilege behavior simple and mostly disabled.

### `sources/base-system/shadow/tests/usertools/chpasswd-PAM/21_chpasswd_password_SHA256_rounds_9000/config/etc/passwd`
- **Purpose**: `/etc/passwd` fixture defining account identities, UID/GID mapping, home dirs, and login shells.
- **Important symbols/config**: `name:x:UID:GID:gecos:home:shell`; password field is `x` (delegated to `/etc/shadow`); mostly service accounts with `/bin/sh` or non-login shells.
- **Dependencies**: Must align with `/etc/shadow` for account names and with `/etc/group` for GID references.
- **Integration role**: Supplies account metadata used by `chpasswd`, PAM stack, and libc account lookups in the test root.
- **Risks**: Missing `root` or inconsistent IDs would break many auth/account flows and invalidate test conclusions.
- **Study notes**: Minimal user population (mostly system users) helps isolate password-update behavior from broader user-management complexity.

### `sources/base-system/shadow/tests/usertools/chpasswd-PAM/21_chpasswd_password_SHA256_rounds_9000/config/etc/shadow`
- **Purpose**: Sensitive password-aging and hash fixture for authentication/password update tests.
- **Important symbols/config**: `name:hash:lastchg:min:max:warn:inactive:expire:reserved`; most system users are `*` (locked), `Debian-exim` is `!` (disabled), `root` has an actual hash `$1$...` (MD5 crypt format).
- **Dependencies**: Consumed with `/etc/passwd` by shadow-utils and PAM modules; may be transformed by `chpasswd` in this test case.
- **Integration role**: Baseline state against which the test can verify algorithm/round updates (test name suggests SHA256 rounds behavior).
- **Risks**: Current `root` hash prefix `$1$` (MD5) differs from SHA256 expectation (`$5$`), so the test likely depends on runtime rewrite; if rewrite fails, this mismatch is a strong failure signal.
- **Study notes**: Aging fields are uniform (`0:99999:7`) across entries, reducing confounding factors when validating hash-generation behavior.

