# Research: sources/base-system/shadow/tests/newusers/37_create_user_encrypt_MD5/data/newusers.list

Source group: `group-006738-9bcc4c90857f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/newusers/37_create_user_encrypt_MD5/data/group`
- **Purpose**: Group database fixture for a `newusers` test case that creates user `foo` under MD5 password mode.
- **Important symbols/config**: Standard `/etc/group` format `name:x:GID:members`; includes `foo:x:1000:` to match the new user’s primary group.
- **Dependencies**: Must stay consistent with `passwd` (`foo` has GID `1000`) and `gshadow` (matching group names).
- **Integration role**: Validates that user/group identity mapping is coherent after account creation.
- **Risks**: UID/GID drift across fixtures can cause false test failures unrelated to password encryption behavior.
- **Study notes**: This file is mostly baseline system groups plus one test-specific addition (`foo`).

### FILE: `sources/base-system/shadow/tests/newusers/37_create_user_encrypt_MD5/data/gshadow`
- **Purpose**: Secure group database counterpart to `group` for the same test environment.
- **Important symbols/config**: `/etc/gshadow` format `name:passwd:admins:members`; mostly locked (`*`), with some `x` entries (`crontab`, `Debian-exim`).
- **Dependencies**: One-to-one group name alignment with `group`, including `foo:*::`.
- **Integration role**: Ensures group security metadata remains valid while testing user creation/password hashing.
- **Risks**: Inconsistent group presence/order vs `group` can break parsers or validation logic in tests.
- **Study notes**: No explicit group membership is assigned to `foo`; test focus is user/password path, not supplementary groups.

### FILE: `sources/base-system/shadow/tests/newusers/37_create_user_encrypt_MD5/data/newusers.list`
- **Purpose**: Input payload for `newusers`; defines the account to create/update.
- **Important symbols/config**: `foo:fooPass:::User Foo - Gecos Field::/bin/sh` (username, plaintext password, GECOS, shell; empty UID/GID/home fields).
- **Dependencies**: Consumed by `newusers`; expected outputs reflected in `passwd`, `shadow`, `group`, `gshadow`.
- **Integration role**: Primary driver of the test scenario: plaintext input should become MD5-hashed shadow entry.
- **Risks**: Field-position mistakes can silently alter semantics (e.g., shell/home), making failures look like crypto issues.
- **Study notes**: The plaintext password exists only in this test input; downstream verification should ensure it is transformed, not stored plaintext.

### FILE: `sources/base-system/shadow/tests/newusers/37_create_user_encrypt_MD5/data/passwd`
- **Purpose**: Expected/fixture `/etc/passwd` state after processing `newusers.list`.
- **Important symbols/config**: `foo:x:1000:1000:User Foo - Gecos Field::/bin/sh`; `x` indicates shadow-based password storage.
- **Dependencies**: Must match `group` (`GID 1000`) and `shadow` (`foo` password hash and aging fields).
- **Integration role**: Confirms non-secret account metadata creation (UID/GID, GECOS, shell) independent of hash contents.
- **Risks**: Empty home directory field for `foo` may be intentional but can vary by policy/defaults in different environments.
- **Study notes**: The test appears deterministic about identity fields while delegating hash value specifics to `shadow` placeholders.

### FILE: `sources/base-system/shadow/tests/newusers/37_create_user_encrypt_MD5/data/shadow`
- **Purpose**: Expected secure password database showing MD5-encrypted password result for `foo`.
- **Important symbols/config**: `foo:@PASS_MD5 fooPass@:@TODAY@:0:99999:7:::`; placeholders suggest harness-time substitution for MD5 hash and current day index.
- **Dependencies**: Relies on test harness macros/tokens (`@PASS_MD5 ...@`, `@TODAY@`) and `newusers` encryption mode set to MD5 in this case.
- **Integration role**: Core assertion surface for the test: plaintext `fooPass` must map to MD5-format shadow value with proper aging metadata.
- **Risks**: MD5 is cryptographically weak; acceptable for legacy compatibility testing but risky if confused with recommended production hashing.
- **Study notes**: Placeholder-based expected values avoid hardcoding salt/time-sensitive output while still checking algorithm selection and field layout.

