# Research: sources/base-system/systemd/test/test-path-util/script.sh

Source group: `group-009163-0eb53c71f39f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/test/test-path-util/script.sh`

**Purpose**
- Minimal shell helper used by a `systemd` path-utility test.
- Verifies basic invocation behavior (`$0`, argument passing) and prints deterministic output for assertions.

**Important symbols / behavior**
- `echo "$0 $*"`: emits invoked path plus full argument list.
- `basename "$0"` check:
  - `test "$(basename "$0")" = "script.sh" || exit 1`
  - Fails with exit code `1` if called under unexpected script name.
- First-argument check:
  - `test "$1" = "--version" || exit 2`
  - Fails with exit code `2` unless first arg is exactly `--version`.
- Success message:
  - `echo "Life is good"` only on passing checks.

**Dependencies**
- POSIX `sh`.
- Standard utilities/shell builtins: `echo`, `test`, `basename`.

**Integration role**
- Acts as a predictable fixture target for tests in `test-path-util`, likely to validate path resolution/execution semantics and argument forwarding.
- Distinct exit codes enable the test harness to identify which condition failed.

**Risks / edge cases**
- Uses `$*` (joined args) rather than `"$@"`; fine for simple logging, but loses per-argument quoting fidelity.
- Assumes `basename` availability in test environment.
- Strict filename check means symlinked/renamed invocation intentionally fails.

**Study notes**
- Good example of a “test probe” script: tiny surface area, explicit checks, deterministic outputs and exit codes.
- If tests become flaky, inspect how the harness invokes this file (path/name and first arg).

