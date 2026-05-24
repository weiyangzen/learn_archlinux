# Research: sources/base-system/shadow/tests/failures/usermod/02_usermod_change_uid_passwd_rename_failure/usermod.test

Source group: `group-005588-7a512e65ca86`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/usermod/02_usermod_change_uid_passwd_rename_failure/config.txt`

### Purpose
Provides minimal fixture data for this failure test case: a single group entry (`foo`, GID `1000`).

### Important Symbols / Configuration
- `group foo, GID 1000`: establishes baseline account/group state used by `change_config` setup flow.

### Dependencies
- Consumed indirectly by shared test harness helpers (`change_config` from `../../../common/config.sh`) that materialize `config/etc/*` test files.

### Integration Role
- Acts as declarative input for the scenario where `usermod -u` is attempted and `/etc/passwd` update is forced to fail.
- Keeps fixture small to isolate behavior under rename/write failure.

### Risks
- Sparse fixture may miss edge interactions (multiple groups/users, supplementary memberships).
- If parser expectations for this config format change, setup may silently diverge.

### Study Notes
- Useful as a “minimal reproducible state” pattern in Shadow test suite failure cases.
- Correlate with `config/etc/group` generated output when tracing fixture expansion.

---

## FILE: `sources/base-system/shadow/tests/failures/usermod/02_usermod_change_uid_passwd_rename_failure/usermod.test`

### Purpose
Validates rollback/error handling when `usermod` changes UID but writing `/etc/passwd` fails (simulated rename failure).

### Important Symbols / Configuration
- `set -e`: fail-fast script behavior.
- `save_config` / `restore_config`: snapshot and restore system account files.
- `trap '... restore_config' 0`: ensures cleanup on exit, marks failure unless explicitly cleared.
- Fault injection:
  - `LD_PRELOAD=../../../common/rename_failure.so`
  - `FAILURE_PATH=/etc/passwd`
- Core assertion:
  - `usermod -u 1001 foo` must fail, captured into `tmp/usermod.err`.
  - Exit code must equal `1`.
  - Error text must match `data/usermod.err` via `diff -au`.
- State integrity checks:
  - `compare_file.pl` against `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.

### Dependencies
- Shared harness scripts: `../../../common/config.sh`, `../../../common/log.sh`.
- Shared fault injector: `../../../common/rename_failure.so`.
- Shared comparator: `../../../common/compare_file.pl`.
- Expected stderr fixture: `data/usermod.err`.
- Requires functional `usermod` binary and permission model suitable for test harness.

### Integration Role
- Belongs to Shadow “failures/usermod” regression suite.
- Confirms atomicity/consistency expectations: on passwd write failure, no partial mutation across account databases.

### Risks
- Hardcoded expected exit status (`1`) can break if upstream error-code policy changes.
- Error-message diff is brittle across localization/message wording changes.
- `LD_PRELOAD`-based fault injection may be environment-sensitive (linker/security settings).
- Relies on cleanup correctness; trap misbehavior could leak modified account files in test environment.

### Study Notes
- This test encodes two key guarantees: correct failure signaling and zero persistent side effects.
- The strongest invariant is full-file equality post-failure across all four account databases, not just `/etc/passwd`.

