# Research: sources/base-system/shadow/tests/grouptools/gpasswd/48_gpasswd_change_admin_list/gpasswd.test

Source group: `group-005926-406c7b179a6b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/grouptools/gpasswd/48_gpasswd_change_admin_list/config.txt`

**Purpose**
Defines the initial account/group assumptions for this test scenario: a normal user (`foo`) exists and is in `users`, with commented credential hints for test environments.

**Important symbols / configuration**
- Commented passwords:
  - `root` / `rootF00barbaz`
  - `myuser` / `myuserF00barbaz`
- Scenario statement: `user foo, in group users`
- “no testsuite password” indicates this case does not rely on a global test password variable.

**Dependencies**
- Consumed indirectly by shared test harness logic (`change_config` / setup scripts) rather than executed itself.
- Must align with expected fixture files under `config/etc/*` and `data/*`.

**Integration role**
Acts as human-readable and/or harness-readable scenario metadata for the `gpasswd` admin-list mutation test case.

**Risks**
- Comments can drift from real fixture state, causing misleading debugging.
- Credential notes in repo fixtures may be sensitive in other contexts (even if test-only).

**Study notes**
- Verify how `common/config.sh` parses or uses this file (if at all) before assuming it is authoritative setup input vs documentation.

---

### `sources/base-system/shadow/tests/grouptools/gpasswd/48_gpasswd_change_admin_list/gpasswd.test`

**Purpose**
Validates that `gpasswd -A "" users` correctly clears the admin list for group `users` (transition from one admin to zero), without unintended changes to other account databases.

**Important symbols / configuration**
- `set -e`: aborts on first failing command.
- `log_start`, `log_status`: standardized test logging.
- `save_config` / `restore_config` / `change_config`: fixture lifecycle.
- Exit trap:
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0` ensures cleanup and failure logging on early exit.
  - Cleared at end via `trap '' 0` after success.
- Core action: `gpasswd -A "" users`
- Assertions via `compare_file.pl` against:
  - `/etc/passwd` vs `config/etc/passwd`
  - `/etc/group` vs `config/etc/group`
  - `/etc/shadow` vs `config/etc/shadow`
  - `/etc/gshadow` vs `data/gshadow`

**Dependencies**
- Shell + `gpasswd` binary from shadow suite.
- Shared scripts:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
  - `../../../common/compare_file.pl`
- Writable/isolated `/etc/*` test context provided by harness.

**Integration role**
A regression-style functional test inside shadow’s grouptools tests, ensuring admin-list updates affect `gshadow` as expected while preserving unrelated account files.

**Risks**
- Requires strong isolation; accidental execution on a real system `/etc` would be dangerous.
- Exact-file comparison is brittle to benign formatting/order differences if fixtures are not normalized.
- Trap uses EXIT (`0`) for both success and failure paths; correctness depends on explicit trap reset at end.

**Study notes**
- The test name says “(1 -> 0 groups)” but behavior is “admins for one group reduced to none”; wording may be slightly ambiguous.
- Most likely expected mutation is limited to `/etc/gshadow`; unchanged checks on passwd/group/shadow are guardrails against collateral edits.

