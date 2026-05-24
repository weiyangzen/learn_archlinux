# Research: sources/base-system/shadow/tests/failures/newusers/01_newusers_open_passwd_failure/newusers.test

Source group: `group-005371-b6a7eaf61f33`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/newusers/01_newusers_open_passwd_failure/config.txt`

### Purpose
Defines initial fixture data for the test environment: a single group entry (`foo`, GID `1000`).

### Important symbols / configuration
- `group foo, GID 1000`
  - Likely consumed by shared test setup helpers to materialize `/etc/group` state before running `newusers`.

### Dependencies
- Indirect dependency on the test harness parser used by `save_config` / `change_config` flow in the companion test script.
- Assumes harness understands this declarative `group` line format.

### Integration role
- Baseline system-account database state for a failure-path test.
- Ensures deterministic comparison against expected `config/etc/*` files after attempted `newusers` execution.

### Risks
- If parser semantics for `config.txt` change, this fixture may silently produce different `/etc/group` setup.
- Minimal fixture means it may not expose interactions with richer preexisting passwd/group state.

### Study notes
- This file is intentionally tiny; the core behavior validation is in `newusers.test`.
- Useful to verify how fixture DSL maps to generated `config/etc/group` in shared test infra.

---

## FILE: `sources/base-system/shadow/tests/failures/newusers/01_newusers_open_passwd_failure/newusers.test`

### Purpose
Validates that `newusers` fails cleanly when `/etc/passwd` cannot be opened for read/write, returns status `1`, emits expected error output, and leaves account databases unchanged.

### Important symbols / configuration
- `set -e`: fail-fast shell behavior (with explicit guarded command for expected failure).
- `LD_PRELOAD=../../../common/open_RDWR_failure.so`
  - Injects syscall/file-open failure behavior.
- `FAILURE_PATH=/etc/passwd`
  - Targets failure injection specifically at passwd file operations.
- `newusers data/newusers.list 2>tmp/newusers.err`
  - Executes operation under test and captures stderr.
- `test "$status" = "1"`
  - Asserts exit code contract.
- `diff -au data/newusers.err tmp/newusers.err`
  - Asserts exact expected error message content.
- `../../../common/compare_file.pl ...`
  - Verifies `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` unchanged.

### Dependencies
- Shared harness scripts:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Fault injection library:
  - `../../../common/open_RDWR_failure.so`
- Reference artifacts:
  - `data/newusers.list`
  - `data/newusers.err`
  - `config/etc/{passwd,group,shadow,gshadow}`
- Runtime tool:
  - `newusers` binary from shadow suite/environment.

### Integration role
- Part of `shadow` failure test suite under `tests/failures/newusers`.
- Exercises error-handling path, not successful user creation.
- Helps guard atomicity/integrity expectations: no partial writes to auth/account files on open failure.

### Risks
- `diff` on full stderr is brittle to wording/localization changes in `newusers` messages.
- `LD_PRELOAD`-based tests can be environment-sensitive (loader behavior, libc differences, sanitizer environments).
- Trap logic defaults to failure logging unless explicitly reset; early unexpected exits are handled, but debugging may require inspecting preserved temp files.

### Study notes
- The `&& exit 1 || { status=$?; }` construct is deliberate: test expects command failure and captures its status without tripping `set -e`.
- Strong postcondition coverage: checks all four account-related files for no mutation, not only `/etc/passwd`.
- Good exemplar for negative-path testing with fault injection plus state immutability assertions.

