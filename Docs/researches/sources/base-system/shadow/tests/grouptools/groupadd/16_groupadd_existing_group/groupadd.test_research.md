# Research: sources/base-system/shadow/tests/grouptools/groupadd/16_groupadd_existing_group/groupadd.test

Source group: `group-006070-1a65e758cc3e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/grouptools/groupadd/16_groupadd_existing_group/config.txt`
- **Purpose**: Defines the test fixture state for a `groupadd` “group already exists” scenario, including intentionally inconsistent membership/admin data across `/etc/group` and `/etc/gshadow`.
- **Important symbols/configuration**:
  - Commented credentials for `root` and `myuser` indicate test environment assumptions.
  - User `foo` appears in multiple groups with mixed roles:
    - member-only (`users`, `floppy`)
    - admin-only (`disk`)
    - admin+member (`fax`)
    - one-sided entries (`users` only in `/etc/group`, `tty` and `cdrom` only in `/etc/gshadow`).
- **Dependencies**: Consumed by the test harness after `change_config`; expected config snapshots under `config/etc/*` are compared later.
- **Integration role**: Supplies a nontrivial baseline to verify `groupadd foo` fails cleanly without mutating account databases.
- **Risks**:
  - One-sided `/etc/group` vs `/etc/gshadow` entries may hide unrelated integrity issues if helper scripts normalize data.
  - Credential comments could become stale if shared tooling changes defaults.
- **Study notes**: This fixture is designed to stress failure-path safety (no writes on error), not only duplicate-name detection.

### `sources/base-system/shadow/tests/grouptools/groupadd/16_groupadd_existing_group/groupadd.test`
- **Purpose**: Verifies `groupadd` rejects an already-existing group (`foo`), returns expected exit code, emits expected error text, and leaves passwd/group/shadow/gshadow unchanged.
- **Important symbols/configuration**:
  - `set -e`: fail-fast shell behavior.
  - `save_config`, `change_config`, `restore_config`: test environment lifecycle from shared harness.
  - `trap 'log_status ... "FAILURE"; restore_config' 0`: ensures rollback/logging on any exit until success path clears trap.
  - `status` capture from failed `groupadd foo`; expected `status = 9`.
  - `diff -au data/groupadd.err tmp/groupadd.err`: strict stderr regression check.
  - `compare_file.pl config/etc/* /etc/*`: no side-effect assertions across all core account DB files.
- **Dependencies**:
  - Shared scripts: `../../../common/config.sh`, `../../../common/log.sh`, `../../../common/compare_file.pl`.
  - External command under test: `groupadd`.
  - Golden error file: `data/groupadd.err`.
- **Integration role**: Acts as a negative test in shadow’s grouptools suite, validating duplicate-group handling contract (code + message + filesystem immutability).
- **Risks**:
  - Error-message diff is locale/text-fragile; minor wording/i18n changes can fail test despite correct behavior.
  - Exit code expectation (`9`) is implementation-specific and can break across variants.
  - Relies on exact file ordering/content in account DBs; benign formatting changes may trip failures.
- **Study notes**: This test combines behavioral checks (return code/message) with strong state-invariance checks, making it useful for catching partial-write regressions in failure paths.

