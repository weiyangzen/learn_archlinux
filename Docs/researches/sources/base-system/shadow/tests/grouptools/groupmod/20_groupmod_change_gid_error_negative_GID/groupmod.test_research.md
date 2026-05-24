# Research: sources/base-system/shadow/tests/grouptools/groupmod/20_groupmod_change_gid_error_negative_GID/groupmod.test

Source group: `group-006236-9ccc334f63da`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/groupmod/20_groupmod_change_gid_error_negative_GID/config.txt`

- **Purpose**: Minimal fixture declaration for the test scenario; it defines at least one group entry (`foo`, GID `1000`) used when assembling test-side account database files.
- **Important symbols/configuration**: Single line `group foo, GID 1000`.
- **Dependencies**: Consumed indirectly by shared test harness logic (`change_config`/fixture generation from common scripts), not by direct shell commands in this file.
- **Integration role**: Provides deterministic input state for the `groupmod` negative-GID validation test case directory.
- **Risks/observations**: The test script operates on group `bar`, while this file explicitly names `foo`; this implies additional fixture data exists elsewhere (likely generated/common defaults). If that external assumption changes, the test can fail for the wrong reason.
- **Study notes**: Treat this file as declarative seed data, not a full account DB snapshot.

## FILE: `sources/base-system/shadow/tests/grouptools/groupmod/20_groupmod_change_gid_error_negative_GID/groupmod.test`

- **Purpose**: Verifies `groupmod` rejects an invalid negative GID (`-1001`) and leaves account files unchanged.
- **Important symbols/configuration**:
  - `set -e` for fail-fast behavior.
  - Harness calls: `save_config`, `change_config`, `restore_config`, `log_start`, `log_status`.
  - Failure trap: `trap '...FAILURE...restore_config' 0` until success path clears it.
  - Core assertion: `groupmod -g -1001 bar` must fail with exit status `3`.
  - Error-text assertion via `diff -au data/groupmod.err tmp/groupmod.err`.
  - Integrity assertions via `compare_file.pl` on `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.
- **Dependencies**:
  - Shared scripts: `../../../common/config.sh`, `../../../common/log.sh`, `../../../common/compare_file.pl`.
  - System/tool deps: `groupmod`, `diff`, `cat`, shell utilities.
  - Expected output fixture: `data/groupmod.err`.
- **Integration role**: Negative-path regression test in Shadow’s `grouptools/groupmod` suite, ensuring input validation and non-mutation guarantees for invalid GID input.
- **Risks/observations**:
  - Hard-coded expected status `3` may be version-sensitive if `groupmod` error code mapping changes.
  - Message diff is strict; localization or wording changes can break test even when behavior is correct.
  - Operates against `/etc/*` paths, relying on harness redirection/sandboxing; misconfigured harness could affect host state.
  - Uses group `bar` without showing its origin in this file, creating an implicit fixture dependency.
- **Study notes**:
  - This test checks both control-plane correctness (exit code/error text) and data-plane safety (no file modifications).
  - Good exemplar for destructive-command negative testing pattern: run-invalid-op, assert exact failure contract, then verify full state immutability.

