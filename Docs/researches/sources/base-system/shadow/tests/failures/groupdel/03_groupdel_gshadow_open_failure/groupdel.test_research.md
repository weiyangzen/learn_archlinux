# Research: sources/base-system/shadow/tests/failures/groupdel/03_groupdel_gshadow_open_failure/groupdel.test

Source group: `group-005280-d7b4110f5319`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [config.txt](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/groupdel/03_groupdel_gshadow_open_failure/config.txt)
- **Purpose**: Defines the minimal account/group fixture for this failure test.
- **Important symbols/config**: `group foo, GID 1000` creates a target group (`foo`) that `groupdel` will attempt to delete.
- **Dependencies**: Consumed by shared test harness logic (from `common/config.sh`) when preparing `/etc/{group,gshadow,...}` test state.
- **Integration role**: Supplies deterministic input state so the failure path test is about gshadow-open behavior, not missing-group behavior.
- **Risks**: If fixture parsing rules change or another test contaminates state, the expected `groupdel foo` path may not be exercised.
- **Study notes**: Verify fixture format compatibility in the common setup scripts if this test starts failing before execution reaches the injected open failure.

### [groupdel.test](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/groupdel/03_groupdel_gshadow_open_failure/groupdel.test)
- **Purpose**: Regression test that `groupdel` reports failure when `/etc/gshadow` cannot be opened, and does not modify account databases.
- **Important symbols/configuration**:
  - `set -e` for strict shell error handling.
  - Sources `../../../common/config.sh` and `../../../common/log.sh`.
  - `save_config` / `restore_config` and `trap` enforce cleanup and failure logging.
  - Fault injection: `LD_PRELOAD=../../../common/open_RDWR_failure.so` with `FAILURE_PATH=/etc/gshadow`.
  - Expected exit status: `10`.
  - Expected stderr checked via `diff -au data/groupdel.err tmp/groupdel.err`.
  - Postcondition checks: `compare_file.pl` confirms `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` unchanged.
- **Dependencies**:
  - Shared harness scripts (`config.sh`, `log.sh`), injected shared object (`open_RDWR_failure.so`), expected-output fixture (`data/groupdel.err`), and file comparator (`compare_file.pl`).
- **Integration role**: Part of failure-suite coverage for `groupdel`; validates both user-visible diagnostics and atomicity/no partial writes on gshadow open failure.
- **Risks**:
  - Brittle to exact stderr wording/formatting changes.
  - Exit-code coupling (`10`) may break if upstream error code mapping changes.
  - `LD_PRELOAD`-based injection can be environment-sensitive (loader behavior, hardening, path differences).
- **Study notes**:
  - If flaky, inspect `open_RDWR_failure.so` behavior and whether `groupdel` uses the expected open path on the tested platform.
  - Check `data/groupdel.err` first when failures are only in message diff; check compare outputs when failures suggest unintended file mutation.

