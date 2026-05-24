# Research: sources/base-system/shadow/tests/usertools/33_usermod-u_existing_UID/usermod.test

Source group: `group-007438-134fc1016781`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/33_usermod-u_existing_UID/config.txt`

- **Purpose**: Declares initial account-state assumptions for the test scenario: `foo` has UID `1000`, `foo2` has UID `1001`.
- **Important symbols/configuration**:
  - `foo` / `foo2`: fixture users.
  - UID collision target: `1001` (already assigned to `foo2`).
- **Dependencies**: Consumed indirectly by the test harness setup (`save_config` / `change_config`) to seed `/etc/{passwd,group,shadow,gshadow}` test state.
- **Integration role**: Provides deterministic preconditions for negative `usermod -u` behavior testing.
- **Risks**:
  - If fixture provisioning diverges from this file, assertions in `usermod.test` can fail for the wrong reason.
  - Implicit reliance on test harness correctly mapping this config into live test files.
- **Study notes**: This file is declarative only; behavior is enforced in `usermod.test` via post-checks against `config/etc/*`.

## FILE: `sources/base-system/shadow/tests/usertools/33_usermod-u_existing_UID/usermod.test`

- **Purpose**: Verifies `usermod` rejects changing `foo` to an already-used UID (`1001`) and leaves account databases unchanged.
- **Important symbols/configuration**:
  - `set -e`: fail-fast shell behavior.
  - `log_start`, `log_status`: structured test logging.
  - `save_config`, `change_config`, `restore_config`: fixture lifecycle hooks.
  - `trap '... restore_config' 0`: ensures cleanup and failure logging on exit.
  - `usermod -u 1001 foo`: operation under test.
  - Expected exit status: `4` (as asserted by `test "$status" = "4"`).
  - Error output check: `diff -au data/usermod.err tmp/usermod.err`.
  - Integrity checks: `compare_file.pl` against `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.
- **Dependencies**:
  - Shared framework scripts: `../../common/config.sh`, `../../common/log.sh`, `../../common/compare_file.pl`.
  - Fixture files under `config/` and expected stderr under `data/usermod.err`.
  - System command: `usermod`.
- **Integration role**: Negative-path regression test in shadow’s usertools suite, validating both API contract (error/exit code) and no side effects on identity databases.
- **Risks**:
  - Exit-code expectation is hardcoded; platform/version differences in `usermod` codes could cause brittle failures.
  - Stderr comparison is exact; minor wording/localization changes can fail the test without functional regression.
  - Requires clean harness-managed `/etc/*` redirection; misconfiguration could affect host state or produce false positives.
- **Study notes**:
  - The `&& exit 1 || { status=$?; }` pattern intentionally treats success as failure and captures expected nonzero status.
  - The test asserts transactional behavior: failed UID change must not mutate any of the four account files.

