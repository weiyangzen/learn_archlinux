# Research: sources/base-system/shadow/tests/newusers/37_create_user_encrypt_MD5-PAM/data/newusers.list

Source group: `group-006736-47a8e17300d0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/newusers/37_create_user_encrypt_MD5-PAM/data/group`
- **Purpose**: Seed `/etc/group` fixture for the `newusers` test case; defines existing groups before user creation.
- **Important symbols/config**: Standard system groups plus `foo:x:1000:`. The `foo` group GID matches the target user’s UID/GID in other fixtures.
- **Dependencies**: Must stay consistent with `passwd` (user primary GID) and `gshadow` (group presence and ordering).
- **Integration role**: Provides group database state so the test can verify `newusers` behavior without needing to create missing primary group dynamically.
- **Risks**: If `foo` group is removed or GID mismatched, test behavior may shift from password/encryption validation to group-creation/error paths.
- **Study notes**: This fixture suggests the scenario focuses on password hash generation via PAM/MD5, not group provisioning.

### `sources/base-system/shadow/tests/newusers/37_create_user_encrypt_MD5-PAM/data/gshadow`
- **Purpose**: Seed `/etc/gshadow` fixture aligned with `group`.
- **Important symbols/config**: Most entries use `*` (locked/no group password); `crontab` and `Debian-exim` use `x`; `foo:*::` exists.
- **Dependencies**: Must mirror group names from `group`; parser/validation in shadow utilities expects structural consistency.
- **Integration role**: Ensures secure-group metadata is present so `newusers` runs in a realistic NSS/shadow environment.
- **Risks**: Drift from `group` can trigger unrelated integrity failures and obscure MD5/PAM-specific assertions.
- **Study notes**: Presence of `foo` here confirms the test does not exercise gshadow group creation either.

### `sources/base-system/shadow/tests/newusers/37_create_user_encrypt_MD5-PAM/data/newusers.list`
- **Purpose**: Input line consumed by `newusers`.
- **Important symbols/config**: `foo:fooPass:::User Foo - Gecos Field::/bin/sh` supplies username, cleartext password, GECOS, shell; UID/GID/home fields left for default handling.
- **Dependencies**: Expected output in `passwd` and `shadow` must reflect this exact input (name, GECOS, shell, password transformation).
- **Integration role**: Primary driver of the test scenario: create/update user `foo` and apply PAM-based MD5 hashing.
- **Risks**: Field-position mistakes in colon format can silently alter semantics (e.g., shell/home assignment), causing false negatives.
- **Study notes**: Single-entry file keeps scope narrow: one user, one password, one hashing expectation.

### `sources/base-system/shadow/tests/newusers/37_create_user_encrypt_MD5-PAM/data/passwd`
- **Purpose**: Expected `/etc/passwd` state after processing the list.
- **Important symbols/config**: `foo:x:1000:1000:User Foo - Gecos Field::/bin/sh` has placeholder `x` for shadowed password, matching group/UID/GID 1000.
- **Dependencies**: Must align with `group` (`foo` group), `shadow` (`foo` password hash), and `newusers.list` (GECOS/shell).
- **Integration role**: Verifies account metadata creation/update independent of hash contents.
- **Risks**: Empty home field for `foo` is intentional here; changes in defaults or parser behavior could break this expected fixture.
- **Study notes**: The test checks canonical split: passwd keeps `x`, actual secret material goes to `shadow`.

### `sources/base-system/shadow/tests/newusers/37_create_user_encrypt_MD5-PAM/data/shadow`
- **Purpose**: Expected `/etc/shadow` state emphasizing hash algorithm and aging fields.
- **Important symbols/config**: `foo:@PASS_MD5 fooPass@:@TODAY@:0:99999:7:::` uses substitution tokens for deterministic checks. `@PASS_MD5 fooPass@` indicates MD5 hash expectation; `@TODAY@` anchors last-change date.
- **Dependencies**: Coupled to test harness token expansion logic and PAM/crypt configuration used by `newusers`.
- **Integration role**: Core assertion target for this case: cleartext input becomes MD5-formatted shadow hash under PAM path.
- **Risks**: Hash algorithm policy drift (e.g., stronger default than MD5) or PAM stack differences can invalidate this fixture even if `newusers` is otherwise correct.
- **Study notes**: Tokenized expected values indicate this test avoids hardcoding salt/date while still enforcing algorithm class and update timing.

