# Research: sources/base-system/shadow/tests/subids/62_newusers_user_already_has_subuids/newusers.test

Source group: `group-007222-b6cce013d942`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/subids/62_newusers_user_already_has_subuids/config.txt`

- **Purpose**
  - This file is empty in the provided snapshot; no test-local configuration overrides are defined here.

- **Important symbols/configuration**
  - None present (blank file).

- **Dependencies**
  - Indirectly depends on the harness behavior in `../../common/config.sh` and `change_config`, which may read `config.txt` if non-empty.

- **Integration role**
  - Acts as an optional per-test config input point; in this case, it contributes no explicit settings.

- **Risks**
  - Empty config can hide assumptions: if defaults in shared harness change, this test’s behavior may shift without local visibility.
  - Future readers may expect meaningful overrides due to file presence.

- **Study notes**
  - Verify in shared harness whether empty `config.txt` is intentional baseline behavior or an omission.
  - Cross-check related tests in `tests/subids/` for non-empty `config.txt` patterns.

---

### `sources/base-system/shadow/tests/subids/62_newusers_user_already_has_subuids/newusers.test`

- **Purpose**
  - Regression/integration test asserting that `newusers` does **not** allocate new subordinate UIDs/GIDs when the target user already has subordinate UID assignments.

- **Important symbols/configuration**
  - `set -e`: hard-fail on command error.
  - `log_start`, `log_status`: lifecycle logging from shared test utilities.
  - `save_config` / `restore_config` / `change_config`: environment snapshot + mutation helpers.
  - `trap '...; restore_config' 0`: cleanup and failure logging on script exit.
  - Core action: `newusers data/newusers.list`.
  - Verification uses `../../common/compare_file.pl` against:
    - `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`
    - `/etc/subgid`
    - `/etc/subuid` (compared to `config/etc/subuid`, notably different source path vs others)

- **Dependencies**
  - Shell + system `newusers` binary.
  - Shared harness scripts:
    - `../../common/config.sh`
    - `../../common/log.sh`
    - `../../common/compare_file.pl`
  - Fixture files under `data/` and `config/etc/subuid`.

- **Integration role**
  - Part of `shadow` subid test suite; validates non-duplication/non-reallocation behavior for subordinate ID management during account batch creation.
  - Exercises full file-level side effects in `/etc/*` under controlled test harness state.

- **Risks**
  - Test correctness depends heavily on shared harness side effects (`change_config`) that are not visible here.
  - Writing/checking real `/etc/*` paths implies high coupling to test isolation (chroot/container/fake root setup must be correct).
  - Mixed expected-file roots (`data/subgid` vs `config/etc/subuid`) can confuse maintenance and increase fixture drift risk.

- **Study notes**
  - Inspect `data/newusers.list` and fixture diffs to confirm exact “already has subuids” precondition.
  - Review how `change_config` seeds `/etc/subuid` and `/etc/subgid` for this case.
  - Compare neighboring `subids` tests to map intended behavior matrix (new allocation vs preservation vs error paths).

