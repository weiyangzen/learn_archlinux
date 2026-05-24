# Research: sources/base-system/shadow/tests/failures/useradd/14_username_rename_subuid_failure/useradd.test

Source group: `group-005515-28ecc68b437d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/useradd/14_username_rename_subuid_failure/config.txt`

- **Purpose**: Defines initial test fixture state for this failure scenario: a pre-existing group `foo` with `GID 1000`.
- **Important symbols/configuration**:
  - `group foo, GID 1000`: likely consumed by shared test harness setup to seed `/etc/group`-related state.
- **Dependencies**:
  - Implicitly depends on test framework parsers in `../../../common` (not shown here) that interpret this config format.
- **Integration role**:
  - Provides deterministic baseline so `useradd foo` behavior can be validated under simulated `/etc/subuid` write failure.
- **Risks**:
  - If config parser semantics change, this single-line fixture may stop producing expected initial state.
  - Name overlap (`foo`) is intentional; if reused inconsistently across related fixtures, test intent can become ambiguous.
- **Study notes**:
  - Verify how `config.txt` maps into generated `config/etc/*` files and whether group pre-creation is required to trigger this exact failure path.

---

### FILE: `sources/base-system/shadow/tests/failures/useradd/14_username_rename_subuid_failure/useradd.test`

- **Purpose**: Regression test ensuring `useradd` reports and handles failure when writing `/etc/subuid` (simulated via preload fault injection), without corrupting account databases.
- **Important symbols/configuration**:
  - `set -e`: strict fail-fast shell behavior.
  - `LD_PRELOAD=../../../common/rename_failure.so`
  - `FAILURE_PATH=/etc/subuid`: injects failure at target path.
  - Expected exit code: `status == 16`.
  - Error output check: `diff -au data/useradd.err tmp/useradd.err`.
  - File integrity checks via `../../../common/compare_file.pl` against `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`, `/etc/subgid`, `/etc/subuid`.
  - Lifecycle helpers: `save_config`, `change_config`, `restore_config`, `log_start`, `log_status`.
- **Dependencies**:
  - Shared harness scripts: `../../../common/config.sh`, `../../../common/log.sh`.
  - Fault injector shared object: `rename_failure.so`.
  - Golden files under `data/` and `config/etc/`.
  - System command under test: `useradd`.
- **Integration role**:
  - Part of `shadow` failure-suite coverage for user creation transactional behavior under subordinate-ID file write failures.
  - Validates both user-visible error contract (exit code/message) and non-destructive system state guarantees.
- **Risks**:
  - **Brittle exit code coupling**: hardcoded `16` may vary across versions/platform patches.
  - **Brittle stderr matching**: exact diff on `useradd.err` can fail on minor wording/localization changes.
  - **Environment sensitivity**: relies on dynamic linker behavior (`LD_PRELOAD`) and path-specific failure simulation.
  - **Cleanup robustness**: trap-based restore is good, but any harness failure before setup could leave partial artifacts.
- **Study notes**:
  - Confirm where exit code `16` is defined in `shadow` source (symbolic error mapping).
  - Check whether this test specifically targets rollback semantics after partial updates, and whether similar cases exist for `/etc/subgid` and other account files.
  - Compare with neighboring failure tests to understand fault-injection matrix and expected invariants.

