# Research: sources/base-system/shadow/tests/newusers/43_create_user_encrypt_SHA256_rounds_3000/data/newusers.list

Source group: `group-006768-bef8a44c5b65`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/newusers/43_create_user_encrypt_SHA256_rounds_3000/data/group`
- **Purpose**: Fixture `group` database for the test case; defines expected system and local groups after the `newusers` scenario.
- **Important symbols/config**:
  - Standard `/etc/group` format: `name:passwd_placeholder:gid:members`.
  - `foo:x:1000:` indicates the user’s primary group exists with GID 1000.
  - Mostly `x` in password field (shadowed group passwords).
- **Dependencies**:
  - Must align with `passwd` (user `foo` has GID 1000 there).
  - Paired with `gshadow` for secure group password/admin/member metadata.
- **Integration role**:
  - Acts as baseline/expected group state for test validation around user creation/update behavior.
- **Risks**:
  - UID/GID consistency errors across fixtures can cause false failures.
  - Editing/removing `foo` group would break primary-group assumptions.
- **Study notes**:
  - Compare `group` vs `gshadow` entries 1:1 for completeness.

### `sources/base-system/shadow/tests/newusers/43_create_user_encrypt_SHA256_rounds_3000/data/gshadow`
- **Purpose**: Secure group metadata fixture (`/etc/gshadow` counterpart).
- **Important symbols/config**:
  - Format: `name:passwd:admins:members`.
  - Most entries use `*` (locked/no group password); `crontab` and `Debian-exim` use `x`.
  - `foo:*::` exists and matches `group`.
- **Dependencies**:
  - Must stay synchronized with `group` group-name set.
- **Integration role**:
  - Ensures group-security side is valid in the test environment, not just `group`.
- **Risks**:
  - Name mismatch with `group` can cause parser/test harness failures.
- **Study notes**:
  - In these tests, `gshadow` is mostly structural integrity data, not the primary assertion target.

### `sources/base-system/shadow/tests/newusers/43_create_user_encrypt_SHA256_rounds_3000/data/newusers.list`
- **Purpose**: Input instruction to `newusers` for creating/updating one account.
- **Important symbols/config**:
  - Single line: `foo:fooPass:::User Foo - Gecos Field::/bin/sh`
  - Uses `newusers` field order (`login:password:uid:gid:gecos:home:shell`).
  - Empty UID/GID/home means defaults or derived behavior are expected from tool/config.
- **Dependencies**:
  - Consumed by `newusers` binary under the test harness.
  - Output expected to appear in `passwd`/`shadow` (and possibly group files depending behavior).
- **Integration role**:
  - Core driver input for this test case.
- **Risks**:
  - Plaintext test password (`fooPass`) is intentional but sensitive if copied into non-test contexts.
  - Empty fields make behavior config-dependent (defaults must be stable in harness).
- **Study notes**:
  - This is the minimal scenario exercising password hashing path for SHA256 test variant.

### `sources/base-system/shadow/tests/newusers/43_create_user_encrypt_SHA256_rounds_3000/data/passwd`
- **Purpose**: Fixture for expected `/etc/passwd` content after processing `newusers.list`.
- **Important symbols/config**:
  - `foo:x:1000:1000:User Foo - Gecos Field::/bin/sh` is key assertion row.
  - Password field is `x`, so real hash must be in `shadow`.
  - Empty home field for `foo` mirrors empty home in input.
- **Dependencies**:
  - `foo` entry must align with `group` (`gid 1000`) and `shadow` (same username).
- **Integration role**:
  - Verifies account identity/profile fields (name, ids, shell), separate from hash verification.
- **Risks**:
  - If default-home behavior changes in code/config, this fixture may fail.
- **Study notes**:
  - Check cross-file invariants: same username/uid/gid across `passwd`, `group`, `shadow`.

### `sources/base-system/shadow/tests/newusers/43_create_user_encrypt_SHA256_rounds_3000/data/shadow`
- **Purpose**: Expected `/etc/shadow` fixture, including password-hash assertion hooks.
- **Important symbols/config**:
  - Key row: `foo:@PASS_SHA256 fooPass@:@TODAY@:0:99999:7:::`
  - `@PASS_SHA256 fooPass@` is a test macro placeholder for expected SHA256 crypt output.
  - `@TODAY@` is a date macro placeholder for last password change day.
  - Other accounts mostly `*`/`!` locked semantics.
- **Dependencies**:
  - Depends on test harness macro expansion/substitution.
  - Coupled to test naming (`...SHA256_rounds_3000`) and likely global/local crypt configuration in adjacent test assets.
- **Integration role**:
  - Primary verification point for password encryption algorithm and password-aging fields.
- **Risks**:
  - Time-based placeholder (`@TODAY@`) and hash-generation parameters are common flake points if harness/config drifts.
  - Algorithm/round-setting mismatch would fail even if user creation succeeded.
- **Study notes**:
  - For this case, `shadow` is the authoritative crypt-behavior assertion file; `passwd` mainly checks identity metadata.

