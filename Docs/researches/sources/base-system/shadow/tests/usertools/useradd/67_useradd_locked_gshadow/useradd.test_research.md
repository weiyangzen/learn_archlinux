# Research: sources/base-system/shadow/tests/usertools/useradd/67_useradd_locked_gshadow/useradd.test

Source group: `group-007961-29b048d7143a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/useradd/67_useradd_locked_gshadow/config.txt`
- **Purpose**: Placeholder config artifact for this test case directory; currently empty.
- **Important symbols/configuration**: None defined in this file.
- **Dependencies**: Indirectly part of the test layout expected by shared test tooling, but no direct content-level dependency.
- **Integration role**: Serves as a conventional file in the test case bundle; actual behavioral setup is handled in `useradd.test` plus shared `common/*.sh`.
- **Risks**: Empty file can be misleading if readers assume it provides overrides. Test behavior must not rely on anything here.
- **Study notes**: Confirm whether other test cases use non-empty `config.txt` to drive `change_config` behavior; here, there is no local config payload.

### `sources/base-system/shadow/tests/usertools/useradd/67_useradd_locked_gshadow/useradd.test`
- **Purpose**: Validates that `useradd` fails when `/etc/gshadow` is lock-blocked (`/etc/gshadow.lock` exists), and that no account database files are modified.
- **Important symbols/configuration**:
  - `set -e`: aborts on unhandled command failures.
  - Sourced helpers: `../../../common/config.sh`, `../../../common/log.sh`.
  - `save_config`, `change_config`, `restore_config`: snapshot/mutate/restore NSS account files for test isolation.
  - `trap '...; restore_config; rm -f /etc/gshadow.lock' 0`: cleanup + failure logging on exit unless cleared.
  - Expected exit status: `10`.
  - Expected stderr fixture: `data/useradd.err`.
- **Dependencies**:
  - Runtime tools: `useradd`, `diff`, `touch`, shell utilities.
  - Test infra: `compare_file.pl`, common shell helpers, fixture files under `config/etc/*` and `data/useradd.err`.
  - System files: `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`, and lock file path.
- **Integration role**: Negative-path regression test in shadow’s usertools suite, specifically guarding lock-handling behavior and atomicity (no partial writes).
- **Risks**:
  - Requires privilege to create `/etc/gshadow.lock` and run `useradd`; environment-sensitive.
  - Uses real `/etc/*` paths; safety depends on `save_config`/`restore_config` correctness.
  - Exit code `10` and exact stderr text are strict and may vary across implementations/patches.
- **Study notes**:
  - The core invariant is twofold: correct failure signal (status + message) and zero mutation of all four account DB files.
  - The explicit lock-file removal before assertions ensures later checks are about `useradd` behavior, not ongoing lock state.

