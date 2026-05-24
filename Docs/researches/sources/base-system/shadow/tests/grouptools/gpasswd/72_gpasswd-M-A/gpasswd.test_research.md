# Research: sources/base-system/shadow/tests/grouptools/gpasswd/72_gpasswd-M-A/gpasswd.test

Source group: `group-006008-1198b73a2f9f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/grouptools/gpasswd/72_gpasswd-M-A/config.txt`

**Purpose**
- Scenario fixture notes for a `gpasswd` test case focused on replacing group members/admins (`-M` and `-A`).
- Documents expected credential/setup assumptions for the test environment.

**Important symbols / configuration**
- Commented credentials:
  - `root password: rootF00barbaz`
  - `myuser password: myuserF00barbaz`
- Explicit precondition:
  - `user foo, in group users`
- `# no testsuite password` suggests this case does not rely on a global test-suite password prompt path.

**Dependencies**
- Consumed indirectly by test harness/config helpers (`common/config.sh`) that stage account/group files.
- Depends on pre-created users/groups in the test image (`root`, `myuser`, `foo`, `users`).

**Integration role**
- Serves as human-readable/environment contract for `gpasswd.test`; likely paired with fixture files under `config/` and `data/`.

**Risks**
- Credential assumptions are brittle if upstream defaults/users differ.
- If `foo` is missing or not in `users`, downstream assertions on group state may fail for setup reasons, not `gpasswd` behavior.

**Study notes**
- Treat as declarative precondition metadata, not executable config.
- Cross-check with generated `/etc/{group,gshadow}` fixtures when failures occur.

---

## `sources/base-system/shadow/tests/grouptools/gpasswd/72_gpasswd-M-A/gpasswd.test`

**Purpose**
- End-to-end regression test verifying `gpasswd` can atomically set:
  - member list via `-M root,daemon`
  - admin list via `-A root,bin`
  - target group `users`

**Important symbols / configuration**
- `set -e`: fail fast on command errors.
- Harness imports:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle functions:
  - `save_config`, `change_config`, `restore_config`
  - `log_start`, `log_status`
- Safety trap:
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0` (restores system files even on failure).
- Core command under test:
  - `gpasswd -M root,daemon -A root,bin users`
- File integrity assertions via `compare_file.pl` against:
  - `/etc/passwd` (expected unchanged)
  - `/etc/group`
  - `/etc/shadow` (expected unchanged)
  - `/etc/gshadow`

**Dependencies**
- Shadow test harness shell libs and Perl comparator script.
- Requires `gpasswd` binary and permissions sufficient to modify group databases in test context.
- Relies on fixture snapshots under `config/` and `data/`.

**Integration role**
- Validates `gpasswd` behavior within repository-wide grouptools suite, including side-effect boundaries (only group/gshadow should change).

**Risks**
- Environment-sensitive: if test isolation fails, it can mutate real `/etc/*`.
- Assumes deterministic ordering/format in output files; comparator may fail on benign formatting differences.
- Trap on `EXIT` (`0`) is robust, but manual interruption behavior depends on shell semantics and harness implementation.

**Study notes**
- Strong signal test because it checks both positive mutation (`group`,`gshadow`) and non-mutation (`passwd`,`shadow`).
- When debugging, first inspect fixture deltas in `data/group` and `data/gshadow` vs actual post-command outputs.

