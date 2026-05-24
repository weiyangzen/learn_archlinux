# Research: sources/base-system/shadow/tests/newusers/18_create_user_gid-already-used/data/newusers.list

Source group: `group-006669-4ea3b7a001af`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/newusers/18_create_user_gid-already-used/data/newusers.list`
- **Purpose:** Input fixture for `newusers`; defines one account to create.
- **Important fields/symbols:** `foo:fooPass::1043:User Foo - Gecos Field::/bin/sh`
  - Login: `foo`
  - Plain password input: `fooPass`
  - Empty UID field (`::`) lets `newusers` choose UID
  - Explicit primary GID: `1043`
  - GECOS and shell set; home field left empty
- **Dependencies:** Parsed by `newusers` using passwd-style colon format.
- **Integration role:** Drives the test case “gid already used” by requesting GID `1043`, which is already assigned to another user in fixture state.
- **Risks:** Uses cleartext password in test input; behavior depends on allocator rules when UID is omitted.

### `sources/base-system/shadow/tests/newusers/18_create_user_gid-already-used/data/passwd`
- **Purpose:** Expected or fixture passwd database state for this scenario.
- **Important fields/symbols:**
  - Existing user `bar:x:1042:1043:...` already uses GID `1043`.
  - Added user `foo:x:1043:1043:User Foo - Gecos Field::/bin/sh` shows creation succeeds with shared primary GID.
- **Dependencies:** Standard `/etc/passwd` semantics; test harness compares this against produced passwd state.
- **Integration role:** Validates that `newusers` does not reject account creation solely because the requested GID is already in use by another account.
- **Risks:** Static UID/GID expectations can be brittle if baseline fixture content changes.

### `sources/base-system/shadow/tests/newusers/18_create_user_gid-already-used/data/shadow`
- **Purpose:** Shadow database fixture corresponding to passwd result.
- **Important fields/symbols:**
  - `foo:@PASS_DES fooPass@:@TODAY@:0:99999:7:::` uses macros/placeholders:
    - `@PASS_DES fooPass@` for expected encrypted password form
    - `@TODAY@` for current day count at test time
  - Other system users mostly locked (`*`/`!`) entries.
- **Dependencies:** Requires test harness substitution/normalization for `@PASS_DES` and `@TODAY@`; follows `/etc/shadow` field layout.
- **Integration role:** Confirms password handling and aging metadata for the newly created `foo` account in this GID-reuse case.
- **Risks:** Time- and hashing-related placeholders can fail if macro expansion or crypt backend expectations differ.

**Study notes**
- This group tests a narrow invariant: **primary GID reuse across users is allowed**.
- Cross-file consistency is key: `newusers.list` request (`gid=1043`) must match resulting `passwd`/`shadow` `foo` entries.

