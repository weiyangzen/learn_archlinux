# Research: sources/base-system/shadow/tests/crypt/login.defs_DES/04_chpasswd--crypt-method-NONE/gshadow

Source group: `group-005133-8e4c8d889fff`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/crypt/login.defs_DES/04_chpasswd--crypt-method-NONE/group`

- **Purpose**: Fixture `group` database for a Shadow test case. Provides deterministic UNIX group state for `chpasswd`/auth tooling tests.
- **Important symbols/config**: Standard `/etc/group` format `name:passwd:GID:members`; most entries use `x` in password field; includes expected system groups (`root`, `daemon`, `sudo`, `nogroup`, etc.).
- **Dependencies**: Must stay aligned with companion `passwd`/`gshadow` fixtures (group names and GIDs).
- **Integration role**: Loaded by the test sandbox as the canonical group map so account/password operations run against known IDs.
- **Risks**: Drift vs `passwd`/`gshadow` can cause false failures; adding/removing groups may unintentionally change test behavior if tools iterate all groups.
- **Study notes**: `x` here indicates group secret is not stored in this file (paired with `gshadow`).

### FILE: `sources/base-system/shadow/tests/crypt/login.defs_DES/04_chpasswd--crypt-method-NONE/gshadow`

- **Purpose**: Fixture secure group database corresponding to the `group` file.
- **Important symbols/config**: `/etc/gshadow` format `name:passwd:admins:members`; most entries are `*` (locked/no group password), while `crontab` and `Debian-exim` use `x`.
- **Dependencies**: Must mirror group names from `group`; consumed by shadow-utils group/password logic during tests.
- **Integration role**: Ensures test environment has complete group security metadata, not just public group listing.
- **Risks**: Inconsistency with `group` can break tools that expect synchronized databases.
- **Study notes**: `*` generally means no valid password login via group password; `x` implies external/managed storage convention in this fixture set.

### FILE: `sources/base-system/shadow/tests/crypt/login.defs_DES/04_chpasswd--crypt-method-NONE/passwd`

- **Purpose**: Fixture public account database used as input state for the test scenario.
- **Important symbols/config**: `/etc/passwd` format `user:passwd:UID:GID:gecos:home:shell`; password field is uniformly `x` (shadowed); includes system/service users and `Debian-exim` with `/bin/false`.
- **Dependencies**: Must be consistent with `shadow` for user names/UIDs and with `group` for primary GIDs.
- **Integration role**: Defines user identities and shells while real password material is delegated to `shadow`.
- **Risks**: UID/GID mismatches against other fixtures can produce auth/account-management regressions unrelated to crypt-method behavior.
- **Study notes**: No regular human login users besides `root`; this is a service-heavy baseline typical for deterministic auth tests.

### FILE: `sources/base-system/shadow/tests/crypt/login.defs_DES/04_chpasswd--crypt-method-NONE/shadow`

- **Purpose**: Fixture secure password database central to the `chpasswd --crypt-method NONE` test case.
- **Important symbols/config**: `/etc/shadow` format with hash/aging fields; notable entries:
  - `root` has `$1$...` hash (MD5-style marker).
  - many system users use `*` (locked).
  - `Debian-exim` uses `!` (disabled).
  - `nobody:test:@TODAY@:...` includes plaintext-like `test` and `@TODAY@` placeholder token.
- **Dependencies**: Coupled to test harness token substitution (`@TODAY@`) and to `passwd` user list.
- **Integration role**: Encodes starting password/aging state used to validate how `chpasswd` behaves when crypt method is `NONE` under this test profile.
- **Risks**: If `@TODAY@` is not substituted, aging checks may fail; plaintext-like `test` is test-only and must never leak into non-test assets.
- **Study notes**: Mixed markers (`$1$`, `*`, `!`, literal token) indicate this fixture is intentionally crafted to exercise multiple password-state paths, not represent a normal production shadow file.

