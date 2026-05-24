# Research: sources/base-system/shadow/tests/cktools/grpck/26_grpck_no_gshadow_file/config.txt

Source group: `group-004907-ad3106f4f30c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config.txt` — `sources/base-system/shadow/tests/cktools/grpck/26_grpck_no_gshadow_file/config.txt`

### Purpose
Defines the scenario intent for this test case: validate `grpck` behavior when `/etc/gshadow` is missing.

### Important symbols / configuration
- Commented credentials and users:
  - `root password: rootF00barbaz`
  - `myuser password: myuserF00barbaz`
  - `user foo, in group users`
- These lines look like test-environment documentation rather than executable config in this file itself.

### Dependencies
- Indirectly depends on the surrounding shadow test harness that provisions users/groups/files based on `config/` fixtures.

### Integration role
Acts as human-readable test metadata for case `26_grpck_no_gshadow_file`, helping explain expected account/group context while the shell test performs checks.

### Risks
- Drift risk: comments may become stale if fixture users/groups change.
- No machine enforcement in this file; correctness relies on other fixture files and test script assertions.

### Study notes
- Treat this file as documentation for test setup assumptions, not as a source of executable logic.


## `grpck.test` — `sources/base-system/shadow/tests/cktools/grpck/26_grpck_no_gshadow_file/grpck.test`

### Purpose
Regression-style test ensuring `grpck -r` detects missing `/etc/gshadow`, returns expected nonzero status (`2`), and does not modify unrelated account databases.

### Important symbols / configuration
- `set -e`: fail fast except in guarded command blocks.
- Harness imports:
  - `. ../../../common/config.sh`
  - `. ../../../common/log.sh`
- Lifecycle controls:
  - `save_config`, `change_config`, `restore_config`
  - failure trap: `trap 'log_status "$0" "FAILURE"; restore_config' 0`
- Core action:
  - `rm -f /etc/gshadow`
  - `grpck -r >tmp/grpck.out && exit 1 || { status=$?; }`
- Assertions:
  - `test "$status" = "2"`
  - `diff -au data/grpck.out tmp/grpck.out` (exact stderr/stdout expectation file)
  - `compare_file.pl` against `/etc/passwd`, `/etc/group`, `/etc/shadow`
  - `test ! -f /etc/gshadow` confirms file remains absent
- Success path:
  - `log_status "$0" "SUCCESS"`
  - `restore_config`
  - `trap '' 0` clears exit trap

### Dependencies
- External tools: `grpck`, `diff`, shell builtins, `rm`, `cat`, `test`.
- Test framework scripts:
  - `common/config.sh` / `common/log.sh`
  - `common/compare_file.pl`
- Fixture files:
  - `data/grpck.out`
  - `config/etc/{passwd,group,shadow}`

### Integration role
Part of shadow’s `cktools/grpck` suite; validates diagnostic behavior and exit code semantics when group-shadow data is unavailable, while asserting no unintended file mutation.

### Risks
- Environment sensitivity: hardcoded `/etc/*` paths require isolated test environment; unsafe on host without sandboxing/chroot.
- Output brittleness: `diff` against exact `data/grpck.out` may fail on localized or version-variant messages.
- Exit-code contract coupling: assumes `grpck` uses `2` for this failure mode.

### Study notes
- The `&& exit 1 || { status=$?; }` pattern intentionally inverts success/failure capture under `set -e`.
- Strong focus on read-only behavior checks: confirms diagnostic failure without database rewrite side effects.

