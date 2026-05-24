# Research: sources/base-system/shadow/tests/failures/chsh/02_chsh_rename_passwd_failure/config.txt

Source group: `group-005220-ffb82cf12a24`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/failures/chsh/02_chsh_rename_passwd_failure/chsh.test`

**Purpose**
- Negative test for `chsh`: verifies behavior when updating `/etc/passwd` fails during rename.
- Confirms `chsh` returns failure status, emits expected error output, and leaves account database files unchanged.

**Important symbols / configuration**
- `set -e`: aborts on unexpected command failure, except where failure is intentionally captured.
- `log_start`, `log_status`: test lifecycle logging from shared test helpers.
- `save_config` / `change_config` / `restore_config`: snapshot, apply, and restore test system file state.
- `trap 'log_status ... "FAILURE"; restore_config' 0`: default exit handler to mark failure and restore.
- Fault injection:
  - `LD_PRELOAD=../../../common/rename_failure.so`
  - `FAILURE_PATH=/etc/passwd`
  - Command under test: `chsh -s /bin/sh bin`
- Golden-output check: `diff -au data/chsh.err tmp/chsh.err`.
- Integrity checks: `compare_file.pl` against `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.

**Dependencies**
- Shared harness scripts: `../../../common/config.sh`, `../../../common/log.sh`.
- Shared fault injector library: `../../../common/rename_failure.so`.
- Shared comparator: `../../../common/compare_file.pl`.
- Local expected stderr fixture: `data/chsh.err`.
- Runtime assumptions: test can access and temporarily modify `/etc/*` through harness workflow.

**Integration role**
- Part of `shadow` failure-path coverage for `chsh`.
- Specifically validates transactional/rollback behavior when passwd write path fails at rename stage.
- Helps guard against silent partial updates and incorrect exit/error handling regressions.

**Risks / fragility**
- Hardcoded expected exit status `1`; could break if upstream standardizes different nonzero code.
- Exact stderr diff is sensitive to wording/localization changes.
- `LD_PRELOAD`-based injection depends on dynamic linking and environment behavior.
- Assumes user `bin` and relevant account files exist in harness-managed config state.

**Study notes**
- Key pattern: intentional failure captured via `&& exit 1 || { status=$?; }` under `set -e`.
- Final success path explicitly disables trap (`trap '' 0`) after manual restore, preventing false failure logging.
- Useful reference for other fault-injection tests in this suite.

---

### `sources/base-system/shadow/tests/failures/chsh/02_chsh_rename_passwd_failure/config.txt`

**Purpose**
- Declares minimal fixture data for this test case’s config stage.

**Important symbols / configuration**
- `group foo, GID 1000`: defines a group entry needed by the scenario’s prepared account database state.

**Dependencies**
- Consumed by shared test config machinery (`change_config`/related setup from common scripts).

**Integration role**
- Supports deterministic `/etc` fixture generation used by the `chsh.test` failure scenario.

**Risks / fragility**
- Sparse fixture content means hidden dependence on defaults from shared harness or sibling fixture files.
- If parser expectations for config syntax change, this single-line declaration may stop applying correctly.

**Study notes**
- Keep this file aligned with harness parser format and any user/group assumptions in the test command (`... bin`).

