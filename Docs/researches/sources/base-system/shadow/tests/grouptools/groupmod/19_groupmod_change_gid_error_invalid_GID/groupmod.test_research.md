# Research: sources/base-system/shadow/tests/grouptools/groupmod/19_groupmod_change_gid_error_invalid_GID/groupmod.test

Source group: `group-006232-bbf586d4f4de`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/groupmod/19_groupmod_change_gid_error_invalid_GID/config.txt`

### Purpose
Defines test-local account fixture data for this `groupmod` case.

### Important symbols / configuration
- `group foo, GID 1000`
  - Adds (or declares) a group fixture entry with numeric GID `1000`.

### Dependencies
- Consumed by the shared test harness invoked from `groupmod.test` (`save_config`, `change_config`, `restore_config` from `../../../common/config.sh`).
- Works alongside baseline fixture files under `config/etc/*` and shared defaults from the broader test suite.

### Integration role
- Provides deterministic pre-test identity data so file comparisons after the failed `groupmod` call can verify no unintended mutation.

### Risks
- The test command targets group `bar`, but this file only declares `foo`; this implies reliance on external/shared fixture state for `bar`. If shared fixture setup changes, the test may fail for the wrong reason.
- Sparse fixture definition can make the exact preconditions less obvious to future maintainers.

### Study notes
- Trace how `change_config` merges this file with common fixture data to confirm where `bar` originates.
- Verify whether `config/etc/group` includes `bar` in this test directory or inherited layers.

---

## FILE: `sources/base-system/shadow/tests/grouptools/groupmod/19_groupmod_change_gid_error_invalid_GID/groupmod.test`

### Purpose
Negative test ensuring `groupmod` rejects a non-numeric/invalid GID (`1001a`) and leaves account databases unchanged.

### Important symbols / configuration
- `set -e`: fail-fast behavior for unexpected command failures.
- Harness imports:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle controls:
  - `save_config`, `change_config`, `restore_config`
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0` for cleanup-on-exit
- Core assertion flow:
  - `groupmod -g 1001a bar 2>tmp/groupmod.err && exit 1 || { status=$?; }`
  - Expects `status` to be `"3"` (`test "$status" = "3"`).
  - Error output compared with golden file: `diff -au data/groupmod.err tmp/groupmod.err`.
- Postcondition checks:
  - `compare_file.pl` on `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` against `config/etc/*`.

### Dependencies
- Runtime `groupmod` binary behavior and exit-code contract.
- Shared shell helpers and perl comparator script.
- Golden error file: `data/groupmod.err`.
- Writable test temp path `tmp/groupmod.err`.

### Integration role
- Part of `shadow` grouptools regression suite validating input validation and non-destructive behavior on failure.
- Guards both UX contract (error message + exit code) and state integrity of system account files.

### Risks
- Exit code `3` is hard-coded; upstream behavior changes could cause brittle failures.
- Exact stderr diff is strict; localization/message wording changes can break test even if behavior is otherwise correct.
- Depends on `bar` existing in prepared fixtures; missing setup may produce misleading failures unrelated to invalid GID parsing.

### Study notes
- Confirm `groupmod` exit-code semantics in project docs/source for invalid GID parsing.
- Check whether stderr matching should be normalized to reduce locale/version fragility.
- Review neighboring tests in `groupmod` directory to understand the full error-code matrix and fixture conventions.

