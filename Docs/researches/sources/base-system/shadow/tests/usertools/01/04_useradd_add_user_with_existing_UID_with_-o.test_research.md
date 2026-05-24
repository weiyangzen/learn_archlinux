# Research: sources/base-system/shadow/tests/usertools/01/04_useradd_add_user_with_existing_UID_with_-o.test

Source group: `group-007272-d1cb4d980ae7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/01/01_useradd_add_user.test`
- **Purpose:** Baseline success path for `useradd test1`.
- **Important symbols/config:** Uses `set -e`, `save_config`, `change_config`, `restore_config`, and failure trap; asserts `/etc/{passwd,group,shadow,gshadow}` against golden files under `01_useradd_add_user/`.
- **Dependencies:** `../../common/config.sh`, `../../common/log.sh`, `../../common/compare_file.pl`, system `useradd`.
- **Integration role:** Establishes canonical side effects of creating a default user without home creation.
- **Risks / study notes:** Assumes default config does not create `/home/test1`; catches distro/config drift quickly.

### `sources/base-system/shadow/tests/usertools/01/01_userdel_delete_user.test`
- **Purpose:** Round-trip add/delete user and confirm full rollback of account DB files.
- **Important symbols/config:** Creates `test1`, runs `userdel test1`, compares to baseline `config/etc/*`.
- **Dependencies:** Same shared harness plus `userdel`.
- **Integration role:** Validates `userdel` cleanup across passwd/group/shadow/gshadow in simplest case.
- **Risks / study notes:** No `--remove`, so home should not exist because it was never created.

### `sources/base-system/shadow/tests/usertools/01/02_useradd_recreate_deleted_user.test`
- **Purpose:** Ensure user creation after prior deletion remains consistent.
- **Important symbols/config:** `useradd test1` -> `userdel test1` -> `useradd test2`; compares to `02_useradd_recreate_deleted_user/*`.
- **Dependencies:** Shared harness + `useradd/userdel`.
- **Integration role:** Exercises UID/GID allocation behavior after deletion.
- **Risks / study notes:** Echo text says “useradd test1” while command is `useradd test2` (message inconsistency only).

### `sources/base-system/shadow/tests/usertools/01/03_useradd_additional_options.test`
- **Purpose:** Validate multiple `useradd` metadata options in one call.
- **Important symbols/config:** `--comment`, `--expiredate`, `--shell`, `--inactive`, `--home-dir` for user `test3`; expects no home dir auto-created.
- **Dependencies:** Shared harness + option parsing in `useradd`.
- **Integration role:** Confirms field mapping to passwd/shadow and home-path behavior without `-m`.
- **Risks / study notes:** Date-format parsing (`2006-02-04`) and inactive semantics are sensitive to implementation differences.

### `sources/base-system/shadow/tests/usertools/01/04_useradd_add_user_with_existing_UID_fail.test`
- **Purpose:** Negative test for duplicate UID without `-o`.
- **Important symbols/config:** Creates `test1` with `-u 4242`, second creation expected to fail; captures `tmp/useradd.err`; checks exit status `4` and exact stderr diff.
- **Dependencies:** Shared harness + `diff`.
- **Integration role:** Locks down error contract (status + message) for UID collision.
- **Risks / study notes:** Exact stderr matching is brittle across localization/message wording.

### `sources/base-system/shadow/tests/usertools/01/04_useradd_add_user_with_existing_UID_with_-o.test`
- **Purpose:** Positive path for non-unique UID when `-o` is provided.
- **Important symbols/config:** Creates `test1` and `test2` with UID `4242`; compares account DB files to expected golden set.
- **Dependencies:** Shared harness.
- **Integration role:** Verifies intentional duplicate UID behavior.
- **Risks / study notes:** Depends on primary-group behavior being deterministic for both users.

### `sources/base-system/shadow/tests/usertools/01/04_useradd_specified_UID.test`
- **Purpose:** Success case for explicit UID assignment.
- **Important symbols/config:** `useradd -u 4242 test1`; golden file validation.
- **Dependencies:** Shared harness.
- **Integration role:** Core coverage for manual UID path.
- **Risks / study notes:** Collides if fixture env already contains UID 4242 outside isolated config.

### `sources/base-system/shadow/tests/usertools/01/04_useradd_specified_UID_and_GID.test`
- **Purpose:** Duplicate UID with explicit matching GID and `-o`.
- **Important symbols/config:** `test1` with `-u 4242`; `test2` with `-u 4242 -g 4242 -o`.
- **Dependencies:** Shared harness.
- **Integration role:** Covers interaction of duplicate UID allowance with explicit primary group.
- **Risks / study notes:** Assumes GID `4242` exists/aligns after first user creation policy.

### `sources/base-system/shadow/tests/usertools/01/04_userdel_delete_user_with_non_unique_UID.test`
- **Purpose:** Deleting one of two users sharing UID.
- **Important symbols/config:** Create `test1`, `test2` (`-o`), delete `test2`, verify remaining DB state.
- **Dependencies:** Shared harness.
- **Integration role:** Ensures `userdel` identifies by username, not UID uniqueness.
- **Risks / study notes:** Good regression guard for accidental UID-based deletion logic.

### `sources/base-system/shadow/tests/usertools/01/05_useradd_invalid_numeric_primary_group.test`
- **Purpose:** Reject non-existent numeric primary group.
- **Important symbols/config:** `useradd -g 4242 test1` expected fail; checks exit status `6` and stderr diff.
- **Dependencies:** Shared harness + `diff`.
- **Integration role:** Validates `useradd` group existence checks and error code mapping.
- **Risks / study notes:** Duplicate “OK” echo likely accidental; functional checks still clear.

### `sources/base-system/shadow/tests/usertools/01/06_useradd_invalid_named_primary_group.test`
- **Purpose:** Reject non-existent named primary group.
- **Important symbols/config:** `useradd test1 -g nekral` expected fail; status `6`, stderr golden diff.
- **Dependencies:** Shared harness + `diff`.
- **Integration role:** Complements numeric invalid-group test with name resolution path.
- **Risks / study notes:** Message text tightly pinned; locale-sensitive.

### `sources/base-system/shadow/tests/usertools/01/07_useradd_numerical_primary_group.test`
- **Purpose:** Accept valid numeric primary group.
- **Important symbols/config:** `useradd -g 1 test1`; compares all account DBs.
- **Dependencies:** Shared harness.
- **Integration role:** Confirms numeric GID assignment path.
- **Risks / study notes:** Assumes GID `1` exists in baseline fixture.

### `sources/base-system/shadow/tests/usertools/01/08_useradd_named_primary_group.test`
- **Purpose:** Accept valid named primary group.
- **Important symbols/config:** `useradd test1 -g nogroup`.
- **Dependencies:** Shared harness.
- **Integration role:** Confirms named group resolution in primary-group assignment.
- **Risks / study notes:** Assumes `nogroup` is present in fixture data.

### `sources/base-system/shadow/tests/usertools/01/09_usermod_change_user_info.test`
- **Purpose:** Modify multiple user fields with `usermod`.
- **Important symbols/config:** `usermod -g 1 --comment ... -e 2000-09-01 -f 17 -s /bin/bash -d /tmp test1`.
- **Dependencies:** Shared harness + `usermod`.
- **Integration role:** Broad coverage of passwd/shadow field updates in one operation.
- **Risks / study notes:** Does not use `-m`; home directory content/move behavior intentionally out of scope.

### `sources/base-system/shadow/tests/usertools/01/10_usermod_rename_user.test`
- **Purpose:** Rename account login from `test1` to `test2`.
- **Important symbols/config:** `usermod -l test2 test1`; validates account DB updates.
- **Dependencies:** Shared harness.
- **Integration role:** Verifies rename propagation at core record level.
- **Risks / study notes:** Checks both `/home/test1` and `/home/test2` absent to avoid implicit home ops.

### `sources/base-system/shadow/tests/usertools/01/10_usermod_rename_user_in_group.test`
- **Purpose:** Rename user who is supplementary group member.
- **Important symbols/config:** `useradd test1 -G daemon`; `usermod -l test2 test1`; group file must swap member name.
- **Dependencies:** Shared harness.
- **Integration role:** Critical for group membership consistency on rename.
- **Risks / study notes:** Detects stale member references in `/etc/group` and `/etc/gshadow`.

### `sources/base-system/shadow/tests/usertools/01/11_usermod_change_password.test`
- **Purpose:** Set explicit encrypted password hash via `usermod -p`.
- **Important symbols/config:** Hash `$1$12345678$0jEt1CYOyE.5NxWFMZyZy1` inserted for `test1`.
- **Dependencies:** Shared harness.
- **Integration role:** Verifies shadow password field update behavior.
- **Risks / study notes:** Uses legacy MD5-crypt style hash in fixture; test is behavioral, not cryptographic best-practice.

### `sources/base-system/shadow/tests/usertools/01/11_usermod_lock_password.test`
- **Purpose:** Lock a previously set password.
- **Important symbols/config:** `usermod -L test1` after `-p`; golden shadow expected lock marker change.
- **Dependencies:** Shared harness.
- **Integration role:** Covers password-lock mutation semantics.
- **Risks / study notes:** Lock representation (`!` prefix, etc.) is implementation-sensitive and encoded in fixtures.

### `sources/base-system/shadow/tests/usertools/01/11_usermod_unlock_empty_password.test`
- **Purpose:** Unlock attempt on account without password hash, expecting warning/error text behavior.
- **Important symbols/config:** `usermod -U test1 2>tmp/err`; compares stderr against golden `usermod.err`; verifies DB state.
- **Dependencies:** Shared harness + `diff`.
- **Integration role:** Edge-case handling for unlock semantics with empty password.
- **Risks / study notes:** Script does not assert non-zero status; only message and resulting files are enforced.

### `sources/base-system/shadow/tests/usertools/01/11_usermod_unlock_password.test`
- **Purpose:** Full lock/unlock cycle after setting password.
- **Important symbols/config:** `-p` then `-L` then `-U`; compares final files to expected unlocked state.
- **Dependencies:** Shared harness.
- **Integration role:** Ensures reversible lock flow preserves original hash semantics.
- **Risks / study notes:** Good regression target for double-prefix/strip bugs in shadow field.

### `sources/base-system/shadow/tests/usertools/01/12_usermod_change_gid_name.test`
- **Purpose:** Change primary group by group name.
- **Important symbols/config:** `usermod -g daemon test1`.
- **Dependencies:** Shared harness.
- **Integration role:** Tests name-to-GID resolution in `usermod`.
- **Risks / study notes:** Assumes `daemon` exists in baseline config.

### `sources/base-system/shadow/tests/usertools/01/12_usermod_change_gid_number.test`
- **Purpose:** Change primary group by numeric GID.
- **Important symbols/config:** `usermod -g 1 test1`.
- **Dependencies:** Shared harness.
- **Integration role:** Complements name-based GID change path.
- **Risks / study notes:** Same fixture dependency on GID `1`.

### `sources/base-system/shadow/tests/usertools/01/13_useradd_negative_UID.test`
- **Purpose:** Reject negative UID input.
- **Important symbols/config:** Captures stderr inline (`msg=$(...)`), expects status `3` and exact message `invalid user ID '-1'`.
- **Dependencies:** Shared harness + shell command substitution.
- **Integration role:** Input-validation boundary test for UID parser.
- **Risks / study notes:** Exact message assertion is strict and locale-dependent.

### `sources/base-system/shadow/tests/usertools/01/14_useradd_out_of_range_UID.test`
- **Purpose:** Reject UID above allowed range (`4294967296`).
- **Important symbols/config:** Expects status `3` and exact invalid-ID message.
- **Dependencies:** Shared harness.
- **Integration role:** Upper-bound numeric validation coverage.
- **Risks / study notes:** Clarifies that this value is treated invalid even if platform integer widths vary.

### `sources/base-system/shadow/tests/usertools/01/15_useradd_specified_large_UID.test`
- **Purpose:** Accept very large but valid UID (`2147483647`).
- **Important symbols/config:** `useradd -u 2147483647 test1`; full file diffs.
- **Dependencies:** Shared harness.
- **Integration role:** Confirms high-end accepted UID boundary in this fixture.
- **Risks / study notes:** Boundary assumptions may differ across builds/configs; fixture defines expected behavior here.

### `sources/base-system/shadow/tests/usertools/01/16_useradd_add_user_to_multiple_groups.test`
- **Purpose:** Add new user with explicit primary + multiple supplementary groups.
- **Important symbols/config:** `useradd test1 -g nogroup -G src,daemon,bin`.
- **Dependencies:** Shared harness.
- **Integration role:** Verifies multi-group membership writes in `/etc/group` and `/etc/gshadow`.
- **Risks / study notes:** Order of group members in files can matter for strict fixture comparison.

### `sources/base-system/shadow/tests/usertools/01/16_useradd_add_user_to_one_group.test`
- **Purpose:** Add user to one supplementary group.
- **Important symbols/config:** `useradd test1 -G src`.
- **Dependencies:** Shared harness.
- **Integration role:** Minimal supplemental-group path; useful contrast with multi-group case.
- **Risks / study notes:** Primary group is implicit/default; can expose default-policy drift.

### `sources/base-system/shadow/tests/usertools/01/17_useradd_create_homedir.test`
- **Purpose:** Validate home directory creation and skeleton population with `--create-home`.
- **Important symbols/config:** Reuses expected account DB from `01_useradd_add_user/*`; checks `/home/test1` exists; `diff -rauN /etc/skel /home/test1`; cleanup via `rm -rf`.
- **Dependencies:** Shared harness + filesystem `diff`.
- **Integration role:** Covers home filesystem side effects separate from account DB changes.
- **Risks / study notes:** Sensitive to `/etc/skel` content and metadata differences in test environment.

### `sources/base-system/shadow/tests/usertools/01/18_userdel_remove_homedir.test`
- **Purpose:** Verify `userdel --remove` deletes account and home.
- **Important symbols/config:** Captures `userdel` stderr and diffs expected message; final DB should match baseline `config/etc/*`; checks `/home/test1` absent.
- **Dependencies:** Shared harness + `diff`.
- **Integration role:** End-to-end removal semantics including filesystem cleanup.
- **Risks / study notes:** Message assertion may break on benign wording changes.

### `sources/base-system/shadow/tests/usertools/01/19_userdel_delete_user_in_group.test`
- **Purpose:** Delete user that belongs to supplementary groups.
- **Important symbols/config:** `useradd test1 -G daemon,bin` then `userdel test1`; expects baseline DB restoration.
- **Dependencies:** Shared harness.
- **Integration role:** Ensures user membership is removed from group/gshadow on deletion.
- **Risks / study notes:** Good guard against orphaned group members.

### `sources/base-system/shadow/tests/usertools/01/20_usermod_change_homedir.test`
- **Purpose:** Change home path without moving/creating directories.
- **Important symbols/config:** `useradd -m`, then `usermod --home /home/test1.new`; asserts new dir not created, old dir remains; after `userdel` old home still exists, then manual cleanup.
- **Dependencies:** Shared harness + filesystem checks.
- **Integration role:** Distinguishes metadata-only home path update from move behavior.
- **Risks / study notes:** Explicitly documents that `usermod --home` alone is non-destructive to existing home content.

### `sources/base-system/shadow/tests/usertools/01/21_usermod_change_and_move_homedir.test`
- **Purpose:** Change and move home directory with `-m`.
- **Important symbols/config:** `useradd -m`; `usermod -m --home /home/test1.new`; expects old path removed/new exists; `userdel --remove` message diff reused from test 18.
- **Dependencies:** Shared harness + `diff`.
- **Integration role:** Covers combined metadata + filesystem migration path.
- **Risks / study notes:** Reusing test-18 message fixture couples tests to identical `userdel` stderr output.

### `sources/base-system/shadow/tests/usertools/01/22_usermod_new_groups.test`
- **Purpose:** Replace supplementary groups list via `usermod -G`.
- **Important symbols/config:** Start with plain user, then set groups `nogroup,daemon,src`.
- **Dependencies:** Shared harness.
- **Integration role:** Validates that `-G` defines new set (not additive).
- **Risks / study notes:** Group set replacement semantics are easy regression point against `-a -G`.

### `sources/base-system/shadow/tests/usertools/01/23_usermod_add_groups.test`
- **Purpose:** Append supplementary groups with `usermod -a -G`.
- **Important symbols/config:** Initial `-G bin` at creation; then append `nogroup,daemon,src`.
- **Dependencies:** Shared harness.
- **Integration role:** Confirms additive group mutation preserves previous memberships.
- **Risks / study notes:** Directly contrasts with test 24 behavior (replacement).

### `sources/base-system/shadow/tests/usertools/01/24_usermod_new_groups_remove_old_groups.test`
- **Purpose:** Ensure `usermod -G` removes previous supplementary groups when not using `-a`.
- **Important symbols/config:** Starts with `bin`, then sets `nogroup,daemon,src`; expected group/gshadow must drop `bin`.
- **Dependencies:** Shared harness.
- **Integration role:** Regression test for destructive group-set semantics.
- **Risks / study notes:** Critical for admin expectation around `-G` vs `-a -G`.

### `sources/base-system/shadow/tests/usertools/01/25_useradd_specified_large_UID2.test`
- **Purpose:** Accept near-maximum UID (`4294967294`).
- **Important symbols/config:** `useradd -u 4294967294 test1`; validates DB files.
- **Dependencies:** Shared harness.
- **Integration role:** High-bound acceptance test complementing invalid `4294967295/4294967296`.
- **Risks / study notes:** Boundary behavior tied to shadow’s UID type limits.

### `sources/base-system/shadow/tests/usertools/01/26_useradd_UID_-1.test`
- **Purpose:** Reject UID `4294967295` (commonly interpreted as unsigned `-1` sentinel).
- **Important symbols/config:** Captures message, expects status `3` and exact invalid-ID text.
- **Dependencies:** Shared harness.
- **Integration role:** Defines final upper boundary and reserved-value rejection.
- **Risks / study notes:** Together with tests 14 and 25, this triangulates accepted UID range and sentinel handling.

