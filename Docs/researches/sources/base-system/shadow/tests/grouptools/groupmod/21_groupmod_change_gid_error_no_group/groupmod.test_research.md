# Research: sources/base-system/shadow/tests/grouptools/groupmod/21_groupmod_change_gid_error_no_group/groupmod.test

Source group: `group-006240-d825286c2204`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/groupmod/21_groupmod_change_gid_error_no_group/config.txt`

### Purpose
Defines initial fixture data for this test case: one group entry (`foo`, GID `1000`) before running `groupmod` validation logic.

### Important symbols / configuration
- `group foo, GID 1000`: minimal group-state seed used by the shared test harness when materializing `/etc/group` and related files.

### Dependencies
- Consumed indirectly by shared test framework helpers (`save_config`/`change_config`) sourced in the test script.
- Relies on surrounding `config/etc/*` snapshots (referenced later by file comparisons).

### Integration role
Provides deterministic baseline so the test can verify that an invalid `groupmod` invocation does **not** mutate account databases.

### Risks
- Very minimal fixture; if harness parsing rules change, this compact format could break silently.
- Only one group entry may miss edge behavior in denser group databases.

### Study notes
- Treat this as declarative input to the test framework, not runtime shell logic.
- Correlate with `config/etc/group` expected outputs to confirm how this line is expanded.

---

## FILE: `sources/base-system/shadow/tests/grouptools/groupmod/21_groupmod_change_gid_error_no_group/groupmod.test`

### Purpose
Negative test for `groupmod`: verifies failure when `-g 1001` is provided **without a group name argument** (despite an existing `/etc/group.lock` being created first).

### Important symbols / configuration
- `set -e`: abort on unhandled errors; script uses guarded command pattern to capture expected failure.
- Sourced helpers:
  - `../../../common/config.sh` (`save_config`, `change_config`, `restore_config`)
  - `../../../common/log.sh` (`log_start`, `log_status`)
- Trap:
  - `trap '... restore_config; rm -f /etc/group.lock' 0` ensures cleanup + failure logging on exit unless cleared.
- Core assertion flow:
  1. `touch /etc/group.lock`
  2. Run `groupmod -g 1001` with stderr redirected to `tmp/groupmod.err`
  3. Expect non-zero status captured in `status`
  4. Assert `status == 2`
  5. `diff -au data/groupmod.err tmp/groupmod.err` to verify exact error text
  6. Compare `/etc/{passwd,group,shadow,gshadow}` against fixture files to ensure no mutation

### Dependencies
- System binary: `groupmod` from shadow tools.
- Test utilities: `diff`, `cat`, shell builtins, Perl comparator `../../../common/compare_file.pl`.
- Writable test environment capable of creating/removing `/etc/group.lock` and replacing `/etc/*` via harness.

### Integration role
Part of shadow’s grouptools regression suite; enforces CLI argument validation contract (exit code and stderr) and state immutability on failure paths.

### Risks
- Brittle stderr golden-file comparison (`data/groupmod.err`) can fail on wording/localization changes.
- Assumes exit code `2` remains stable across versions.
- Manipulating `/etc/group.lock` can interact poorly outside isolated test environments.
- `set -e` + complex command grouping can hide subtle control-flow regressions if modified carelessly.

### Study notes
- This case is specifically “missing group operand,” not lock-file contention, even though lock setup is present.
- The database integrity checks are as important as the status/error assertions; they validate transactional safety on invalid invocation.

