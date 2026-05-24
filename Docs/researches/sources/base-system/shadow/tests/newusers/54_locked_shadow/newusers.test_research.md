# Research: sources/base-system/shadow/tests/newusers/54_locked_shadow/newusers.test

Source group: `group-006804-bb025bedc442`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/base-system/shadow/tests/newusers/54_locked_shadow/config.txt](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/newusers/54_locked_shadow/config.txt)
- **Purpose**: Per-test config override file; currently empty.
- **Important symbols/configuration**: None defined in this file (0 bytes).
- **Dependencies**: Indirectly depends on `../../common/config.sh` behavior (`save_config`/`change_config`/`restore_config`) and the test-local `config/etc/*` fixture files rather than text in `config.txt`.
- **Integration role**: Acts as a placeholder in the `newusers` test-case layout; this case relies on filesystem fixtures and lockfile setup in script logic, not extra config directives.
- **Risks**: Easy to assume “missing data” when it is intentionally empty; behavior changes may be incorrectly attributed to this file.
- **Study notes**: In this test family, `config.txt` may be empty for cases that do not need explicit policy overrides (e.g., no UID/GID range tweaks).

### FILE: [sources/base-system/shadow/tests/newusers/54_locked_shadow/newusers.test](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/newusers/54_locked_shadow/newusers.test)
- **Purpose**: Verifies `newusers` failure path when `/etc/shadow` is already locked (`/etc/shadow.lock` exists).
- **Important symbols/configuration**:
  - `set -e`: fail-fast shell behavior.
  - `. ../../common/config.sh`, `. ../../common/log.sh`: shared harness for environment mutation and structured logging.
  - `trap '... restore_config; rm -f /etc/shadow.lock' 0`: cleanup guard on exit.
  - `touch /etc/shadow.lock`: injects lock condition.
  - `newusers data/newusers.list 2>tmp/usage.out && exit 1 || { status=$?; }`: expects command failure and captures non-zero exit.
  - `test "$status" = "1"`: asserts expected exit code.
  - `diff -au data/usage.out tmp/usage.out`: asserts exact stderr text.
  - `compare_file.pl ... /etc/{passwd,group,shadow,gshadow}`: asserts no account DB mutation.
- **Dependencies**:
  - Runtime tools: `newusers`, `touch`, `diff`, POSIX shell utilities.
  - Test fixtures: `data/newusers.list`, `data/usage.out`, `config/etc/*`.
  - Privileged file access to `/etc/*` and `/etc/shadow.lock`.
- **Integration role**: Negative/integrity test in Shadow’s `newusers` suite; confirms correct lock handling, user-facing diagnostics, and transactional safety (no partial writes).
- **Risks**:
  - Host-impact risk if run outside isolated test env (writes real `/etc`).
  - Error-text assertion is brittle across localization/message wording changes.
  - Lockfile semantics can vary by platform/toolchain, potentially causing false failures.
- **Study notes**:
  - This case checks both **behavioral contract** (exit code + stderr) and **state contract** (no file changes).
  - The `|| { status=$?; }` pattern is key under `set -e` to allow expected failure without aborting the script.

