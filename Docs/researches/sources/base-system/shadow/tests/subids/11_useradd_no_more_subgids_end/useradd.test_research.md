# Research: sources/base-system/shadow/tests/subids/11_useradd_no_more_subgids_end/useradd.test

Source group: `group-007018-d476fbf3d2c8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/subids/11_useradd_no_more_subgids_end/config.txt`
- **Purpose**: Per-test config override file, but currently empty.
- **Important symbols/config**: None defined here; behavior is likely inherited from shared test harness defaults (`save_config`, `change_config`, fixture layout under `config/`).
- **Dependencies**: Indirectly depends on the common test framework that reads/uses this file.
- **Integration role**: Placeholder for scenario-specific setup; empty state signals this test does not need extra key/value overrides beyond fixture files.
- **Risks**: Easy to assume this file is unused; framework semantics may still require its presence.
- **Study notes**: Check `../../common/config.sh` to confirm whether empty `config.txt` is intentional no-op vs. required marker.

### `sources/base-system/shadow/tests/subids/11_useradd_no_more_subgids_end/useradd.test`
- **Purpose**: Validates `useradd` fails when no subordinate GIDs are available in `/etc/subgid`, and that system account files remain unchanged.
- **Important symbols/configuration**:
  - `set -e`: abort on unexpected command failure.
  - `trap 'log_status ... "FAILURE"; restore_config' 0`: always restore system config unless test reaches explicit success cleanup.
  - `useradd foo 2>tmp/useradd.err && exit 1 || { status=$?; }`: expects failure; captures exit status.
  - `test "$status" = "18"`: asserts specific error code.
  - Golden-output check: `diff -au data/useradd.err tmp/useradd.err`.
  - Integrity checks: compares `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`, `/etc/subgid`, `/etc/subuid` against fixtures.
- **Dependencies**:
  - Shared harness: `../../common/config.sh`, `../../common/log.sh`, `save_config`, `change_config`, `restore_config`.
  - Helper script: `../../common/compare_file.pl`.
  - External commands: `useradd`, `diff`, shell utilities.
  - Fixture files under `config/etc/*` and `data/useradd.err`.
- **Integration role**: Regression test in shadow’s subid suite; enforces failure-path correctness (status + stderr) and no partial state mutation.
- **Risks**:
  - Exit code `18` may vary across versions/platform patches.
  - Error text diff is brittle to wording/localization changes.
  - Requires privileged/system-level test environment manipulating real `/etc/*` via harness redirection/setup.
  - Uses `trap ... 0` (legacy EXIT pattern); subtle behavior differences across shells are possible.
- **Study notes**:
  - Confirm why expected code is `18` (map to shadow/useradd error enum).
  - Inspect `change_config` implementation to see how `/etc/subgid` exhaustion is staged.
  - This test’s core invariant: failed user creation must be atomic (no account DB writes).

