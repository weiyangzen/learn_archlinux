# Research: sources/base-system/shadow/tests/failures/groupmod/06_groupmod_-g_no_gshadow_open_failure/groupmod.test

Source group: `group-005308-12af172418de`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/groupmod/06_groupmod_-g_no_gshadow_open_failure/config.txt`

- **Purpose**: Minimal fixture declaring one group entry used as test input.
- **Important symbols/config**: `group foo, GID 1000` defines the pre-change state for target group `foo`.
- **Dependencies**: Consumed by the surrounding shadow test harness (via `change_config` in common scripts) to materialize account database files.
- **Integration role**: Baseline state for a failure-injection test that later runs `groupmod -g 1001 foo`.
- **Risks**: Very sparse fixture; behavior depends on implicit defaults in the harness for other account files.
- **Study notes**: This file encodes only the group-side precondition; expected post-state is validated separately (`data/group` in the test script).

## FILE: `sources/base-system/shadow/tests/failures/groupmod/06_groupmod_-g_no_gshadow_open_failure/groupmod.test`

- **Purpose**: Regression/failure test asserting `groupmod -g` can change a group GID even if `/etc/gshadow` cannot be opened for read/write.
- **Important symbols/configuration**:
  - `set -e`: fail fast on command errors.
  - `. ../../../common/config.sh`, `. ../../../common/log.sh`: shared harness + logging.
  - `save_config`, `change_config`, `restore_config`: fixture lifecycle.
  - `trap 'log_status ... "FAILURE"; restore_config' 0`: default failure cleanup/status, later cleared on success.
  - `LD_PRELOAD=.../open_RDWR_failure.so FAILURE_PATH=/etc/gshadow groupmod -g 1001 foo`: injected open failure on `/etc/gshadow`.
  - `compare_file.pl` checks:
    - `/etc/passwd` unchanged (`config/etc/passwd`)
    - `/etc/group` matches expected changed output (`data/group`)
    - `/etc/shadow` unchanged (`config/etc/shadow`)
    - `/etc/gshadow` unchanged (`config/etc/gshadow`)
- **Dependencies**: shell, `groupmod` binary, preload failure shim (`open_RDWR_failure.so`), Perl comparator script, and prepared fixture files under `config/` and `data/`.
- **Integration role**: Negative-path coverage in `tests/failures/groupmod`, validating separation between group GID update logic and gshadow RW access.
- **Risks**:
  - Environment sensitivity around `LD_PRELOAD`-based fault injection.
  - Test correctness depends on the shim intercepting the relevant open call path.
  - Output label says “Check the passwd file...” while validating `/etc/passwd` (wording is fine, but easy to skim past intent).
- **Study notes**: Core invariant is “only `/etc/group` should change”; all other account databases must remain byte-identical to fixture state.

