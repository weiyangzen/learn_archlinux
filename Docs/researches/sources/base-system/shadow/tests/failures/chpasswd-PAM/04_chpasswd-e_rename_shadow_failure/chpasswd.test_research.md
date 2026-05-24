# Research: sources/base-system/shadow/tests/failures/chpasswd-PAM/04_chpasswd-e_rename_shadow_failure/chpasswd.test

Source group: `group-005211-49f0712347e5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/chpasswd-PAM/04_chpasswd-e_rename_shadow_failure/chpasswd.test`

- **Purpose**
  - Negative test for `chpasswd -e` under PAM path: verifies behavior when writing `/etc/shadow` fails due to a simulated `rename()` failure.
  - Confirms non-zero exit status, expected error output, and no unintended mutations to account databases.

- **Important symbols / configuration**
  - `set -e`: fail-fast for unexpected command errors.
  - `save_config`, `change_config`, `restore_config` (from common test harness): prepare and revert system-like fixture state.
  - `trap 'log_status ... "FAILURE"; restore_config' 0`: ensures cleanup + failure log on early exit.
  - Fault injection:
    - `LD_PRELOAD=../../../common/rename_failure.so`
    - `FAILURE_PATH=/etc/shadow`
    - Piped input to `chpasswd -e`:
      - `nobody:test`
      - `lp:test2`
  - Expected status check: `test "$status" = "1"`.
  - Expected stderr check: `diff -au data/chpasswd.err tmp/chpasswd.err`.
  - Integrity checks post-failure via `compare_file.pl` against `passwd`, `group`, `shadow`, `gshadow`.

- **Dependencies**
  - Shared scripts: `../../../common/config.sh`, `../../../common/log.sh`.
  - Shared tools: `../../../common/rename_failure.so`, `../../../common/compare_file.pl`.
  - External binary under test: `chpasswd` (with PAM-enabled behavior assumed).

- **Integration role in suite**
  - Belongs to `tests/failures/chpasswd-PAM/...` and specifically validates transactional/rollback safety when shadow update persistence fails.
  - Guards against regressions where partial updates or wrong exit semantics occur under I/O/rename failure.

- **Risks / fragility**
  - Hard-coded expected status `1` may vary if implementation changes exit-code mapping.
  - Error-output diff is strict; message wording/localization changes can break test.
  - Depends on preload-based fault injection working in runner environment.

- **Study notes**
  - This test is a good reference for failure-injection pattern (`LD_PRELOAD` + path-targeted fault) and post-failure invariants across all account files.
  - The `&& exit 1 || { status=$?; }` construct intentionally treats command success as test failure and captures real failure status.

## FILE: `sources/base-system/shadow/tests/failures/chpasswd-PAM/04_chpasswd-e_rename_shadow_failure/config.txt`

- **Purpose**
  - Minimal fixture declaration for this scenario’s test environment.

- **Important symbols / configuration**
  - `group foo, GID 1000`: defines a group entry expected in configured test state.

- **Dependencies**
  - Consumed by common config harness (`save_config`/`change_config`) to materialize account database fixtures before running `chpasswd.test`.

- **Integration role in suite**
  - Provides deterministic baseline data so file comparisons after induced failure are meaningful.

- **Risks / fragility**
  - Sparse fixture content means behavior depends heavily on shared default fixture logic in common scripts (not shown here).

- **Study notes**
  - Keep in sync with expected `config/etc/*` files used by `compare_file.pl`; drift can cause false negatives in failure tests.

