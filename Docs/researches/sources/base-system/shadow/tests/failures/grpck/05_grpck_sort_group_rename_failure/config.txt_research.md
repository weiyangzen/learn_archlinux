# Research: sources/base-system/shadow/tests/failures/grpck/05_grpck_sort_group_rename_failure/config.txt

Source group: `group-005339-271b414ca50e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config.txt` — `sources/base-system/shadow/tests/failures/grpck/05_grpck_sort_group_rename_failure/config.txt`

### Purpose
Defines minimal group database input for this failure test case: one group entry (`foo`, GID `1000`).

### Important symbols / configuration
- `group foo, GID 1000`: seed data used by test harness when `change_config` prepares `/etc/group` test fixtures.

### Dependencies
- Consumed indirectly by shared test framework functions (`change_config` from `../../../common/config.sh`), not by `grpck` directly.

### Integration role
Provides deterministic, simple baseline group content so the test isolates write/rename failure behavior rather than data-validation complexity.

### Risks
- Very minimal fixture may not expose edge cases in sorting behavior; this case is intentionally scoped to I/O failure path.
- If harness parsing format changes, this file could silently become ineffective.

### Study notes
- Treat as fixture metadata, not executable logic.
- Pair with `grpck.test` to understand how fixture maps to real `/etc/*` files.

---

## `grpck.test` — `sources/base-system/shadow/tests/failures/grpck/05_grpck_sort_group_rename_failure/grpck.test`

### Purpose
Validates that `grpck -s` correctly reports and exits on failure when writing `/etc/group` (simulated rename failure), while leaving account files unchanged.

### Important symbols / configuration
- `set -e`: fail-fast shell behavior.
- `log_start`, `log_status`: structured test logging.
- `save_config` / `restore_config`: backup and restore system config files used by tests.
- `trap '...FAILURE...restore_config' 0`: cleanup and failure logging on any exit before success path clears trap.
- Fault injection:
  - `LD_PRELOAD=../../../common/rename_failure.so`
  - `FAILURE_PATH=/etc/group`
  - `grpck -s`
- Expected exit code: `5` (`test "$status" = "5"`).
- Expected stderr comparison: `diff -au data/grpck.err tmp/grpck.err`.
- Post-check invariants: `compare_file.pl` confirms `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` unchanged.

### Dependencies
- Shared shell helpers: `../../../common/config.sh`, `../../../common/log.sh`.
- Preload fault library: `../../../common/rename_failure.so`.
- File compare helper: `../../../common/compare_file.pl`.
- Expected-output fixture: `data/grpck.err`.
- Runtime tool under test: `grpck`.

### Integration role
Part of shadow’s failure-test suite for `grpck`; specifically covers error handling during group-file sort/write operation under injected filesystem rename failure.

### Risks
- Relies on `LD_PRELOAD`; behavior can vary with environment/toolchain/security constraints.
- Hardcoded exit code (`5`) couples test to exact `grpck` error-code contract.
- Exact stderr diff can be brittle if message wording changes while semantics stay valid.

### Study notes
- Good example of fault-injection testing in shell-based integration tests.
- Test asserts both signaling (exit code/message) and non-corruption (all account DB files unchanged), which is key for safety-critical account tooling.

