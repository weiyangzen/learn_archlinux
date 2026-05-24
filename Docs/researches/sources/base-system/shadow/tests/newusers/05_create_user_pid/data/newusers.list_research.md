# Research: sources/base-system/shadow/tests/newusers/05_create_user_pid/data/newusers.list

Source group: `group-006617-5c12e20cb3e8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/newusers/05_create_user_pid/data/group`
- **Purpose**: Group database fixture for the `newusers` test case; defines pre-existing system groups plus target group `foo` (`GID 4242`).
- **Important symbols/configuration**:
  - Standard `/etc/group` format: `name:passwd_placeholder:gid:members`.
  - `foo:x:4242:` establishes the primary group expected for the created user.
- **Dependencies**:
  - Must align with `passwd` (`foo` uses primary GID `4242`).
  - Must align with `gshadow` entries for all listed groups.
- **Integration role**: Provides deterministic group state so test logic can validate user creation without also creating/changing unrelated groups.
- **Risks**:
  - Debian-specific baseline accounts/groups may reduce portability across distros if test assumes exact list.
  - Hardcoded IDs can collide if reused in other fixtures.
- **Study notes**: `x` here indicates shadowed group passwords (actual secure data in `gshadow`).

## FILE: `sources/base-system/shadow/tests/newusers/05_create_user_pid/data/gshadow`
- **Purpose**: Secure group database counterpart to `group` fixture.
- **Important symbols/configuration**:
  - `/etc/gshadow` format: `group:passwd:admins:members`.
  - Most groups use `*` (locked/no direct group password); `crontab` and `Debian-exim` use `x`.
  - `foo:*::` matches group `foo` with no admins/members listed.
- **Dependencies**:
  - One-to-one group name coverage with `group` file.
- **Integration role**: Ensures shadow-group consistency checks pass when `newusers` updates account databases.
- **Risks**:
  - Mismatch between `group` and `gshadow` entries can cause test failures unrelated to target behavior.
- **Study notes**: Presence/format consistency is likely more important here than specific password marker choice.

## FILE: `sources/base-system/shadow/tests/newusers/05_create_user_pid/data/newusers.list`
- **Purpose**: Input payload consumed by `newusers` for this test.
- **Important symbols/configuration**:
  - Line format: `login:password:uid:gid:gecos:home:shell`.
  - `foo:fooPass:4242::User Foo - Gecos Field::/bin/sh`
    - Explicit UID `4242`.
    - Empty GID/home fields imply defaults/derived behavior by `newusers`.
- **Dependencies**:
  - Expected to map to existing group `foo`/GID `4242` in fixtures.
  - Drives expected entries in `passwd` and `shadow`.
- **Integration role**: Primary test stimulus; all other files represent resulting account database state.
- **Risks**:
  - Plaintext password in input is test-only; real behavior depends on hashing policy/config.
  - Empty fields can be sensitive to implementation defaults.
- **Study notes**: This single record isolates one-user creation behavior.

## FILE: `sources/base-system/shadow/tests/newusers/05_create_user_pid/data/passwd`
- **Purpose**: Expected `/etc/passwd` state including newly created user `foo`.
- **Important symbols/configuration**:
  - `foo:x:4242:4242:User Foo - Gecos Field::/bin/sh`
  - `x` indicates password stored in `/etc/shadow`.
  - Empty home directory field for `foo` matches empty home input/default handling.
- **Dependencies**:
  - UID/GID must match `newusers.list`, `group`, and `shadow`.
  - Username set must remain consistent with shadow entries.
- **Integration role**: Output oracle for identity/account metadata after `newusers` run.
- **Risks**:
  - Assumes specific defaulting behavior (especially home field).
  - Baseline account list may differ by environment if test is not fully sandboxed.
- **Study notes**: Focus validation on `foo` line and cross-file UID/GID consistency.

## FILE: `sources/base-system/shadow/tests/newusers/05_create_user_pid/data/shadow`
- **Purpose**: Expected `/etc/shadow` state for password and aging data, including `foo`.
- **Important symbols/configuration**:
  - `foo:@PASS_DES fooPass@:@TODAY@:0:99999:7:::`
  - `@PASS_DES fooPass@` appears to be a test-harness token for expected hash output.
  - `@TODAY@` token indicates dynamic current-day substitution for last-change field.
- **Dependencies**:
  - Must align with `passwd` user set.
  - Depends on test framework macro expansion (`@PASS_DES...@`, `@TODAY@`).
- **Integration role**: Verifies password transformation and aging metadata behavior during user creation.
- **Risks**:
  - Hash algorithm/token expectations can break if crypt defaults/policy change.
  - Date token handling is time-sensitive if harness substitution fails.
- **Study notes**: This file captures the most behavior-specific assertions (hashing + timestamp), not just static account presence.

