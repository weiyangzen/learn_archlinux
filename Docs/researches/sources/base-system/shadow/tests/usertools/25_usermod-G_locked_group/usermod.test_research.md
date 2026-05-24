# Research: sources/base-system/shadow/tests/usertools/25_usermod-G_locked_group/usermod.test

Source group: `group-007406-ef81849ec12f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/usertools/25_usermod-G_locked_group/config.txt`

- **Purpose**: Placeholder config override file for this test case.
- **Important symbols/config**: File is empty, so this case does not add per-test config data here.
- **Dependencies**: Indirectly depends on `save_config` / `change_config` behavior from `../../common/config.sh`; any defaults come from shared test infrastructure, not this file.
- **Integration role**: Signals that the test should run with baseline fixture/config handling only.
- **Risks**: Easy to misread as missing data; behavior may actually be controlled elsewhere (`common` scripts and `config/etc/*` fixtures).
- **Study notes**: To understand effective setup, inspect shared helpers and fixture directories rather than this file.

## `sources/base-system/shadow/tests/usertools/25_usermod-G_locked_group/usermod.test`

- **Purpose**: Regression/behavior test ensuring `usermod -G` fails cleanly when `/etc/group` is locked (`/etc/group.lock` exists).
- **Important symbols/configuration**:
  - `set -e`: aborts on unexpected command failure.
  - `trap '...FAILURE...restore_config...rm -f /etc/group.lock' 0`: default exit trap marks failure unless explicitly cleared at success path.
  - `touch /etc/group.lock`: simulates lock contention.
  - `usermod -G bin foo 2>tmp/usermod.err && exit 1 || { status=$?; }`: expects failure; captures exit code.
  - `test "$status" = "10"`: asserts specific failure code (`10`).
  - `diff -au data/usermod.err tmp/usermod.err`: asserts exact stderr text.
  - `compare_file.pl ... /etc/{passwd,group,shadow,gshadow}`: asserts no account DB mutation on failure.
- **Dependencies**:
  - Shared harness scripts: `../../common/config.sh`, `../../common/log.sh`.
  - Test fixture files: `config/etc/*`, `data/usermod.err`.
  - Utilities: `usermod`, `diff`, `touch`, Perl checker script.
  - Requires privileges/environment allowing writes to `/etc` test targets.
- **Integration role**: Validates shadow-utils locking semantics plus atomicity/safety guarantees (no partial writes) under lock failure.
- **Risks**:
  - Hard-coded exit code/message may be brittle across versions/localization.
  - Uses real `/etc/*` paths; unsafe outside isolated test environment.
  - Relies on lock-file convention (`/etc/group.lock`) matching implementation.
- **Study notes**:
  - This case is both functional (`fails`) and integrity-oriented (`no files changed`).
  - Success path must clear EXIT trap (`trap '' 0`) to avoid false failure logging.

