# Research: sources/base-system/shadow/tests/newusers/56_locked_gshadow/newusers.test

Source group: `group-006810-ed121ed04990`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/newusers/56_locked_gshadow/config.txt`
- **Purpose**: No content in provided snapshot; likely a placeholder for test-local config overrides.
- **Important symbols/configuration**: None visible.
- **Dependencies**: Indirectly depends on the shared test harness expecting this path.
- **Integration role**: Exists within the test case directory structure; may be required by convention even when empty.
- **Risks**: Easy to assume behavior from this file, but there is no observable configuration here.
- **Study notes**: Confirm whether harness reads this file implicitly (via `save_config/change_config`) before relying on it.

## FILE: `sources/base-system/shadow/tests/newusers/56_locked_gshadow/newusers.test`
- **Purpose**: Validates `newusers` behavior when `/etc/gshadow` is already locked (`/etc/gshadow.lock` exists). It expects a warning/error path, exit status `1`, and no account DB mutations.
- **Important symbols/configuration**:
  - `set -e`: fail-fast shell behavior.
  - `. ../../common/config.sh`, `. ../../common/log.sh`: shared test helpers.
  - `save_config`, `change_config`, `restore_config`: environment/system file setup and rollback hooks.
  - `trap '...; restore_config; rm -f /etc/gshadow.lock' 0`: cleanup on exit (including failures).
  - `newusers data/newusers.list 2>tmp/usage.out && exit 1 || { status=$?; }`: captures expected failure status.
  - `diff -au data/usage.out tmp/usage.out`: exact stderr contract check.
  - `../../common/compare_file.pl ... /etc/{passwd,group,shadow,gshadow}`: asserts no changes.
- **Dependencies**:
  - Runtime tools: `newusers`, `diff`, `touch`, shell.
  - Test assets: `data/newusers.list`, `data/usage.out`, baseline `config/etc/*`.
  - Shared scripts/perl helper in `../../common/`.
  - Writable `/etc` test environment.
- **Integration role**: Negative-path regression test in shadow’s `newusers` suite; enforces lock-handling correctness and atomicity (no partial writes).
- **Risks**:
  - Touches `/etc/*` and lock files; unsafe outside isolated test environments.
  - Output diff is strict; localization/message wording drift can break test.
  - Lock-file semantics can be timing-sensitive if other processes access `/etc/gshadow`.
- **Study notes**:
  - Inspect `data/usage.out` to see exact expected diagnostic.
  - Inspect `config.sh` for how `/etc` is sandboxed/redirected.
  - Verify whether status `1` is stable across shadow versions/platforms.

