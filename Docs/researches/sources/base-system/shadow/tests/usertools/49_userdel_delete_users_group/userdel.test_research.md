# Research: sources/base-system/shadow/tests/usertools/49_userdel_delete_users_group/userdel.test

Source group: `group-007502-2039abc576f4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/49_userdel_delete_users_group/config.txt`

**Purpose**
- Declares the scenario baseline: user `foo` is listed in group `users` via `/etc/group` only.

**Important symbols / configuration**
- `user foo`
- `group users`
- Constraint text implies membership source is `/etc/group` (not shown from other identity sources in this file).

**Dependencies**
- Consumed by surrounding test harness/setup logic (not shown here), likely alongside `change_config`/fixture preparation in the shell test.

**Integration role**
- Provides the human-readable fixture intent for the paired `userdel.test`.
- Anchors expected behavior: deleting `foo` must not remove group `users` if still considered “used”.

**Risks**
- Ambiguity: “still used” is implicit and depends on external fixture files/harness behavior.
- If harness interpretation differs, test expectations may drift from this plain-text intent.

**Study notes**
- Cross-check with fixture `data/group` and pre-change `/etc/group` setup to confirm exactly how “used” is represented.



### `sources/base-system/shadow/tests/usertools/49_userdel_delete_users_group/userdel.test`

**Purpose**
- Regression/integration test asserting `userdel foo` does **not** remove the user’s group when that group must remain.

**Important symbols / flow**
- Shell strictness: `set -e` (abort on first failing command).
- Harness imports:
  - `. ../../common/config.sh`
  - `. ../../common/log.sh`
- Lifecycle calls:
  - `save_config`
  - `trap '... restore_config' 0` (cleanup + failure logging on exit)
  - `change_config` (apply test fixture)
  - `userdel foo`
  - `../../common/compare_file.pl` against `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`
  - `log_status ... "SUCCESS"`, `restore_config`, `trap '' 0`

**Dependencies**
- External scripts/functions: `log_start`, `log_status`, `save_config`, `restore_config`, `change_config`.
- Perl comparator: `../../common/compare_file.pl`.
- Expected-output fixtures in local `data/` (`passwd`, `group`, `shadow`, `gshadow`).
- Requires `userdel` and writable test-managed account DB files.

**Integration role**
- Part of `shadow` usertools suite; validates side effects across all four account databases, not only group state.
- Ensures account deletion behavior remains consistent with expected policy in this edge case.

**Risks**
- High environment coupling: mutates system account files unless fully sandboxed by harness.
- `set -e` + trap can hide intermediate diagnostics unless logs are detailed.
- Test name/log text references `test1` while command deletes `foo`; naming inconsistency may confuse triage.
- Success depends on exact fixture content; small formatting differences in files may fail compare.

**Study notes**
- Verify `data/group` expected post-state to confirm what “group still used” concretely means.
- Check `common/config.sh` to understand isolation method (real `/etc/*` vs redirected/chrooted paths).
- Review neighboring tests for contrasting behavior when user private groups should be removed.

