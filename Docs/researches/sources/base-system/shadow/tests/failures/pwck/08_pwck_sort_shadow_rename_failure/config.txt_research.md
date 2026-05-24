# Research: sources/base-system/shadow/tests/failures/pwck/08_pwck_sort_shadow_rename_failure/config.txt

Source group: `group-005429-87a6e2560f42`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/failures/pwck/08_pwck_sort_shadow_rename_failure/config.txt`

**Purpose**
- Minimal fixture input defining one group entry: `group foo, GID 1000`.
- Likely used by shared test harness setup (`save_config` / `change_config`) to seed expected `/etc/group`-related state for this failure scenario.

**Important symbols / configuration**
- Single declaration-style line: `group foo, GID 1000`.
- No executable logic; pure data fixture.

**Dependencies**
- Consumed indirectly by common test framework scripts sourced in `pwck.test`.
- Depends on parser conventions in the shadow test harness (not shown here).

**Integration role**
- Provides baseline config for consistency checks against system files after simulated rename failure.

**Risks**
- Ambiguity of fixture grammar if parser expectations change.
- Sparse fixture may miss multi-entry edge cases.

**Study notes**
- Verify how this line maps into `config/etc/group` generation in common harness code.
- Confirm whether this fixture is specific to this test or inherited convention across `pwck` failure tests.

---

### `sources/base-system/shadow/tests/failures/pwck/08_pwck_sort_shadow_rename_failure/pwck.test`

**Purpose**
- Regression/failure test ensuring `pwck -s` correctly reports and exits when writing `tmp/shadow` fails during rename.
- Validates no unintended file mutations beyond expected behavior.

**Important symbols / configuration**
- `set -e`: fail-fast script behavior.
- `LD_PRELOAD=../../../common/rename_failure.so`
- `FAILURE_PATH=tmp/shadow`: targets rename failure injection specifically at shadow output path.
- Command under test: `pwck -s tmp/passwd tmp/shadow`.
- Expected exit code: `5` (`test "$status" = "5"`).
- Expected stderr compared via `diff -au data/pwck.err tmp/pwck.err`.
- Cleanup targets include temp files and backup artifacts: `tmp/passwd-`, `tmp/shadow+`, `tmp/shadow-`.

**Dependencies**
- Shared harness: `../../../common/config.sh`, `../../../common/log.sh`.
- Failure injector shared object: `../../../common/rename_failure.so`.
- Comparison utility: `../../../common/compare_file.pl`.
- Fixtures: `data/passwd`, `data/shadow`, `data/pwck.err`, plus `data/passwd.out`.
- Runtime binary: `pwck`.

**Integration role**
- Part of `shadow` test suite’s failure-path coverage for `pwck` sort/write flow.
- Confirms robust error reporting and non-corruption guarantees when final rename step fails.

**Risks**
- Hard-coded status `5` may be brittle across upstream behavior changes.
- `set -e` combined with `&& exit 1 || { status=$?; }` is deliberate but subtle; future edits can easily break capture logic.
- Echo label says “Sort group” while command targets passwd/shadow; could confuse maintenance/readability.
- Relies on dynamic preload behavior, which can be environment/toolchain sensitive.

**Study notes**
- The core assertion matrix is: injected rename failure occurs, stderr matches golden error, and `tmp/shadow` remains unchanged (`diff -au data/shadow tmp/shadow`).
- Also verifies host `/etc/*` files remain aligned with test harness expectations via `compare_file.pl`, guarding against accidental global side effects.


