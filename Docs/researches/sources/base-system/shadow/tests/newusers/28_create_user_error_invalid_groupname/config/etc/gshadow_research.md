# Research: sources/base-system/shadow/tests/newusers/28_create_user_error_invalid_groupname/config/etc/gshadow

Source group: `group-006702-70b2b515c27c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/base-system/shadow/tests/newusers/28_create_user_error_invalid_groupname/config/etc/group](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/newusers/28_create_user_error_invalid_groupname/config/etc/group)
- **Purpose:** Baseline group database fixture for a `newusers` negative test (`invalid_groupname`), representing a Debian-like preexisting system state.
- **Important symbols/configuration:** Standard `name:x:GID:members` entries; key anchors include `root` (GID 0), `users` (100), `nogroup` (65534), and service groups (`www-data`, `Debian-exim`, etc.).
- **Dependencies:** Must stay consistent with matching entries in `gshadow`; referenced by account-management tools (`newusers`/group lookup logic) during test execution.
- **Integration role:** Defines the authoritative set of valid group names; the test likely injects a nonconforming group token elsewhere and expects rejection against this catalog.
- **Risks:** Fixture brittleness if any group names/GIDs are changed without updating paired files or expected test outputs; duplicated semantics with `gshadow` can drift.
- **Study notes:** Verify whether the invalid group case is syntactic (bad chars) vs semantic (nonexistent group) by checking the test input/expected stderr in this test directory.

### [sources/base-system/shadow/tests/newusers/28_create_user_error_invalid_groupname/config/etc/gshadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/newusers/28_create_user_error_invalid_groupname/config/etc/gshadow)
- **Purpose:** Shadow-group companion fixture to `group`, supplying secure group metadata for the same baseline system snapshot.
- **Important symbols/configuration:** `group:password:admins:members` format; most entries use `*` (locked/no usable group password), with `crontab`/`Debian-exim` using `x`.
- **Dependencies:** Must remain name-aligned with `group`; parsers often require both files to be coherent when validating group references.
- **Integration role:** Ensures test environment resembles real NSS/shadow setup so `newusers` path exercises group validation under realistic files, not a minimal mock.
- **Risks:** Name mismatch against `group` can cause unrelated failures that mask the intended invalid-groupname assertion.
- **Study notes:** Confirm whether the test harness checks `gshadow` writes/rollback behavior on failure, or only command exit/error text.

### [sources/base-system/shadow/tests/newusers/28_create_user_error_invalid_groupname/config/etc/passwd](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/newusers/28_create_user_error_invalid_groupname/config/etc/passwd)
- **Purpose:** Baseline user account database fixture used before running `newusers` in this failure-mode scenario.
- **Important symbols/configuration:** Standard `name:x:UID:GID:GECOS:home:shell`; includes system users and notable IDs (`root` 0:0, `nobody` 65534:65534, `Debian-exim` 102:102).
- **Dependencies:** UID/GID references depend on `group`; shadow password state is delegated to `shadow`.
- **Integration role:** Provides pre-test occupancy of IDs/names so test focuses on groupname validation rather than empty-db behavior.
- **Risks:** If fixture changes introduce conflicting usernames/UIDs with test input, failure reason may shift away from invalid groupname.
- **Study notes:** Check whether expected behavior includes “no partial user creation” by diffing `passwd` post-run in the test harness.

### [sources/base-system/shadow/tests/newusers/28_create_user_error_invalid_groupname/config/etc/shadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/newusers/28_create_user_error_invalid_groupname/config/etc/shadow)
- **Purpose:** Password-aging/authentication companion fixture to `passwd` for realistic account database state.
- **Important symbols/configuration:** `name:hash:lastchg:min:max:warn:inactive:expire:reserved`; `*` indicates locked accounts, `!` for `Debian-exim`, and `root` has an empty hash in this fixture.
- **Dependencies:** Username set must match `passwd`; touched by `newusers` when creating/modifying users, even in error paths depending on transaction/rollback logic.
- **Integration role:** Allows test to catch unintended shadow mutations when `newusers` aborts due to invalid groupname.
- **Risks:** Security-unrealistic values (e.g., empty root hash) are acceptable in fixtures but can confuse interpretation if reused outside test context.
- **Study notes:** Inspect expected artifacts to confirm the key invariant: failed run should not append/alter `shadow` entries for the rejected user.

