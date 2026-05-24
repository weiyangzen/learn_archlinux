# Research: sources/base-system/shadow/tests/newusers/42_create_user_encrypt_SHA512/data/newusers.list

Source group: `group-006761-b13070f8860e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/newusers/42_create_user_encrypt_SHA512/data/group`

- **Purpose**: Expected `/etc/group` fixture for the test case after running `newusers` with one target user (`foo`).
- **Important symbols/config**:
  - Standard group format: `name:passwd:GID:members`.
  - `foo:x:1000:` is present, matching the created user/group ID.
  - Mostly system/default groups with fixed low GIDs; includes Debian-style entries (`Debian-exim`, `nogroup`).
- **Dependencies**:
  - Must stay consistent with `passwd` (`foo` primary GID `1000`) and `gshadow` group names.
- **Integration role**:
  - Used by test harness as a golden output/input snapshot for group database state.
- **Risks**:
  - Hardcoded distro-specific group set can make tests brittle across environments.
  - GID assumptions (`1000`) may conflict if reused outside isolated test fixtures.
- **Study notes**:
  - Focus on cross-file identity mapping (`foo` UID/GID and group presence), not on every system group line.

---

### FILE: `sources/base-system/shadow/tests/newusers/42_create_user_encrypt_SHA512/data/gshadow`

- **Purpose**: Expected `/etc/gshadow` fixture paired with `group`.
- **Important symbols/config**:
  - Format: `group:passwd:admins:members`.
  - Most entries use `*` (locked/no group password); some use `x` (`crontab`, `Debian-exim`), mirroring shadow-group style.
  - `foo:*::` confirms group exists with no members/admins listed.
- **Dependencies**:
  - Must have same group names as `group`.
- **Integration role**:
  - Verifies `newusers` path does not corrupt secure group metadata while adding the new account/group.
- **Risks**:
  - If test code assumes specific password marker semantics (`*` vs `x`), portability issues can appear.
- **Study notes**:
  - Primary assertion is structural consistency with `group` plus presence of `foo`.

---

### FILE: `sources/base-system/shadow/tests/newusers/42_create_user_encrypt_SHA512/data/newusers.list`

- **Purpose**: Input file consumed by `newusers` for this test.
- **Important symbols/config**:
  - Single record: `foo:fooPass:::User Foo - Gecos Field::/bin/sh`.
  - Encodes username, plaintext password input (`fooPass`), GECOS, and shell.
- **Dependencies**:
  - Parsed by `newusers`; expected effects reflected in `passwd`, `shadow`, `group`, `gshadow`.
- **Integration role**:
  - Minimal repro input to validate SHA512 password encryption behavior during user creation.
- **Risks**:
  - Plaintext password in fixture is intentional for test clarity but sensitive in non-test contexts.
  - Empty fields rely on tool defaults; behavior may vary if defaults/config change.
- **Study notes**:
  - This file drives the whole scenario; compare this line directly against `foo` entries in output fixtures.

---

### FILE: `sources/base-system/shadow/tests/newusers/42_create_user_encrypt_SHA512/data/passwd`

- **Purpose**: Expected `/etc/passwd` state after processing `newusers.list`.
- **Important symbols/config**:
  - `foo:x:1000:1000:User Foo - Gecos Field::/bin/sh`.
  - `x` in password field indicates shadowed password storage.
  - GECOS and shell match input list; home field is empty.
- **Dependencies**:
  - Must align with:
    - `group`/`gshadow` (`foo` group/GID 1000),
    - `shadow` (`foo` password hash and aging data).
- **Integration role**:
  - Confirms account metadata creation separate from password hash generation.
- **Risks**:
  - UID/GID fixed expectations can fail if allocator logic or fixture baseline changes.
  - Empty home directory field may be surprising if defaults differ by build/config.
- **Study notes**:
  - Validate field mapping from `newusers.list` to passwd columns, especially GECOS and shell.

---

### FILE: `sources/base-system/shadow/tests/newusers/42_create_user_encrypt_SHA512/data/shadow`

- **Purpose**: Expected `/etc/shadow` fixture, including hashed password assertion for `foo`.
- **Important symbols/config**:
  - `foo:@PASS_SHA512 fooPass@:@TODAY@:0:99999:7:::` uses placeholders/tokens:
    - `@PASS_SHA512 fooPass@` = expected SHA512 hash of input password.
    - `@TODAY@` = test-time day number token.
  - Other users mostly `*`/`!` locked states with aging defaults.
- **Dependencies**:
  - Depends on substitution/evaluation logic in test harness for `@PASS_SHA512 ...@` and `@TODAY@`.
  - Coupled with `passwd` entry (`foo:x:...`) for shadowed-password model.
- **Integration role**:
  - Core verification point for this test variant: encryption algorithm outcome is SHA512, not plaintext or wrong hash type.
- **Risks**:
  - Time-dependent token (`@TODAY@`) can break if harness substitution is wrong/timezone-sensitive.
  - Hash-format expectations may fail if default crypto policy changes.
- **Study notes**:
  - This is the critical file for test intent; others are supporting consistency checks.

