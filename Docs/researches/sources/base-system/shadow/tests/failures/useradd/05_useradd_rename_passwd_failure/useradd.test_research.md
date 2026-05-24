# Research: sources/base-system/shadow/tests/failures/useradd/05_useradd_rename_passwd_failure/useradd.test

Source group: `group-005478-49c68bfd27dc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/failures/useradd/05_useradd_rename_passwd_failure/config.txt`
- **Purpose**: Declares initial test fixture state for this scenario: a group `foo` with GID `1000`.
- **Important symbols/configuration**: Single entry `group foo, GID 1000`; likely consumed by shared test setup (`change_config`) to seed mock `/etc` files.
- **Dependencies**: Indirectly depends on the test harness parser in `../../../common/config.sh` (not shown here).
- **Integration role**: Provides deterministic baseline data so `useradd foo` runs against known group/account state.
- **Risks**: If config format expectations in common scripts change, this fixture can silently mis-seed state and invalidate assertions.
- **Study notes**: Confirm exact grammar for `config.txt` entries in common harness; verify whether `foo` pre-existing group is required to avoid branch differences in `useradd`.

### `sources/base-system/shadow/tests/failures/useradd/05_useradd_rename_passwd_failure/useradd.test`
- **Purpose**: Validates `useradd` behavior when writing `/etc/passwd` fails during rename, ensuring correct exit status, error output, and no persistent corruption.
- **Important symbols/configuration**:
  - `set -e`: fail-fast shell behavior.
  - `save_config` / `restore_config` / `change_config`: harness lifecycle.
  - `trap '... restore_config' 0`: cleanup on any exit path.
  - Fault injection: `LD_PRELOAD=../../../common/rename_failure.so` with `FAILURE_PATH=/etc/passwd`.
  - Assertion points:
    - `useradd foo` must fail (`status=1`).
    - stderr must match `data/useradd.err` via `diff -au`.
    - `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` must match expected snapshots via `compare_file.pl`.
- **Dependencies**:
  - Shared scripts: `../../../common/config.sh`, `../../../common/log.sh`.
  - Shared tooling: `rename_failure.so`, `compare_file.pl`.
  - Local expected data: `data/useradd.err`, `config/etc/*`.
  - System binary under test: `useradd`.
- **Integration role**: Part of shadow’s failure-mode regression suite, specifically I/O atomicity/error-path handling for account creation.
- **Risks**:
  - Error-text diff is brittle to message wording/localization changes.
  - Hard-coded expected status `1` may break if implementation changes exit code mapping.
  - Relies on preload-based fault injection; environment/toolchain differences can make this flaky.
- **Study notes**:
  - Review `rename_failure.so` behavior to confirm it intercepts only target path and rename phase.
  - Cross-check whether cleanup is always safe under `set -e` and trap ordering.
  - Compare with sibling failure tests to see shared conventions for exit codes and stderr matching.

