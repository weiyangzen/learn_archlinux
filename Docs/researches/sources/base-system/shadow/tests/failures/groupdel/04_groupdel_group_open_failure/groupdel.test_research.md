# Research: sources/base-system/shadow/tests/failures/groupdel/04_groupdel_group_open_failure/groupdel.test

Source group: `group-005284-15c2edc21dc4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config.txt` — `tests/failures/groupdel/04_groupdel_group_open_failure/config.txt`

### Purpose
Defines minimal account fixture input for this failure test case: one group entry (`foo`, GID `1000`).

### Important symbols / configuration
- `group foo, GID 1000`
  - Test precondition: target group exists before `groupdel foo` is executed.

### Dependencies
- Consumed indirectly by the shared test harness (`save_config` / `change_config`) from common scripts.
- Depends on parser conventions used by the shadow test framework’s config loader.

### Integration role
Provides deterministic initial state so `groupdel` failure behavior can be isolated to file-open failure injection, not missing-group logic.

### Risks
- If fixture parsing rules change, this shorthand format could silently stop applying expected state.
- Very minimal fixture may miss interactions with supplementary users/groups.

### Study notes
- Verify how `config.txt` is transformed into `config/etc/*` files in common harness scripts.
- Confirm whether GID `1000` has any special assumptions in neighboring tests.

---

## `groupdel.test` — `tests/failures/groupdel/04_groupdel_group_open_failure/groupdel.test`

### Purpose
Validates that `groupdel`:
1. Fails when it cannot open `/etc/group` for read/write.
2. Returns exit status `10`.
3. Emits expected error output.
4. Leaves all account databases unchanged.

### Important symbols / configuration
- `set -e`: fail-fast shell behavior.
- `. ../../../common/config.sh`, `. ../../../common/log.sh`: shared harness utilities.
- `save_config`, `change_config`, `restore_config`: snapshot/apply/revert test filesystem state.
- `trap 'log_status ... "FAILURE"; restore_config' 0`: ensures cleanup on any exit path.
- Fault injection:
  - `LD_PRELOAD=../../../common/open_RDWR_failure.so`
  - `FAILURE_PATH=/etc/group`
- Exit-code assertion: `test "$status" = "10"`.
- Output assertion: `diff -au data/groupdel.err tmp/groupdel.err`.
- Integrity checks:
  - `compare_file.pl config/etc/{passwd,group,shadow,gshadow} /etc/...`

### Dependencies
- Runtime: `groupdel` binary from shadow suite.
- Shared scripts/libs in `tests/common/`.
- `open_RDWR_failure.so` preload shim for syscall-level open failure simulation.
- Golden file `data/groupdel.err`.
- Perl helper `compare_file.pl`.

### Integration role
This is a negative-path regression test in the shadow `groupdel` failure suite, specifically covering error handling for group-file open failures and non-destructive behavior under failure.

### Risks
- `LD_PRELOAD`-based tests can be environment-sensitive (loader behavior, sanitizer/toolchain differences).
- Exact stderr diff can be brittle across localization/message wording changes.
- Hardcoded status `10` ties test to current error-code contract; upstream changes can break test without functional regression.
- Uses real `/etc/*` paths inside harness-controlled environment; misconfigured isolation could be dangerous.

### Study notes
- Confirm exit-code mapping documentation for `groupdel` status `10`.
- Inspect `open_RDWR_failure.so` implementation to understand exact open flags/paths intercepted.
- Check whether locale is forced in test harness; if not, stderr matching may need locale pinning.

