# Research: sources/base-system/shadow/tests/newusers/26_create_user_error_no_remaining_GID/newusers.test

Source group: `group-006695-8aeb6483a04b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config.txt` — UID/GID allocation bounds for failure scenario

**Purpose**
Defines a constrained UID/GID range used by this test fixture so `newusers` can exhaust available group IDs and trigger a deterministic error path.

**Important symbols / configuration**
- `UID_MIN 1000`, `UID_MAX 1002`: only three regular-user UIDs are in scope.
- `GID_MIN 1000`, `GID_MAX 1001`: only two regular-group GIDs are in scope (intentionally tighter than UID range).

**Dependencies**
- Consumed indirectly by test harness helpers (`change_config` from shared test infrastructure) that apply these limits to the runtime login definitions.
- Effective behavior depends on existing fixture state in `/etc/group` and requested users/groups in test data.

**Integration role**
- Acts as the core precondition for test `26_create_user_error_no_remaining_GID`: it forces resource exhaustion so `newusers` should fail rather than partially succeed.

**Risks / edge cases**
- If fixture baseline or input list changes, GID exhaustion may no longer occur, making the test flaky or invalid.
- Assumes isolation from host/system defaults; if config injection fails, test may pass/fail for the wrong reason.

**Study notes**
- This file encodes the “why failure should happen” invariant: `GID` capacity < required groups.
- Verify paired input data count when maintaining this test.

---

## `newusers.test` — end-to-end assertion of `newusers` failure on GID exhaustion

**Purpose**
Executes `newusers` with a prepared user list and asserts:
1. command exits with status `1`,
2. expected error output is produced,
3. account databases (`passwd/group/shadow/gshadow`) remain unchanged.

**Important symbols / flow**
- `set -e`: strict shell behavior; explicit `&& exit 1 || { status=$?; }` captures expected failure.
- `log_start`, `log_status`: shared logging/reporting.
- `save_config` / `restore_config` + `trap ... 0`: preserve and restore system-like files even on failure.
- `change_config`: applies this test’s config override (including `config.txt` limits).
- `diff -au data/newusers.err tmp/newusers.err`: exact stderr contract check.
- `../../common/compare_file.pl ...`: verifies no mutation of `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.

**Dependencies**
- Shared harness scripts: `../../common/config.sh`, `../../common/log.sh`, `../../common/compare_file.pl`.
- Fixture files: `data/newusers.list`, `data/newusers.err`, and baseline files under `config/etc/*`.
- Runtime binary: `newusers`.

**Integration role**
- Negative-path regression test in shadow’s `newusers` suite.
- Validates transactional/rollback semantics under allocation failure (no partial database writes).

**Risks / edge cases**
- Exact stderr diff is brittle to wording/localization changes in `newusers`.
- Exit-code expectation is hard-coded (`1`); upstream behavior changes may require synchronized fixture updates.
- Safety relies on trap correctness; early script changes could break restoration and contaminate later tests.

**Study notes**
- Key behavioral contract tested here is “fail fast and leave auth DBs untouched.”
- The explicit post-failure file comparisons make this stronger than a status-only test.

