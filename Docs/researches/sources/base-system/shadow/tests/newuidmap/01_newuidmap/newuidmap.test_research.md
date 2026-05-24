# Research: sources/base-system/shadow/tests/newuidmap/01_newuidmap/newuidmap.test

Source group: `group-006592-5d120a7e680c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/newuidmap/01_newuidmap/config.txt`

- **Purpose**: No content in this work item (empty file).
- **Important symbols/configuration**: None defined here.
- **Dependencies**: None directly.
- **Integration role**: Likely placeholder for per-test config overrides, but this specific test case does not use file-local config content.
- **Risks**: If the harness expects settings here, emptiness may hide implicit defaults.
- **Study notes**: Verify whether sibling tests in `tests/newuidmap/*/config.txt` carry required knobs to understand what is intentionally omitted.

## `sources/base-system/shadow/tests/newuidmap/01_newuidmap/newuidmap.test`

- **Purpose**: Integration-style shell test validating `newuidmap` behavior in a user namespace:
  1. Successful UID map setup when caller context is valid.
  2. Failure when run with a different primary group (`runuser foo -g bar`), including expected error text.

- **Important symbols/configuration**:
  - `set -ex`: fail-fast with command tracing.
  - `save_config`, `change_config`, `restore_config`: sourced harness helpers from `../../common/config.sh`.
  - `log_start`, `log_status`: logging helpers from `../../common/log.sh`.
  - `unpriv_userns=$(sysctl -n kernel.unprivileged_userns_clone)`: captures current kernel toggle.
  - `trap ... 0`: cleanup and config restoration on exit.
  - Writes test artifacts under `/tmp/test-uidmap`.
  - Expected UID map checked via `../../common/compare_file.pl ... data/uid_map`.

- **Dependencies**:
  - External commands: `sysctl`, `runuser`, `unshare`, `newuidmap`, `id`, `grep`, `kill`.
  - Kernel support for unprivileged user namespaces.
  - Existing test users/groups (`foo`, `bar`).
  - Procfs availability (`/proc/<pid>/uid_map`).
  - Harness scripts and expected data file.

- **Integration role**:
  - Part of shadow’s `newuidmap` test suite.
  - Exercises real process ownership/group checks around namespace UID mapping, not just unit logic.
  - Confirms both functional success path and policy enforcement/error messaging path.

- **Risks / fragility**:
  - Global kernel setting mutation (`kernel.unprivileged_userns_clone`) can interfere with concurrent tests/system policy.
  - Uses fixed world-writable `/tmp/test-uidmap`; potential race/TOCTOU risk in shared environments.
  - Timing dependence (`sleep 2s`) before mapping attempt may be flaky on slow/busy systems.
  - Assertion bug: `test "status" != 0` compares literal string `"status"` instead of variable `$status`, so it does not truly validate non-zero exit status.
  - Grep checks specific error phrasing; brittle across localization/message wording changes.

- **Study notes**:
  - Confirm intended `newuidmap` permission model: ownership/group constraints against target process.
  - Compare with other `newuidmap` tests for more robust status assertions and synchronization patterns.
  - Consider hardening by using unique temp dirs (`mktemp -d`) and fixing `test "$status" -ne 0`.

