# Research: sources/base-system/shadow/tests/usertools/userdel/07_userdel_usergroup_not_primary/userdel.test

Source group: `group-008001-349480820edf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/userdel/07_userdel_usergroup_not_primary/config.txt`

- **Purpose**
  - Declares the test scenario: user `foo` appears in group `users` via `/etc/group`, and does **not** have a same-named private group as primary.
- **Important symbols/configuration**
  - Text fixture statement: `user foo, in group users according to /etc/group only`.
  - This implies a setup where group membership exists, but no `foo` group should be considered removable as “user group”.
- **Dependencies**
  - Consumed by the surrounding test harness (likely through `change_config` from common scripts), not directly executable.
- **Integration role**
  - Provides the semantic input that `userdel.test` validates against expected `data/*` outputs.
- **Risks**
  - If fixture parsing/setup logic changes, this plain-language config could become ambiguous or misapplied.
  - If baseline `data/group` is stale, test intent and assertions can drift apart.
- **Study notes**
  - Key behavior under test: deleting a user must not remove unrelated/non-eponymous groups.

---

### FILE: `sources/base-system/shadow/tests/usertools/userdel/07_userdel_usergroup_not_primary/userdel.test`

- **Purpose**
  - Regression test ensuring `userdel foo` removes the account entries but does **not** remove a group that is not the user’s own eponymous primary group.
- **Important symbols/configuration**
  - `set -e`: abort on first command failure.
  - `log_start`, `log_status`: structured test logging.
  - `save_config` / `change_config` / `restore_config`: fixture lifecycle management.
  - `trap '... restore_config' 0`: guarantees cleanup and failure status on exit unless cleared.
  - `userdel foo 2>tmp/userdel.out`: captures stderr for exact comparison.
  - `diff -au data/userdel.out tmp/userdel.out`: validates expected diagnostic output.
  - `compare_file.pl data/{passwd,group,shadow,gshadow} /etc/...`: asserts full file-state correctness.
- **Dependencies**
  - Shell runtime (`/bin/sh`), `userdel`, `diff`, `cat`, `rm`.
  - Shared harness files: `../../../common/config.sh`, `../../../common/log.sh`, `../../../common/compare_file.pl`.
  - Test fixtures: `data/userdel.out`, `data/passwd`, `data/group`, `data/shadow`, `data/gshadow`.
- **Integration role**
  - Part of Shadow’s `usertools/userdel` suite; validates account/group DB mutation behavior and stderr contract after deletion.
- **Risks**
  - Highly sensitive to exact stderr text (`diff` on output), so harmless message wording changes can fail test.
  - Compares whole account files; unrelated formatting/order differences can trigger failures.
  - Relies on proper trap/cleanup flow; premature script interruption outside normal shell behavior could leave modified config.
- **Study notes**
  - The test checks both **behavioral side effects** (system files) and **user-facing diagnostics**.
  - This is a negative-removal case: confirms group retention when group naming/primary-group conditions do not justify deletion.

