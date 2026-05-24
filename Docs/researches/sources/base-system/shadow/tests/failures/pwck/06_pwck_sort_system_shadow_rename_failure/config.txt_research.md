# Research: sources/base-system/shadow/tests/failures/pwck/06_pwck_sort_system_shadow_rename_failure/config.txt

Source group: `group-005423-810a20fbed14`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/failures/pwck/06_pwck_sort_system_shadow_rename_failure/config.txt`

- **Purpose**: Minimal fixture input for this failure-case test; declares one group-like record: `group foo, GID 1000`.
- **Important symbols/config**: Only one datum (`foo`, GID `1000`), likely used by the test harness when building temporary account files.
- **Dependencies**: Consumed indirectly by surrounding test infrastructure (not by this file itself).
- **Integration role**: Keeps fixture state small so the `pwck -s` rename-failure behavior is isolated.
- **Risks**: Format is harness-specific and not self-describing; if parser expectations change, this fixture may silently become invalid.
- **Study notes**: Confirm exact parser/consumer in `../../../common/config.sh` (or related helpers) to verify semantics of this line format.

## `sources/base-system/shadow/tests/failures/pwck/06_pwck_sort_system_shadow_rename_failure/pwck.test`

- **Purpose**: Negative test validating that `pwck -s` reports write failure on `/etc/shadow` and exits with the expected error code, without corrupting account files.
- **Important symbols/configuration**:
  - `set -e`: fail-fast behavior.
  - `trap '... restore_config' 0`: always restore test config, mark failure unless explicitly cleared.
  - `LD_PRELOAD=.../rename_failure.so FAILURE_PATH=/etc/shadow pwck -s`: fault injection for rename on shadow file.
  - Expected status: `5` (`test "$status" = "5"`).
  - Stderr golden check: `diff -au data/pwck.err tmp/pwck.err`.
  - File integrity checks via `compare_file.pl` for `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.
- **Dependencies**:
  - Harness libs: `../../../common/config.sh`, `../../../common/log.sh`.
  - Fault injector: `../../../common/rename_failure.so`.
  - Comparator: `../../../common/compare_file.pl`.
  - Fixtures/goldens: `data/pwck.err`, `data/passwd`, `config/etc/{group,shadow,gshadow}`.
  - System/tooling: `pwck`, shell utilities (`diff`, `cat`, `rm`).
- **Integration role**: Part of `shadow` failure-suite coverage; ensures transactional safety and correct diagnostics when shadow-file update rename fails.
- **Risks**:
  - Brittle to exact stderr text (golden diff can fail on wording/localization changes).
  - Assumes stable exit-code contract (`5`).
  - Relies on LD_PRELOAD behavior and path matching (`/etc/shadow`), which can vary by build/runtime environment.
  - Test label says “Sort group” while command is `pwck -s`; message may be copy/paste and can confuse maintenance.
- **Study notes**:
  - Trace expected code `5` to `pwck` source/error mapping for long-term stability.
  - Review `rename_failure.so` matching logic to confirm it intercepts the intended rename call path.
  - Check whether stderr golden is locale-sensitive and whether test enforces `LC_ALL=C`.

