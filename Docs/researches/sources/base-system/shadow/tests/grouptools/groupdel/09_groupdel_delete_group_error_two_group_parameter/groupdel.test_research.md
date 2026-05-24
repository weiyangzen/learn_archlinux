# Research: sources/base-system/shadow/tests/grouptools/groupdel/09_groupdel_delete_group_error_two_group_parameter/groupdel.test

Source group: `group-006149-70705eb6dd90`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/groupdel/09_groupdel_delete_group_error_two_group_parameter/config.txt`

**Purpose**
- Defines fixture assumptions for this test case: user credentials context and baseline account/group state.
- Documents that `foo` exists as a user and belongs to `users`, which helps verify no unintended account/group mutations after a failing `groupdel` invocation.

**Important symbols / configuration**
- Commented credential notes:
  - root password: `rootF00barbaz`
  - myuser password: `myuserF00barbaz`
- State note: `user foo, in group users`.

**Dependencies**
- Consumed indirectly by the test harness (`save_config`, `change_config`, `restore_config`) from shared scripts.
- Depends on expected fixture layout under `config/etc/*` matching system files for later comparisons.

**Integration role**
- Serves as declarative scenario metadata for `groupdel.test`.
- Aligns with the test’s final invariant checks (`/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` unchanged).

**Risks**
- If fixture comments drift from actual seeded state, test intent becomes misleading.
- Human-readable notes are not machine-validated here; correctness relies on external harness behavior.

**Study notes**
- Treat this file as scenario context, not executable logic.
- Correlate its state notes with `config/etc/*` snapshots when debugging failures.

---

### FILE: `sources/base-system/shadow/tests/grouptools/groupdel/09_groupdel_delete_group_error_two_group_parameter/groupdel.test`

**Purpose**
- Validates `groupdel` rejects being called with two group parameters (`groupdel foo bar`) and does not modify account databases.

**Important symbols / configuration**
- `set -e`: fail-fast behavior for unexpected command success/failure patterns.
- Harness imports:
  - `. ../../../common/config.sh`
  - `. ../../../common/log.sh`
- Lifecycle helpers:
  - `save_config`, `change_config`, `restore_config`
  - `log_start`, `log_status`
- Exit trap:
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0` ensures cleanup/reporting on any premature exit.
- Expected error semantics:
  - Captures non-zero exit status into `status`.
  - Requires `status == 2`.
  - Verifies stderr against golden file `data/groupdel.err` via `diff -au`.
- State integrity checks:
  - `compare_file.pl` compares fixture `config/etc/{passwd,group,shadow,gshadow}` with live `/etc/*`.

**Dependencies**
- Shell environment (`/bin/sh`) and standard utilities (`diff`, `cat`, `rm`, `test`).
- Shadow test framework scripts and Perl comparator `../../../common/compare_file.pl`.
- Golden stderr file at `data/groupdel.err`.
- Writable temp path `tmp/groupdel.err`.

**Integration role**
- Negative CLI-argument test in shadow’s `groupdel` suite.
- Enforces both API contract (exit code + diagnostic output) and transactional safety (no file mutations on usage error).

**Risks**
- Exit code assumption (`2`) may be platform/build dependent if `groupdel` behavior changes.
- Exact stderr diff is brittle to wording/format/localization changes.
- `set -e` + manual `&& exit 1 || { ... }` pattern is subtle; future edits can accidentally alter control flow.
- Requires privileged or controlled test environment where `/etc/*` is redirected/sandboxed by harness.

**Study notes**
- This test is primarily about argument validation and non-destructive failure behavior.
- When triaging failures, separate:
  1. behavioral mismatch (exit code/output),
  2. environment/harness setup issues (`change_config` isolation),
  3. fixture drift (`config/etc/*` vs expected runtime state).

