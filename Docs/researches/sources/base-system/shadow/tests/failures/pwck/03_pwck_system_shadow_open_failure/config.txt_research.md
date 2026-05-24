# Research: sources/base-system/shadow/tests/failures/pwck/03_pwck_system_shadow_open_failure/config.txt

Source group: `group-005414-780c07318854`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/failures/pwck/03_pwck_system_shadow_open_failure/config.txt`

**Purpose**
- Declares minimal test fixture state for the failure scenario: one group entry (`foo`, `GID 1000`).

**Important symbols/configuration**
- `group foo, GID 1000`: likely consumed by shared test helpers to generate `/etc/group` (and possibly related files) before running `pwck`.

**Dependencies**
- Indirectly depends on the test harness parser in `../../../common/*` scripts that interpret this declarative config format.

**Integration role**
- Provides deterministic baseline account/group data so the test can isolate *shadow-open failure* behavior rather than data-content issues.

**Risks**
- Sparse fixture may miss edge interactions (multiple groups/users, mismatched IDs).
- If parser semantics change, this minimal line could silently map differently.

**Study notes**
- To understand fixture expansion, inspect `common/config.sh` and any fixture-generation scripts it calls.


### `sources/base-system/shadow/tests/failures/pwck/03_pwck_system_shadow_open_failure/pwck.test`

**Purpose**
- Validates that `pwck` correctly reports an error and exits with code `3` when `/etc/shadow` cannot be opened.

**Important symbols/configuration**
- `set -e`: fail-fast shell behavior.
- `save_config` / `change_config` / `restore_config`: harness lifecycle around system file fixtures.
- `trap '... restore_config' 0`: ensures cleanup on exit/failure.
- `LD_PRELOAD=.../open_RDWR_failure.so` + `FAILURE_PATH=/etc/shadow`: fault injection to force open/read-write failure on target path.
- Status assertion: `test "$status" = "3"`.
- Output assertion: `diff -au data/pwck.err tmp/pwck.err`.

**Dependencies**
- Shared harness scripts: `../../../common/config.sh`, `../../../common/log.sh`.
- Fault-injection shared object: `../../../common/open_RDWR_failure.so`.
- File comparator: `../../../common/compare_file.pl`.
- Expected stderr golden file: `data/pwck.err`.
- Runtime command under test: `pwck`.

**Integration role**
- Part of `shadow` failure-path regression suite; confirms correct diagnostics and return code contract under system-file access failure.
- Also verifies no unintended mutation of `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.

**Risks**
- Relies on exact stderr text; message wording/localization changes can break test despite correct behavior.
- Uses real `/etc/*` paths via harness redirection/mocking; brittle if harness isolation fails.
- `LD_PRELOAD`-based fault injection can behave differently across libc/linker environments.

**Study notes**
- Exit code `3` is a key behavioral contract for this failure class.
- The `&& exit 1 || { status=$?; }` pattern intentionally captures non-zero exit from `pwck` while still failing if it unexpectedly succeeds.
- Compare with sibling `pwck` failure tests to map full exit-code matrix and error-message conventions.

