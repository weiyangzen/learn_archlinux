# Research: sources/base-system/shadow/tests/subids/15_useradd_invalid_subgid_configuration1/useradd.test

Source group: `group-007034-bd04b38ec965`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/15_useradd_invalid_subgid_configuration1/config.txt`

- **Purpose**
  - Empty in the provided snapshot; likely a placeholder/marker file for this test case directory.
- **Important symbols/configuration**
  - No content, so no direct symbols or parameters to analyze.
- **Dependencies**
  - None visible from file content.
- **Integration role**
  - Exists alongside `useradd.test` and may be part of the test fixture layout expected by surrounding test tooling.
- **Risks**
  - If this file is expected to carry config in other scenarios, emptiness could be confusing without external conventions.
- **Study notes**
  - Verify in parent test framework whether empty `config.txt` has semantic meaning (sentinel vs. not used).

### FILE: `sources/base-system/shadow/tests/subids/15_useradd_invalid_subgid_configuration1/useradd.test`

- **Purpose**
  - Negative test: validates `useradd` behavior when subgid configuration is invalid.
  - Confirms failure exit code and error output, and asserts no account/subid files were modified.

- **Important symbols/configuration**
  - `set -e`: fail-fast behavior.
  - `log_start`, `log_status`: test lifecycle logging (from `../../common/log.sh`).
  - `save_config`, `change_config`, `restore_config`: fixture setup/teardown (from `../../common/config.sh`).
  - `trap 'log_status ... "FAILURE"; restore_config' 0`: default exit handler marks failure unless explicitly cleared at success end.
  - Expected exit status: `18` (`test "$status" = "18"`).
  - Error output check: `diff -au data/useradd.err tmp/useradd.err` (exact stderr match).
  - State integrity checks:
    - `compare_file.pl` on `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.
    - `diff` on `/etc/subgid`, `/etc/subuid`.

- **Dependencies**
  - Shell environment with `useradd`, `diff`, standard POSIX tools.
  - Project test helpers: `../../common/config.sh`, `../../common/log.sh`, `../../common/compare_file.pl`.
  - Fixture files under `config/etc/*` and expected stderr under `data/useradd.err`.

- **Integration role**
  - Part of Shadow’s `subids` test suite, specifically case `15_useradd_invalid_subgid_configuration1`.
  - Guards regression surface where invalid subgid config should block user creation and preserve system account files.

- **Risks**
  - **Brittle output assertion**: exact stderr diff can fail on minor wording/format/version changes.
  - **Environment sensitivity**: interacts with real `/etc/*`; strongly depends on harness isolation and `change_config`.
  - **Exit-code coupling**: hardcoded `18` must stay aligned with upstream `useradd` error code conventions.
  - **Trap semantics**: relies on explicit `trap '' 0` only at success path; premature exits correctly report failure but can mask root cause if logs are sparse.

- **Study notes**
  - This test checks both control-plane behavior (error code/message) and data-plane safety (no file mutations), which is a strong negative-test pattern.
  - When extending similar tests, keep separation of:
    - command failure expectation,
    - stderr validation,
    - post-condition file immutability checks.

