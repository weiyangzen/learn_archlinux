# Research: sources/base-system/shadow/tests/failures/userdel/05_userdel_failure_remove_mailbox/userdel.test

Source group: `group-005539-77e2fc559c27`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/failures/userdel/05_userdel_failure_remove_mailbox/config.txt`

- **Purpose**: Defines fixture group data for this failure test scenario.
- **Important symbols/configuration**:
  - `group foo, GID 1000`: ensures a `foo` group exists with deterministic GID for ownership and account-state checks.
- **Dependencies**:
  - Consumed by the surrounding test harness (`save_config`/`change_config` from shared scripts) to materialize `/etc/group` state.
- **Integration role**:
  - Supports `userdel -r foo` test by providing consistent group membership/ownership context before deletion.
- **Risks**:
  - Hard-coded GID (`1000`) can conflict in non-isolated environments if harness isolation fails.
- **Study notes**:
  - This file is intentionally minimal; behavior relies more on shared harness logic than local config complexity.

### `sources/base-system/shadow/tests/failures/userdel/05_userdel_failure_remove_mailbox/userdel.test`

- **Purpose**: Verifies `userdel -r` behavior when mailbox removal fails, including exit status and stderr message correctness.
- **Important symbols/configuration**:
  - `set -e`: aborts on unhandled command failures.
  - `trap '... restore_config' 0`: guarantees cleanup and failure logging on exit.
  - `LD_PRELOAD=../../../common/unlink_failure.so FAILURE_PATH=/var/mail/foo`: fault injection to force unlink failure for mailbox path.
  - Expected exit code: `12` (`test "$status" = "12"`).
  - Golden output/state checks:
    - `diff -au data/userdel.err tmp/userdel.err`
    - `compare_file.pl` against expected `passwd/group/shadow/gshadow`.
- **Dependencies**:
  - Shared harness scripts: `../../../common/config.sh`, `../../../common/log.sh`.
  - Injected failure library: `../../../common/unlink_failure.so`.
  - Validation helper: `../../../common/compare_file.pl`.
  - Test fixtures under `data/` and writable `tmp/`.
  - System artifacts: `/var/mail/foo`, `/etc/{passwd,group,shadow,gshadow}`.
- **Integration role**:
  - Part of shadow’s negative-path regression suite for `userdel`; ensures partial failure reports correctly while account database effects match expected postconditions.
- **Risks**:
  - Environment-sensitive: requires preload support and mailbox path presence/permissions.
  - Golden stderr diff can be brittle across localization/message wording changes.
  - Runs against system-style files via harness; unsafe if isolation/chroot/container setup is broken.
- **Study notes**:
  - The `&& exit 1 || { status=$?; }` pattern intentionally captures nonzero `userdel` status while failing if command unexpectedly succeeds.
  - Test asserts both UX contract (error message) and data-plane contract (account file contents) after mailbox unlink failure.

