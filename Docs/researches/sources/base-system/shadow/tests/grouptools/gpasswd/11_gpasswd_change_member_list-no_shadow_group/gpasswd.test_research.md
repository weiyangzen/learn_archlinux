# Research: sources/base-system/shadow/tests/grouptools/gpasswd/11_gpasswd_change_member_list-no_shadow_group/gpasswd.test

Source group: `group-005786-662faf7bb243`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/11_gpasswd_change_member_list-no_shadow_group/config.txt`

**Purpose**
- Declares the test fixture context for a `gpasswd` member-list update scenario where shadow-group handling is relevant (`no_shadow_group` case).
- Documents available credentials and the initial identity state: `foo` is in group `users`.

**Important symbols / configuration**
- Commented credentials:
- `root` password: `rootF00barbaz`
- `myuser` password: `myuserF00barbaz`
- Fixture note: `user foo, in group users`

**Dependencies**
- Consumed indirectly by the surrounding test harness via `change_config`/config setup logic in shared scripts.

**Integration role**
- Serves as human-readable fixture metadata paired with expected output files in the same test directory (`data/group`, `data/gshadow`, etc.).
- Helps explain why `gpasswd -M foo users` should reduce members from 2 to 1.

**Risks**
- Password comments can become stale if shared test credentials change elsewhere.
- If fixture assumptions drift (e.g., initial group membership), test intent becomes misleading even if script still runs.

**Study notes**
- This file is descriptive, not executable; actual enforcement of state happens through common test setup scripts and comparison artifacts.

---

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/11_gpasswd_change_member_list-no_shadow_group/gpasswd.test`

**Purpose**
- End-to-end regression test verifying `gpasswd -M foo users` correctly rewrites group membership in a no-shadow-group scenario, with full system-file validation.

**Important symbols / configuration**
- `set -e`: abort on first failing command.
- `log_start` / `log_status`: standardized test lifecycle logging.
- `save_config`, `change_config`, `restore_config`: harness hooks for snapshot/apply/rollback of system config.
- Trap on exit (`trap ... 0`): marks failure by default and restores config unless cleared at success.
- Core operation: `gpasswd -M foo users`.
- Assertions:
- compare `/etc/passwd` with `config/etc/passwd`
- compare `/etc/group` with `data/group`
- compare `/etc/shadow` with `config/etc/shadow`
- compare `/etc/gshadow` with `data/gshadow`

**Dependencies**
- `../../../common/config.sh`
- `../../../common/log.sh`
- `../../../common/compare_file.pl`
- System tools/files: `gpasswd`, `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`

**Integration role**
- Part of shadow’s grouptools test suite validating side effects of `gpasswd` against expected fixture files.
- Ensures not only group/gshadow changes but also that unrelated auth files remain unchanged (`passwd`, `shadow` checks).

**Risks**
- Requires privileged/system-level file manipulation context; brittle outside controlled test environments.
- Direct dependence on exact file contents can fail from environment noise (format/order differences).
- Exit trap logic is correct but subtle; accidental edits can break cleanup guarantees.

**Study notes**
- Good pattern for destructive-account tests: save state, apply fixture, execute command, assert all relevant files, always restore.
- The test name (“2 -> 1 group”) implies initial fixture has two members; verify `data/group` encodes that transition when tracing failures.

