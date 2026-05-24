# Research: sources/base-system/shadow/tests/failures/useradd/13_useradd_open_subgid_failure/useradd.test

Source group: `group-005511-eed3bf7a9abd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/failures/useradd/13_useradd_open_subgid_failure/config.txt`

- **Purpose**
  - Defines baseline test fixture state for the case: pre-create group `foo` with `GID 1000` before running the failure-path `useradd` test.

- **Important symbols / configuration**
  - `group foo, GID 1000`: minimal declarative input consumed by the shared test setup (`change_config` from common helpers).

- **Dependencies**
  - Indirectly depends on the shadow test harness parser for this config format (not shown in provided files).
  - Used alongside generated fixture files under `config/etc/*` referenced by the shell test.

- **Integration role**
  - Ensures deterministic account/group database state so the test can isolate `/etc/subgid` open failure behavior rather than unrelated identity allocation behavior.

- **Risks**
  - If fixture parsing semantics change, this single-line config may silently stop producing expected `/etc/group` state.
  - Reusing the name `foo` across tests can create collisions if isolation/restore fails.

- **Study notes**
  - Treat this file as fixture seed, not executable logic; behavior is mostly defined in shared harness functions.


## `sources/base-system/shadow/tests/failures/useradd/13_useradd_open_subgid_failure/useradd.test`

- **Purpose**
  - Validates that `useradd foo` fails correctly when `/etc/subgid` cannot be opened, returning expected exit code and error text, while leaving account files unchanged.

- **Important symbols / configuration**
  - `set -e`: fail-fast script behavior (with controlled exception around `useradd` command).
  - Sourced helpers:
    - `../../../common/config.sh` (`save_config`, `change_config`, `restore_config`)
    - `../../../common/log.sh` (`log_start`, `log_status`)
  - Fault injection:
    - `LD_PRELOAD=../../../common/open_RDWR_failure.so`
    - `FAILURE_PATH=/etc/subgid`
  - Expected status: `18` (`test "$status" = "18"`).
  - Golden stderr check: `diff -au data/useradd.err tmp/useradd.err`.
  - Postcondition checks via `compare_file.pl` for `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`, `/etc/subgid`, `/etc/subuid`.

- **Dependencies**
  - Runtime: `useradd`, shell, `diff`, Perl script `compare_file.pl`.
  - Test assets: `data/useradd.err`, `config/etc/*`, `tmp/` directory conventions.
  - Shared failure shim `open_RDWR_failure.so` from common test infrastructure.

- **Integration role**
  - Part of shadow’s negative/failure regression suite for `useradd`.
  - Confirms both API contract (exit status + message) and transactional safety (no partial writes to identity databases) under I/O failure on subordinate GID file.

- **Risks**
  - **Brittle stderr matching**: exact diff can fail on harmless wording/locale changes.
  - **Hardcoded exit code (`18`)**: may vary if upstream remaps error codes.
  - **LD_PRELOAD sensitivity**: behavior can differ across libc/loader environments.
  - **Trap semantics**: uses `trap ... 0` for cleanup; if helper functions fail unexpectedly, diagnostics may be noisy though cleanup intent is clear.

- **Study notes**
  - Key pattern worth reusing: inject targeted syscall/open failure, then verify both user-visible error contract and full file-system non-mutation.
  - The `&& exit 1 || { status=$?; }` block is intentional to capture failure status while still running assertions under `set -e`.

