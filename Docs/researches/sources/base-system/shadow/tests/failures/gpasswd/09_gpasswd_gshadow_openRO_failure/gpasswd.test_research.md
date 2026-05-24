# Research: sources/base-system/shadow/tests/failures/gpasswd/09_gpasswd_gshadow_openRO_failure/gpasswd.test

Source group: `group-005247-20e618532aef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/failures/gpasswd/09_gpasswd_gshadow_openRO_failure/config.txt`

- **Purpose**: Minimal fixture defining a single test group entry (`foo`, GID `1000`) used by the failure-path test.
- **Important symbols/config**: `group foo, GID 1000` seeds expected `/etc/group` state before running `gpasswd`.
- **Dependencies**: Consumed indirectly by the shared test harness (`save_config`/`change_config`) to materialize config files under `config/etc/*` and system test copies.
- **Integration role**: Provides deterministic baseline so the test can assert “no file mutation” when `gshadow` access fails.
- **Risks**: Very sparse fixture; if harness expectations change (extra required users/groups), this test could fail for setup reasons instead of target behavior.
- **Study notes**: This file is data-only; behavior is defined in harness scripts and `gpasswd.test`.

## `sources/base-system/shadow/tests/failures/gpasswd/09_gpasswd_gshadow_openRO_failure/gpasswd.test`

- **Purpose**: Verifies `gpasswd -M root foo` reports failure and exits with status `1` when `/etc/gshadow` cannot be opened for write.
- **Important symbols/config**:
  - `set -e`: fail-fast shell behavior.
  - `trap '... restore_config' 0`: cleanup + failure logging on exit unless cleared.
  - `LD_PRELOAD=.../open_RDONLY_failure.so` with `FAILURE_PATH=/etc/gshadow`: fault injection forcing open failure on target path.
  - Expected exit code check: `test "$status" = "1"`.
  - Error output oracle: `diff -au data/gpasswd.err tmp/gpasswd.err`.
- **Dependencies**:
  - Shared harness: `../../../common/config.sh`, `../../../common/log.sh`.
  - Fault-injection shared object: `../../../common/open_RDONLY_failure.so`.
  - File comparison tool: `../../../common/compare_file.pl`.
  - External command under test: `gpasswd`.
  - Baseline/expected artifacts: `config/etc/{passwd,group,shadow,gshadow}`, `data/gpasswd.err`.
- **Integration role**: Negative/injection test in shadow’s failure suite; validates transactional safety and user-facing diagnostics when gshadow write path is unavailable.
- **Risks**:
  - `LD_PRELOAD` behavior can vary by platform/libc/security settings, causing false negatives.
  - Exact stderr diff is brittle across localization/message wording changes.
  - Exit code assumption (`1`) may break if upstream error mapping changes.
- **Study notes**:
  - The test explicitly confirms no mutation across passwd/group/shadow/gshadow after failure, not just return code.
  - Cleanup discipline is strong: config restored both on error path (trap) and success path (manual + trap clear).

