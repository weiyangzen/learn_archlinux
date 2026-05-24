# Research: sources/base-system/shadow/tests/failures/newusers/08_newusers_rename_gshadow_failure/newusers.test

Source group: `group-005397-e2aee708d2cf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/newusers/08_newusers_rename_gshadow_failure/config.txt`

**Purpose**  
Defines initial test fixture state for groups: one group entry `foo` with `GID 1000`.

**Important symbols/configuration**  
- `group foo, GID 1000`: declarative input used by the test harness fixture loader.

**Dependencies**  
- Consumed indirectly by the `newusers` failure test via shared fixture setup (`save_config`/`change_config` flow in common scripts).

**Integration role**  
- Acts as baseline system-group state before fault injection in `newusers.test`.

**Risks**  
- Assumes `GID 1000` and group name `foo` are valid/non-conflicting in the test environment.
- Very minimal fixture; behavior outside this single-group baseline is not exercised.

**Study notes**  
- Treat this as precondition data, not executable logic.

---

## FILE: `sources/base-system/shadow/tests/failures/newusers/08_newusers_rename_gshadow_failure/newusers.test`

**Purpose**  
Validates `newusers` error handling when writing `/etc/gshadow` fails during rename, and checks reported error/output and resulting file states.

**Important symbols/configuration**  
- `set -e`: fail-fast shell behavior.
- `LD_PRELOAD=../../../common/rename_failure.so FAILURE_PATH=/etc/gshadow`: fault injection hook to force rename failure on gshadow path.
- `trap '... restore_config' 0`: always restore system config on exit.
- Expected exit status: `1`.
- Golden-output check: `diff -au data/newusers.err tmp/newusers.err`.
- File-state checks via `../../../common/compare_file.pl` for `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.

**Dependencies**  
- Shared test helpers: `../../../common/config.sh`, `../../../common/log.sh`.
- Fault-injection library: `../../../common/rename_failure.so`.
- Input/expected fixtures: `data/newusers.list`, `data/newusers.err`, `data/passwd`, `data/group`, `data/shadow`, `config/etc/gshadow`.
- System tool under test: `newusers`.

**Integration role**  
- Part of the `shadow` failure test suite ensuring `newusers` surfaces a clear failure when gshadow write/rename fails and that on-disk outputs match defined goldens.

**Risks**  
- Environment-sensitive: relies on `LD_PRELOAD` behavior and the specific path `/etc/gshadow`.
- Likely requires privileged/system-level test setup; can be brittle outside controlled harness.
- Exact stderr diff can fail on small message-format changes.

**Study notes**  
- This test verifies observable contract (exit code, stderr, file results) rather than internal rollback mechanics.
- Because only fixture comparisons are visible here, final semantics must be inferred from golden files, not from script alone.

