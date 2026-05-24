# Research: sources/base-system/shadow/tests/failures/chgpasswd/04_chgpasswd-e_rename_gshadow_failure/chgpasswd.test

Source group: `group-005199-dcb23fc712d6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/chgpasswd/04_chgpasswd-e_rename_gshadow_failure/chgpasswd.test`

- **Purpose**: Regression/failure test ensuring `chgpasswd -e` correctly reports and aborts when writing `/etc/gshadow` fails during rename.
- **Key flow**:
  - Loads shared test helpers: `config.sh` and `log.sh`.
  - Calls `save_config`, `change_config`, and registers `trap` to restore state on exit.
  - Pipes encrypted-password input into `chgpasswd -e` while injecting a forced rename failure via:
    - `LD_PRELOAD=../../../common/rename_failure.so`
    - `FAILURE_PATH=/etc/gshadow`
  - Expects command failure (`status=1`), verifies stderr matches `data/chgpasswd.err`, and checks all account DB files remain unchanged.
- **Important symbols/configuration**:
  - `set -e`: fail-fast behavior for unexpected command errors.
  - `trap 'log_status ...; restore_config' 0`: cleanup and failure logging on any exit path until success path disables trap.
  - `status` capture logic with `&& exit 1 || { status=$?; }` ensures success is treated as test failure.
  - Test input users/groups: `nogroup:test`, `lp:test2`.
- **Dependencies**:
  - Runtime binaries/libs: `chgpasswd`, shell, `diff`, `cat`.
  - Shared test infra: `../../../common/config.sh`, `../../../common/log.sh`, `../../../common/compare_file.pl`, `../../../common/rename_failure.so`.
  - Expected output fixture: `data/chgpasswd.err`.
  - Baseline config snapshots under `config/etc/*`.
- **Integration role**:
  - Part of shadow suite failure-path coverage for `chgpasswd`; validates transactional integrity and user-visible diagnostics when `gshadow` update fails.
- **Risks / fragility**:
  - Exact stderr diff can be brittle across localization/message wording changes.
  - Assumes deterministic exit code `1`.
  - Uses privileged/system file paths (`/etc/*`), so correctness depends on test harness isolation.
- **Study notes**:
  - Good example of fault injection using `LD_PRELOAD` to simulate syscall/path-level failure.
  - Verifies both behavior (exit/error) and non-corruption (file equality), which is strong for failure-case testing.

## FILE: `sources/base-system/shadow/tests/failures/chgpasswd/04_chgpasswd-e_rename_gshadow_failure/config.txt`

- **Purpose**: Declares additional test fixture setup requirement: create group `foo` with `GID 1000`.
- **Important symbols/configuration**:
  - Single directive: `group foo, GID 1000`.
- **Dependencies**:
  - Parsed/consumed by surrounding test harness (not shown in snippet) that materializes account database state before test run.
- **Integration role**:
  - Provides deterministic group database precondition for the failure scenario directory.
- **Risks / fragility**:
  - Potential GID collision if harness isolation is weak or host state leaks in.
- **Study notes**:
  - Minimal fixture suggests test focuses on write-failure handling rather than complex account topology.

