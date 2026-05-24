# Research: sources/base-system/shadow/tests/split_groups/10_groupdel_no_split_group_already_split/groupdel.test

Source group: `group-006937-c4491adfdc92`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/split_groups/10_groupdel_no_split_group_already_split/config.txt`
- **Purpose**: Test fixture metadata for the scenario where user `foo` exists and belongs to `users`, used by a `groupdel` negative-path test.
- **Important symbols/config**:
  - Commented credential notes (`root`, `myuser`) indicate expected test environment accounts.
  - `user foo, in group users` is the key precondition for the test case.
- **Dependencies**: Consumed indirectly by the test harness setup logic (`change_config`/fixture staging from shared scripts).
- **Integration role**: Documents and anchors the initial identity/group state that should make `groupdel foo` fail when split-group behavior is configured.
- **Risks**:
  - Human-readable format is not machine-validated here; drift between this note file and actual fixture files (`config/etc/*`) can confuse debugging.
- **Study notes**:
  - Cross-check this description against actual `config/etc/group` and `config/etc/passwd` fixture contents when triaging failures.

## `sources/base-system/shadow/tests/split_groups/10_groupdel_no_split_group_already_split/groupdel.test`
- **Purpose**: Regression test ensuring `groupdel foo` fails in a split-groups context when `MAX_MEMBERS_PER_GROUP=0` (as described in `log_start`).
- **Important symbols/config**:
  - `set -e`: fail-fast shell behavior.
  - `save_config` / `change_config` / `restore_config`: shared harness lifecycle for system file staging.
  - `trap '... restore_config' 0`: guarantees cleanup and failure logging on exit.
  - Expected exit status: `10` (`test "$status" = "10"`).
  - Error output must match fixture: `diff -au data/groupdel.err tmp/groupdel.err`.
  - Postcondition: `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` unchanged via `compare_file.pl`.
- **Dependencies**:
  - Shared scripts: `../../common/config.sh`, `../../common/log.sh`, `../../common/compare_file.pl`.
  - System tools: `groupdel`, `diff`, `cat`, `rm`, POSIX shell.
  - Fixture files under `config/etc/*` and `data/groupdel.err`.
- **Integration role**: Part of `shadow` split-groups tests; validates failure semantics and non-modification guarantees for account databases on failed group deletion.
- **Risks**:
  - Exit code `10` and exact stderr text may vary across implementations/build options, making portability brittle.
  - Assumes test harness has permission/isolation to compare and temporarily replace `/etc/*`-style files.
  - `set -e` plus manual status capture is careful here, but future edits could accidentally short-circuit intended negative-test flow.
- **Study notes**:
  - Inspect `data/groupdel.err` for the precise expected diagnostic contract.
  - Inspect `change_config` in `../../common/config.sh` to confirm exactly how `MAX_MEMBERS_PER_GROUP` is applied.
  - This case explicitly tests both error signaling and absence of side effects, which is important for safe account-management tooling.

