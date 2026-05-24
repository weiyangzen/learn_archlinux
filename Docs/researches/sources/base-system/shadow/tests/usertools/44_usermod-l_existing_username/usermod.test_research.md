# Research: sources/base-system/shadow/tests/usertools/44_usermod-l_existing_username/usermod.test

Source group: `group-007482-bb9b5401ddd0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/44_usermod-l_existing_username/config.txt`

**Purpose**
- Defines the precondition fixture for this test case: two existing users (`foo`, `foo2`) with distinct UIDs (`1000`, `1001`).

**Important symbols / configuration**
- `foo` (source username to rename from).
- `foo2` (target username already present, expected conflict target).
- UID values establish both users are valid existing accounts before running `usermod -l`.

**Dependencies**
- Consumed by the test harness setup (`change_config`/related common scripts), not directly executed.
- Implies matching account entries must be materialized into `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` during test setup.

**Integration role**
- Drives a negative-path `usermod` scenario: rename should fail because target login name is already in use.

**Risks**
- If fixture loading is inconsistent with this text, test behavior may be misleading.
- If UID/user definitions drift from expected baseline files, post-check comparisons may fail for unrelated reasons.

**Study notes**
- This file is declarative and intentionally minimal; its value is in making the conflict condition explicit and reproducible.


### FILE: `sources/base-system/shadow/tests/usertools/44_usermod-l_existing_username/usermod.test`

**Purpose**
- Verifies `usermod -l foo2 foo` fails when the new username already exists.
- Confirms correct failure semantics: exit status, error output, and no mutation of account databases.

**Important symbols / configuration**
- `set -e`: abort on unexpected command failure.
- `save_config` / `change_config` / `restore_config`: test environment lifecycle hooks from common helpers.
- `trap '...FAILURE...restore_config' 0`: default-on-exit failure handling unless explicitly cleared.
- Command under test: `usermod -l foo2 foo`.
- Expected exit code: `9` (`test "$status" = "9"`).
- Expected stderr golden file: `data/usermod.err`.
- Integrity checks:
  - `compare_file.pl config/etc/passwd /etc/passwd`
  - same for `group`, `shadow`, `gshadow`.

**Dependencies**
- Shell helpers: `../../common/config.sh`, `../../common/log.sh`.
- Test utility: `../../common/compare_file.pl`.
- Golden stderr file: `data/usermod.err`.
- Temporary path: `tmp/usermod.err`.
- System tool under test: `usermod`.

**Integration role**
- Part of Shadow’s usertools regression suite, specifically covering username-collision handling in `usermod -l`.
- Enforces both API-level behavior (return code/message) and state safety (no file changes on failure).

**Risks**
- Exit code `9` is hard-coded; upstream behavior changes could break test even if semantics remain acceptable.
- Strict diff against stderr can be brittle across localization/message wording changes.
- Test assumes writable/isolated passwd-family files managed by harness; environment leakage could create false failures.

**Study notes**
- Pattern is a canonical negative test: induce failure, assert code, assert message, assert no side effects.
- Trap logic is defensive: restoration occurs on unexpected exits; successful path disables trap at end.

