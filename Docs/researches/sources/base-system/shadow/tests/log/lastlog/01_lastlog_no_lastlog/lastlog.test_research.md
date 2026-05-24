# Research: sources/base-system/shadow/tests/log/lastlog/01_lastlog_no_lastlog/lastlog.test

Source group: `group-006520-5c6322f43630`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/log/lastlog/01_lastlog_no_lastlog/config.txt`

### Purpose
Defines the precondition for this test scenario: user `foo` must exist with UID `1000`.

### Important symbols / configuration
- `user foo exists, UID 1000`: drives test fixture setup via shared test harness.

### Dependencies
- Consumed by surrounding test infrastructure (not directly executable).
- Depends on harness logic that reads `config.txt` and provisions/asserts account state.

### Integration role
- Provides deterministic user context so `lastlog` behavior is tested against a known UID/user mapping.

### Risks
- If fixture parsing or user provisioning differs across environments, the test may fail before reaching `lastlog` behavior.
- UID assumptions can conflict with host/container user state.

### Study notes
- This file is purely declarative; all behavior comes from harness scripts and `lastlog.test`.

---

## FILE: `sources/base-system/shadow/tests/log/lastlog/01_lastlog_no_lastlog/lastlog.test`

### Purpose
Validates that when `/var/log/lastlog` is missing:
1. `lastlog` exits with status `1`.
2. `lastlog` prints expected usage/error output.
3. `lastlog` does **not** recreate `/var/log/lastlog`.

### Important symbols / configuration
- `set -e`: fail-fast for unexpected command failures.
- Sourced helpers:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Harness functions:
  - `log_start`, `save_config`, `change_config`, `restore_config`, `log_status`
- Cleanup trap:
  - `trap 'log_status ...; restore_config; touch /var/log/lastlog' 0`
- Golden output check:
  - `diff -au data/lastlog.err tmp/lastlog.err`

### Dependencies
- External command under test: `lastlog`
- Shell/coreutils: `rm`, `cat`, `diff`, `test`, `touch`
- Test data and temp paths:
  - `data/lastlog.err`
  - `tmp/lastlog.err`
- Writable `/var/log` and permission to remove/create `/var/log/lastlog`

### Integration role
- Negative-path regression test in Shadow’s logging tests.
- Ensures `lastlog` handles missing backing file safely and predictably without side effects.

### Risks
- Modifies real `/var/log/lastlog`; unsafe outside isolated test environments.
- Output comparison is strict; locale/version differences in `lastlog` messages can break test.
- Assumes trap cleanup runs reliably; abrupt termination could leave host state altered.

### Study notes
- The command is expected to fail; script captures non-zero status via `&& exit 1 || { status=$?; }`.
- Test explicitly checks non-creation of `/var/log/lastlog`, then restores file with `touch` before final success path.


