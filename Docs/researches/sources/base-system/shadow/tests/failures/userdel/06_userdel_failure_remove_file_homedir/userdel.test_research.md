# Research: sources/base-system/shadow/tests/failures/userdel/06_userdel_failure_remove_file_homedir/userdel.test

Source group: `group-005544-e18e4e892370`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/userdel/06_userdel_failure_remove_file_homedir/config.txt`

- **Purpose**: Minimal fixture input declaring a single group entry (`foo`, GID `1000`) used by the test harness when preparing account/group databases.
- **Important symbols/configuration**:  
  - `group foo, GID 1000` (human-readable fixture directive format, interpreted by shared test setup scripts).
- **Dependencies**: Consumed indirectly by shared helpers sourced in `userdel.test` (`common/config.sh`), not by shell logic in this file.
- **Integration role**: Ensures group state is deterministic before running the `userdel -r` failure-path test.
- **Risks**: If fixture parsing rules change in `common/config.sh`, this shorthand line could silently stop mapping to expected `/etc/group` content.
- **Study notes**: Verify fixture DSL semantics in the common config helper to confirm exactly which files (`group`, `gshadow`) are generated/updated.

### FILE: `sources/base-system/shadow/tests/failures/userdel/06_userdel_failure_remove_file_homedir/userdel.test`

- **Purpose**: Regression/failure test validating that `userdel -r` reports a deletion failure from a user home directory and exits with the expected error status while leaving account database files in expected final state.
- **Important symbols/configuration**:
  - `set -e`: fail fast, with explicit exception handling around the expected failing command.
  - `trap ... restore_config`: cleanup and status logging on exit; trap is tightened after creating `/home/foo`.
  - `LD_PRELOAD=.../unlink_failure.so` with `FAILURE_PATH=/home/foo/bar/baz`: fault injection forcing unlink/remove failure on a specific file path.
  - Expected exit code: `12` (`test "$status" = "12"`).
  - Error output oracle: `diff -au data/userdel.err tmp/userdel.err`.
  - Final DB integrity checks via `compare_file.pl` against `passwd`, `group`, `shadow`, `gshadow`.
- **Dependencies**:
  - Shared shell libs: `../../../common/config.sh`, `../../../common/log.sh`.
  - Fault-injection shared object: `../../../common/unlink_failure.so`.
  - Comparator script: `../../../common/compare_file.pl`.
  - Fixture files under `data/` and writable `tmp/`.
  - System command under test: `userdel`.
- **Integration role**: Part of Shadow’s `tests/failures/userdel` suite; specifically exercises partial home-removal failure behavior and validates both user-visible diagnostics and persistent account-file outcomes.
- **Risks**:
  - Hardcoded expected status `12` may be platform/build dependent if error code mappings change.
  - Exact stderr diff is brittle to wording/format changes in `userdel`.
  - Uses real `/home/foo`; parallel test runs or pre-existing state could conflict if isolation is weak.
  - `set -e` plus compound command logic is subtle; future edits can accidentally bypass intended failure capture.
- **Study notes**:
  - Review `unlink_failure.so` implementation to understand which libc/file operations are intercepted (unlink vs rmdir vs remove).
  - Cross-check `data/userdel.err` and `data/*` account snapshots to map expected transactional behavior after failure.
  - Confirm why status `12` is semantically chosen in Shadow’s `userdel` codepath/documentation.

