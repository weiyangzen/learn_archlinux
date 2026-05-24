# Research: sources/base-system/shadow/tests/usertools/01/04_userdel_delete_user_with_non_unique_UID/gshadow

Source group: `group-007280-f6571edf2baf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/01/04_userdel_delete_user_with_non_unique_UID/group`
- **Purpose**: Seed `group` database for a `userdel` test case; provides baseline system groups plus a per-user primary group `test1:x:4242:`.
- **Important symbols/config**: Standard `name:passwd:GID:members` format; `test1` group has no listed members (common for a primary group).
- **Dependencies**: Consumed with `passwd`, `shadow`, and `gshadow` fixtures by shadow test harness; behavior depends on libc/NSS parsing of flat files.
- **Integration role**: Lets the test verify whether deleting user `test1` also cleans/removes related group entries depending on tool options.
- **Risks**: Fixture title says “non-unique UID,” but this file alone does not encode UID semantics; correctness depends on matching conditions in companion files or test driver logic.
- **Study notes**: Check post-test expectations for `test1` group removal vs retention, especially if user-private-groups behavior is being exercised.

### FILE: `sources/base-system/shadow/tests/usertools/01/04_userdel_delete_user_with_non_unique_UID/gshadow`
- **Purpose**: Secure group metadata companion for `group`; includes `test1:!::` entry.
- **Important symbols/config**: `name:passwd:admins:members`; `!` indicates locked/disabled group password.
- **Dependencies**: Must stay in sync with `group`; shadow-utils group/user tools typically update both files atomically in tests.
- **Integration role**: Verifies `userdel`/related cleanup doesn’t leave orphaned `gshadow` rows when account/group changes occur.
- **Risks**: Any mismatch with `group` (missing or extra entries) can cause failures unrelated to target behavior.
- **Study notes**: After deletion flow, validate `test1` consistency across both `group` and `gshadow`.

### FILE: `sources/base-system/shadow/tests/usertools/01/04_userdel_delete_user_with_non_unique_UID/passwd`
- **Purpose**: Seed account database with normal system users and target account `test1:x:4242:4242::/home/test1:/bin/sh`.
- **Important symbols/config**: `name:passwd:UID:GID:GECOS:home:shell`; `test1` uses UID/GID 4242 and `/bin/sh`.
- **Dependencies**: Primary input for `userdel`; GID 4242 links to `group` fixture’s `test1` group.
- **Integration role**: Central record expected to be removed by `userdel`; drives identity resolution and ownership semantics in test environment.
- **Risks**: Despite directory name “non-unique UID,” this snapshot shows UID 4242 unique; non-unique condition may be injected elsewhere. If not, test intent may drift.
- **Study notes**: Confirm whether harness adds a second UID-4242 user at runtime; otherwise this fixture appears to test normal deletion.

### FILE: `sources/base-system/shadow/tests/usertools/01/04_userdel_delete_user_with_non_unique_UID/shadow`
- **Purpose**: Password-aging/authentication companion to `passwd`; includes locked `test1` password entry.
- **Important symbols/config**: `name:passwd:lastchg:min:max:warn:inactive:expire:reserved`; `test1:!:@TODAY@:0:99999:7:::` uses placeholder `@TODAY@`.
- **Dependencies**: Requires harness templating/substitution for `@TODAY@`; parsed alongside `passwd`.
- **Integration role**: Ensures account deletion path updates/removes secure credential row for `test1`.
- **Risks**: If `@TODAY@` substitution fails, parser/tool behavior may break before deletion logic is tested.
- **Study notes**: Verify preprocessing step that materializes `@TODAY@`; confirm expected removal of `test1` from `shadow` after test action.

