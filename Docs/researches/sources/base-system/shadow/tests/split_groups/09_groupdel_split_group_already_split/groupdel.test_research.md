# Research: sources/base-system/shadow/tests/split_groups/09_groupdel_split_group_already_split/groupdel.test

Source group: `group-006934-6c70f3252632`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [config.txt](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/split_groups/09_groupdel_split_group_already_split/config.txt)
- **Purpose**: Human-readable test fixture notes for the split-group deletion scenario.
- **Important symbols/configuration**:
  - States no testsuite password is set.
  - Documents known passwords for `root` and `myuser` (likely for manual/debug access in the test environment).
  - Declares: `user foo, in group users` as the core identity/group setup assumption.
- **Dependencies**: Indirectly depends on the harness files that apply fixtures (`change_config` in the test script); this file itself is metadata, not executable logic.
- **Integration role**: Serves as scenario context for `groupdel.test`; helps explain expected account/group state before deletion.
- **Risks**:
  - If fixture reality diverges from these comments, debugging may be misleading.
  - Plaintext password hints are acceptable in test data but risky if reused outside isolated test environments.
- **Study notes**:
  - Treat this as documentation, not an authoritative source of applied config.
  - Correlate with actual `config/etc/*` and `data/*` files for true expected state.

### FILE: [groupdel.test](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/split_groups/09_groupdel_split_group_already_split/groupdel.test)
- **Purpose**: Regression/integration test ensuring `groupdel foo` works when the group database is in a split-group setup and already split.
- **Important symbols/configuration**:
  - `set -e`: fail fast on command errors.
  - `. ../../common/config.sh` and `. ../../common/log.sh`: imports harness helpers.
  - `save_config`, `change_config`, `restore_config`: environment snapshot/apply/rollback lifecycle.
  - `trap 'log_status ... "FAILURE"; restore_config' 0`: cleanup + failure logging on exit unless cleared.
  - Validation uses `../../common/compare_file.pl` against:
    - `config/etc/passwd` vs `/etc/passwd`
    - `data/group` vs `/etc/group`
    - `config/etc/shadow` vs `/etc/shadow`
    - `data/gshadow` vs `/etc/gshadow`
- **Dependencies**:
  - Shadow suite common shell helpers and Perl comparator.
  - System tools: `groupdel`.
  - Fixture files under `config/` and `data/`.
- **Integration role**:
  - Confirms end-to-end behavior of group deletion across all account DB files, not just `/etc/group`.
  - Protects against regressions where split-group handling leaves inconsistent `group`/`gshadow` state.
- **Risks**:
  - Test assumes privilege and mutable `/etc/*` in the test environment.
  - `set -e` + trap is robust, but partial external side effects could still occur if harness restore is broken.
  - Verifies exact file content; benign formatting/order differences could fail test depending on comparator strictness.
- **Study notes**:
  - Key assertion is consistency after deletion across passwd/group/shadow/gshadow.
  - Compare expected outputs in `data/group` and `data/gshadow` to understand split-group edge-case expectations.

