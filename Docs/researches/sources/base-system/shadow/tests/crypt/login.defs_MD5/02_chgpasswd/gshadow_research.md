# Research: sources/base-system/shadow/tests/crypt/login.defs_MD5/02_chgpasswd/gshadow

Source group: `group-005143-52aa842cd2c9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/crypt/login.defs_MD5/02_chgpasswd/group`

- **Purpose**: Baseline `/etc/group` fixture for the `shadow` test case `login.defs_MD5/02_chgpasswd`.
- **Important symbols/config**:
  - Standard `name:x:GID:members` entries.
  - Mostly empty member lists.
  - Includes typical system groups plus `crontab` and `Debian-exim`.
- **Dependencies**:
  - Must stay consistent with usernames/groups in companion `passwd`, `shadow`, and `gshadow` fixtures.
  - Consumed by the test harness simulating account database state.
- **Integration role**:
  - Provides group/GID mapping context while `chgpasswd` behavior is tested under MD5-oriented config.
- **Risks**:
  - Name/GID drift versus other fixture files can cause false failures unrelated to crypt logic.
  - Editing group order/content may break tests that assume deterministic fixture layout.
- **Study notes**:
  - This file is mostly static scaffolding; likely not the main assertion target for MD5 password hashing behavior.

---

### FILE: `sources/base-system/shadow/tests/crypt/login.defs_MD5/02_chgpasswd/gshadow`

- **Purpose**: Baseline `/etc/gshadow` fixture paired with the group file for the same test.
- **Important symbols/config**:
  - Format: `group:passwd:admins:members`.
  - Most groups use `*` (locked/no usable group password).
  - `nogroup:@PASS_MD5 test@::` is a notable tokenized/special entry likely interpreted by the test framework.
  - `crontab` and `Debian-exim` use `x` in password field.
- **Dependencies**:
  - Group names must match `group`.
  - Depends on test harness preprocessing/substitution semantics for `@...@` tokens.
- **Integration role**:
  - Supplies group-password state while `chgpasswd` test runs in a fixture that references MD5 behavior.
- **Risks**:
  - Misunderstanding the `@PASS_MD5 test@` token can lead to incorrect fixture edits.
  - Inconsistent gshadow/group mapping can invalidate test setup.
- **Study notes**:
  - Confirm harness macro rules before modifying this file; tokenized entries are likely intentional assertions or templates.

---

### FILE: `sources/base-system/shadow/tests/crypt/login.defs_MD5/02_chgpasswd/passwd`

- **Purpose**: Baseline `/etc/passwd` fixture for account metadata (UID/GID/home/shell) in this test scenario.
- **Important symbols/config**:
  - Standard `name:x:UID:GID:gecos:home:shell` schema.
  - Password field uses `x`, delegating actual password hashes to `shadow`.
  - Includes system/service users (`daemon`, `www-data`, `Debian-exim`, etc.).
- **Dependencies**:
  - Usernames must align with `shadow`.
  - Primary GIDs should correspond to entries in `group`.
- **Integration role**:
  - Defines account inventory and identity attributes while hash algorithm behavior is tested in shadow-side data.
- **Risks**:
  - UID/GID mismatches across fixtures can produce failures unrelated to `chgpasswd` crypt behavior.
  - Removing service users may break tests expecting Debian-like baseline accounts.
- **Study notes**:
  - This fixture provides identity context; password algorithm verification likely happens via `shadow` updates.

---

### FILE: `sources/base-system/shadow/tests/crypt/login.defs_MD5/02_chgpasswd/shadow`

- **Purpose**: Baseline `/etc/shadow` fixture containing hashed passwords and aging fields for the MD5 `chgpasswd` test.
- **Important symbols/config**:
  - Format: `name:hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - `root` hash starts with `$1$...`, indicating **MD5 crypt** format.
  - Many system accounts use `*` (locked), `Debian-exim` uses `!` (disabled/locked login).
  - Common aging defaults: `0:99999:7`.
- **Dependencies**:
  - Usernames must match `passwd`.
  - Test behavior depends on `login.defs_MD5` configuration and `chgpasswd` crypt selection logic.
- **Integration role**:
  - Primary assertion surface for whether password updates are generated/kept in expected MD5 style.
- **Risks**:
  - Changing hash prefixes (`$1$`) or lock markers (`*`, `!`) can alter test meaning.
  - Date/aging field edits may introduce unrelated aging-policy failures.
- **Study notes**:
  - In this group, this is the key file for crypt-format verification; treat hash prefixes and lock semantics as test-critical.

