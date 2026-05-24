# Research: sources/base-system/shadow/tests/grouptools/groupmod/17_groupmod_change_gid_error_locked_group/groupmod.test

Source group: `group-006224-8330814ff1c3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/groupmod/17_groupmod_change_gid_error_locked_group/config.txt`

### Purpose
Defines initial test fixture data for the target group: `foo` with GID `1000`.

### Important symbols / configuration
- `group foo, GID 1000`
  - This is the precondition for attempting `groupmod -g 1001 foo` in the test script.

### Dependencies
- Consumed indirectly by the test harness (`save_config` / `change_config`) to prepare `/etc/group` and related files.

### Integration role
- Minimal declarative input for this specific negative-path test case (locked group file).

### Risks
- If fixture parsing format changes in the harness, this single-line config may silently stop applying as intended.

### Study notes
- Verify where `config.txt` is transformed into `config/etc/group` to confirm exact fixture pipeline semantics.


## FILE: `sources/base-system/shadow/tests/grouptools/groupmod/17_groupmod_change_gid_error_locked_group/groupmod.test`

### Purpose
Validates that `groupmod` fails correctly when `/etc/group` is locked, and does not mutate account databases.

### Important symbols / configuration
- `set -e`: fail-fast shell behavior.
- `trap '... restore_config; rm -f /etc/group.lock' 0`: cleanup + failure logging on exit.
- `touch /etc/group.lock`: injects lock condition.
- `groupmod -g 1001 foo 2>tmp/groupmod.err && exit 1 || { status=$?; }`
  - Enforces expected failure path and captures exit code.
- `test "$status" = "10"`: asserts expected error status.
- `diff -au data/groupmod.err tmp/groupmod.err`: asserts exact stderr message.
- `compare_file.pl ... /etc/{passwd,group,shadow,gshadow}`: asserts no file changes.

### Dependencies
- Common harness scripts:
  - `../../../common/config.sh` (`save_config`, `change_config`, `restore_config`)
  - `../../../common/log.sh` (`log_start`, `log_status`)
- Tools/files:
  - `groupmod` binary
  - `diff`, `touch`, `cat`, `rm`, `test`
  - `../../../common/compare_file.pl`
  - Baselines under `config/etc/*` and expected stderr in `data/groupmod.err`

### Integration role
- Negative regression test in Shadow’s `grouptools/groupmod` suite, specifically lock-handling behavior and immutability guarantees under failure.

### Risks
- Requires privilege/environment where writing `/etc/group.lock` is allowed; can fail for environment reasons unrelated to `groupmod`.
- Strict stderr diff may be brittle across localization or wording changes.
- Exit code contract (`10`) is hard-coded; upstream behavior changes will break test.

### Study notes
- This test checks both API contract (exit code + message) and side-effect safety (no mutation of four account files), making it a high-value guard for failure-path correctness.
- The echo label “Check the passwd file...” appears while validating multiple files; harmless, but readability could improve with consistent labeling.

