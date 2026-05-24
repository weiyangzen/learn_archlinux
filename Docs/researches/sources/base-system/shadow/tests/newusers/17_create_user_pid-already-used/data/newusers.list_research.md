# Research: sources/base-system/shadow/tests/newusers/17_create_user_pid-already-used/data/newusers.list

Source group: `group-006665-55625bee945b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/newusers/17_create_user_pid-already-used/data/group`

- **Purpose**: Fixture `group` database for a `newusers` test case.
- **Important symbols/config**: `bar:x:1042:` and `foo:x:1043:` are the key test groups; standard Debian-like system groups are also present.
- **Dependencies**: Must align with `passwd` primary GIDs and `gshadow` group names.
- **Integration role**: Provides group resolution when processing `newusers.list` (notably `foo` with empty GID field).
- **Risks**: Any mismatch with `gshadow` or `passwd` can make failures ambiguous (group vs user logic).
- **Study notes**: `foo` group exists before/with user processing, suggesting test coverage around existing identities.

### FILE: `sources/base-system/shadow/tests/newusers/17_create_user_pid-already-used/data/gshadow`

- **Purpose**: Fixture `gshadow` database paired with `group`.
- **Important symbols/config**: Most group passwords are `*`; some entries use `x` (`crontab`, `Debian-exim`, `bar`); member/admin fields are empty.
- **Dependencies**: Name-for-name consistency with `group` is required.
- **Integration role**: Ensures shadow-group state is coherent while `newusers` updates account files.
- **Risks**: Divergence from `group` can trigger unrelated errors in group-shadow sync paths.
- **Study notes**: `foo:*::` indicates no separate group password/member setup is being tested here.

### FILE: `sources/base-system/shadow/tests/newusers/17_create_user_pid-already-used/data/newusers.list`

- **Purpose**: Input record consumed by `newusers`.
- **Important symbols/config**: `foo:fooPass:1042::User Foo - Gecos Field::/bin/sh`
  - Explicit UID `1042`
  - Empty GID and home fields
  - Plaintext password input (`fooPass`) for hashing into `shadow`
- **Dependencies**: Interacts with existing `passwd/group/shadow` entries for `foo` and `bar`.
- **Integration role**: Drives the behavior under test (single-user creation/update path).
- **Risks**: UID `1042` is already used by `bar` in `passwd`, so this fixture intentionally exercises collision/edge semantics.
- **Study notes**: Empty GID implies fallback/group lookup behavior is part of what this case can expose.

### FILE: `sources/base-system/shadow/tests/newusers/17_create_user_pid-already-used/data/passwd`

- **Purpose**: Fixture `passwd` state representing expected or prepared account database for this test.
- **Important symbols/config**:
  - `bar:x:1042:1042::/:/bin/false`
  - `foo:x:1042:1043:User Foo - Gecos Field::/bin/sh`
  - `foo` and `bar` share UID `1042`; `foo` primary GID is `1043`.
- **Dependencies**: Must match group IDs in `group` and password-aging/auth state in `shadow`.
- **Integration role**: Core artifact for validating `newusers` account entry handling.
- **Risks**: Non-unique UID is unusual; test readers may misinterpret this as data corruption unless understood as intentional edge coverage.
- **Study notes**: `foo` home is empty (`::/bin/sh`), matching `newusers.list` empty home field behavior.

### FILE: `sources/base-system/shadow/tests/newusers/17_create_user_pid-already-used/data/shadow`

- **Purpose**: Fixture `shadow` database corresponding to `passwd`.
- **Important symbols/config**:
  - `foo:@PASS_DES fooPass@:@TODAY@:0:99999:7:::`
  - Template tokens `@PASS_DES ...@` and `@TODAY@` indicate harness-time substitution.
  - `bar` and `Debian-exim` are locked with `!`; many system accounts use `*`.
- **Dependencies**: Username alignment with `passwd`; hash/date macro expansion handled by test framework.
- **Integration role**: Verifies password hashing and aging field population for the `foo` record.
- **Risks**: If macro expansion fails, test can fail for harness reasons rather than `newusers` behavior.
- **Study notes**: This file confirms the test checks both identity fields (`passwd`) and auth material (`shadow`) together.

