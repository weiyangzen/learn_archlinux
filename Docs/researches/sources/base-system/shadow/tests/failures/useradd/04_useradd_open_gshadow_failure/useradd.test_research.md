# Research: sources/base-system/shadow/tests/failures/useradd/04_useradd_open_gshadow_failure/useradd.test

Source group: `group-005474-29e0050232d7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/useradd/04_useradd_open_gshadow_failure/config.txt`

- **Purpose:** Declares baseline group fixture data for this failure test case.
- **Important symbols/configuration:** `group foo, GID 1000` indicates a pre-existing group entry expected by the test environment setup.
- **Dependencies:** Consumed by shared test harness helpers (via `save_config`/`change_config` flow in the shell test), not directly executable itself.
- **Integration role:** Provides deterministic account/group state so `useradd foo` behavior can be evaluated specifically for `/etc/gshadow` open failure, not unrelated missing-group conditions.
- **Risks:** If fixture parsing rules change or GID allocation assumptions differ across environments, setup may drift and invalidate expectations.
- **Study notes:** This file is minimal by design; verify how `config.txt` is transformed into `config/etc/*` fixtures in shared scripts when tracing failures.

## FILE: `sources/base-system/shadow/tests/failures/useradd/04_useradd_open_gshadow_failure/useradd.test`

- **Purpose:** Verifies `useradd` reports and exits correctly when `/etc/gshadow` cannot be opened for read/write.
- **Important symbols/configuration:**
- `set -e` for strict failure handling.
- Sources shared helpers: `../../../common/config.sh` and `../../../common/log.sh`.
- `trap 'log_status ...; restore_config' 0` ensures cleanup on any exit.
- Fault injection: `LD_PRELOAD=../../../common/open_RDWR_failure.so` with `FAILURE_PATH=/etc/gshadow`.
- Expected exit code: `10`.
- Expected stderr: compared with `data/useradd.err` via `diff -au`.
- Postcondition checks: `compare_file.pl` validates `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` unchanged.
- **Dependencies:** Shell, `useradd` binary, preloadable failure shim (`open_RDWR_failure.so`), Perl compare script, prepared fixture tree under `config/` and `data/`.
- **Integration role:** Negative-path regression test in Shadow’s `useradd` failure suite, ensuring transactional safety and user-facing error reporting under gshadow I/O failure.
- **Risks:**
- Brittle stderr matching (`diff` exact text) may fail on localization/message wording changes.
- Hardcoded expected status `10` couples test to specific exit-code contract.
- Depends on LD_PRELOAD behavior; may be sensitive to toolchain/libc/runtime differences.
- **Study notes:** Key logic is “inject open failure -> assert failure code/message -> assert no file mutation,” a common pattern reusable for other account DB failure tests.

