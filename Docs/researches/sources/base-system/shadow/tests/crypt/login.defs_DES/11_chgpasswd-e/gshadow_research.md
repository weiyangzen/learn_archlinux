# Research: sources/base-system/shadow/tests/crypt/login.defs_DES/11_chgpasswd-e/gshadow

Source group: `group-005139-b92a57d6d1b4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/crypt/login.defs_DES/11_chgpasswd-e/group`
- **Purpose**: Fixture `group` database for a shadow test case (`11_chgpasswd-e`) under a DES-oriented test suite.
- **Important symbols/config**:
  - Standard `/etc/group` format: `name:passwd:GID:members`.
  - Most entries use `x` in password field, implying group passwords are shadowed in `gshadow`.
  - Includes typical Debian-style system groups (`sudo`, `www-data`, `nogroup`, `crontab`, `Debian-exim`).
- **Dependencies**:
  - Must stay consistent with `gshadow` group names and GIDs used by `passwd` primary group IDs.
- **Integration role**:
  - Provides group namespace for account/password tool tests (likely `chgpasswd -e` flow).
- **Risks**:
  - Any name/GID drift vs `gshadow` or `passwd` can cause test failures unrelated to crypt logic.
  - Legacy/static IDs can make fixture portability assumptions brittle.
- **Study notes**:
  - Compare 1:1 group-name coverage with `gshadow`; verify unusual groups (`nogroup`, `Debian-exim`) are intentionally present.

### `sources/base-system/shadow/tests/crypt/login.defs_DES/11_chgpasswd-e/gshadow`
- **Purpose**: Fixture `gshadow` database paired with the `group` file for the same test case.
- **Important symbols/config**:
  - `/etc/gshadow` format: `name:passwd:admins:members`.
  - Most groups have `*` (locked/no group password).
  - Notable exceptions:
    - `nogroup:test::` (explicit value in password field).
    - `crontab:x::`, `Debian-exim:x::` (special marker value).
- **Dependencies**:
  - Group names must align with `group`.
  - Semantics of second field are consumed by shadow/group management tools.
- **Integration role**:
  - Exercises shadowed group-password handling alongside user password updates in test harness.
- **Risks**:
  - Nonstandard/edge values (`test`, `x`) can be fragile if parser behavior changes.
  - Mismatch with `group` would break setup validity before crypt behavior is tested.
- **Study notes**:
  - Confirm whether `test` is intentional as an edge-case token vs hashed content.
  - Check surrounding test driver for expected normalization/output of `gshadow`.

### `sources/base-system/shadow/tests/crypt/login.defs_DES/11_chgpasswd-e/passwd`
- **Purpose**: Fixture `passwd` database containing system accounts for the test environment.
- **Important symbols/config**:
  - `/etc/passwd` format: `user:x:UID:GID:GECOS:home:shell`.
  - Accounts are mostly non-login/system users; `Debian-exim` uses `/bin/false`.
  - `x` in password field indicates shadow passwords in `shadow`.
- **Dependencies**:
  - Usernames must match `shadow` entries.
  - Primary GIDs should map to defined groups in `group`.
- **Integration role**:
  - Supplies account metadata while password state is handled in `shadow`; needed for `chgpasswd` end-to-end behavior.
- **Risks**:
  - Missing/misaligned user between `passwd` and `shadow` can produce false negatives.
  - Shell/home defaults may affect tests that invoke account validation helpers.
- **Study notes**:
  - Verify each passwd user has matching shadow row; expect no regular human user fixture here.

### `sources/base-system/shadow/tests/crypt/login.defs_DES/11_chgpasswd-e/shadow`
- **Purpose**: Fixture `shadow` database with hashed/locked password states for users in this test.
- **Important symbols/config**:
  - `/etc/shadow` format includes hash + aging fields.
  - `root` has `$1$...` hash (MD5-crypt style marker), others mostly `*` (locked), `Debian-exim` is `!` (disabled).
  - Aging fields commonly `:12977:0:99999:7:::` pattern.
- **Dependencies**:
  - Must align 1:1 with `passwd` user list.
  - Consumed directly by `chgpasswd -e` logic and crypt method handling.
- **Integration role**:
  - Core password-state fixture for validating encrypted-password update behavior in this test scenario.
- **Risks**:
  - Mixed hash/lock markers (`$1$`, `*`, `!`) can mask DES-specific expectations if assertions are too broad.
  - Aging-field assumptions may break on stricter parsers.
- **Study notes**:
  - Path suggests DES-focused test, but root hash marker is MD5-style; likely intentional baseline/edge coverage rather than uniform DES data.
  - Check neighboring expected-output artifacts/scripts to determine whether this file is pre-state, post-state, or golden reference.

