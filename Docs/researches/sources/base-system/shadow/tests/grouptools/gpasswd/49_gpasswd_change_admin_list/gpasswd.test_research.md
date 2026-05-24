# Research: sources/base-system/shadow/tests/grouptools/gpasswd/49_gpasswd_change_admin_list/gpasswd.test

Source group: `group-005930-6b25d335e04e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config.txt`
**Purpose**
- Documents fixture credentials and initial account/group state for this test case.

**Important symbols / configuration**
- Comments note known passwords for:
  - `root` (`rootF00barbaz`)
  - `myuser` (`myuserF00barbaz`)
- Declares initial identity state: `user foo, in group users`.
- “no testsuite password” indicates the broader harness password mechanism is intentionally unused here.

**Dependencies**
- Consumed indirectly by the shadow test harness setup (`change_config`/fixture loading in the test script), not by direct parsing in this file itself (based on provided snippet).

**Integration role**
- Serves as human-readable scenario metadata for the `49_gpasswd_change_admin_list` case so the expected `gpasswd -A "" users` behavior runs against a known baseline.

**Risks**
- Credential strings are plaintext (acceptable for test fixtures, unsafe if mistaken for production data).
- If fixture loader behavior changes, these comments may drift from actual runtime setup.

**Study notes**
- Useful as quick context before reading expected file snapshots under `config/etc/*` and `data/gshadow`.
- Confirms this case is about admin-list mutation, not member-list or password authentication flow.

---

## `gpasswd.test`
**Purpose**
- Validates that `gpasswd` can clear a group’s admin list (`2 -> 0 admins`) using `gpasswd -A "" users`.

**Important symbols / configuration**
- `set -e`: fail fast on command errors.
- Sources shared harness helpers:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle/harness calls:
  - `save_config`, `change_config`, `restore_config`
  - `log_start`, `log_status`
- Failure trap:
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0`
- Core operation:
  - `gpasswd -A "" users`
- Assertions via snapshot comparison:
  - `compare_file.pl` against `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`
  - Expected gshadow snapshot: `data/gshadow`

**Dependencies**
- Shell environment with permission to modify system account DB files in test context.
- External scripts/utilities: `config.sh`, `log.sh`, `compare_file.pl`, and working `gpasswd`.
- Fixture trees under `config/` and `data/`.

**Integration role**
- One numbered case in `shadow` grouptools/gpasswd regression coverage.
- Ensures admin-list updates do not introduce unintended changes across passwd/group/shadow and that only gshadow state reflects intended admin removal.

**Risks**
- Direct interaction with `/etc/*` makes cleanup correctness critical; trap/restore mitigates but failure in restore path could taint environment.
- Test title says “list of members” in echo text, but command uses `-A` (admins); wording mismatch could confuse maintenance.
- Assumes deterministic file ordering/formatting for `compare_file.pl`; platform/tool differences could cause brittle failures.

**Study notes**
- Good example of harness pattern: save -> mutate -> compare multiple auth DB files -> restore.
- The strongest signal of expected behavior is the dedicated `data/gshadow` oracle; other files are checked for no-op drift.

