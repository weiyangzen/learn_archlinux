# Research: sources/base-system/shadow/tests/grouptools/gpasswd/59_gpasswd_remove_user_from_group-not_group_member/gpasswd.test

Source group: `group-005969-e796a7f73419`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/59_gpasswd_remove_user_from_group-not_group_member/config.txt`

**Purpose**
Defines the initial account/group fixture for a `gpasswd -d` edge case where the target user is **not** a member of the group being modified.

**Important Symbols / Configuration**
- Comments document test credentials:
  - root password: `rootF00barbaz`
  - myuser password: `myuserF00barbaz`
- Fixture statement: `user foo, in group users` (human-readable scenario marker, not shell syntax).

**Dependencies**
- Consumed indirectly by the test harness utilities (`change_config`/fixture setup from shared scripts).
- Relies on expected `config/etc/*` and `data/*` files existing in this test directory layout.

**Integration Role**
- Provides baseline state so `gpasswd.test` can validate that removing a non-member does not corrupt account databases.

**Risks / Observations**
- The fixture text and test command should be checked for consistency with expected group membership logic.
- Human-readable line is not machine-validated by itself; correctness depends on accompanying fixture files.

**Study Notes**
- In this suite, `config.txt` is mostly documentation of scenario intent; authoritative state is usually in `config/etc/{passwd,group,shadow}` and `data/gshadow`.

---

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/59_gpasswd_remove_user_from_group-not_group_member/gpasswd.test`

**Purpose**
Executes and validates the behavior of `gpasswd -d foo users` for the “user not group member” path, then verifies system account files remain as expected.

**Important Symbols / Configuration**
- `set -e`: immediate failure on command errors.
- Shared harness imports:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle calls:
  - `save_config` → `change_config` → command under test → `restore_config`
- Failure trap:
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0`
- File integrity checks:
  - `compare_file.pl` against `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.

**Dependencies**
- External commands/scripts: `gpasswd`, `compare_file.pl`, `log_start/log_status`, `save_config/change_config/restore_config`.
- Requires permission/context to manipulate and read `/etc/*` test copies (likely sandboxed by test harness).

**Integration Role**
- One regression test in shadow’s grouptools suite, validating correctness and non-destructive behavior of group membership modification paths.
- Ensures post-operation database files match expected golden files.

**Risks / Observations**
- Echo text says `group bin` while command is `gpasswd -d foo users`; likely stale message typo.
- Log text “remove an user to a group” is grammatically off; harmless but can reduce clarity.
- If `gpasswd -d` semantics differ by distro/build, strict file compares can fail despite functionally acceptable behavior.

**Study Notes**
- This test is primarily a **state-diff verification** pattern: run one command, then compare all auth DB files.
- Investigate sibling test cases for true-member removal vs non-member removal to confirm expected exit code and whether file deltas should be none/minimal.

