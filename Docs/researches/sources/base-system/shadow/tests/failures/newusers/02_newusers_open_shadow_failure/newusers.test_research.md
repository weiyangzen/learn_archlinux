# Research: sources/base-system/shadow/tests/failures/newusers/02_newusers_open_shadow_failure/newusers.test

Source group: `group-005375-3316c3c59b7a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/failures/newusers/02_newusers_open_shadow_failure/config.txt`
- **Purpose:** Baseline fixture input for account/group state in this failure test case.
- **Important symbols/configuration:** `group foo, GID 1000` defines a single group expected to exist in the prepared config state.
- **Dependencies:** Consumed indirectly by the test harness (`save_config`/`change_config` flow in sibling test script); no executable logic here.
- **Integration role:** Provides deterministic starting data so post-test file comparisons can verify no unintended mutations after `newusers` fails.
- **Risks:** Minimal by itself; risk is drift if this fixture no longer matches expected `config/etc/*` snapshots.
- **Study notes:** Confirm where this file is loaded in `common/config.sh` to understand exact mapping into `/etc/group`.

### `sources/base-system/shadow/tests/failures/newusers/02_newusers_open_shadow_failure/newusers.test`
- **Purpose:** Regression/failure-path test ensuring `newusers` reports an error and exits non-zero when `/etc/shadow` cannot be opened for read/write.
- **Important symbols/configuration:**
  - `set -e` for fail-fast shell behavior.
  - `trap '... restore_config' 0` ensures cleanup on exit.
  - `LD_PRELOAD=../../../common/open_RDWR_failure.so` + `FAILURE_PATH=/etc/shadow` injects synthetic open failure.
  - Captures stderr to `tmp/newusers.err`; expects `status=1`.
  - `diff -au data/newusers.err tmp/newusers.err` asserts exact error output.
  - `compare_file.pl` checks `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` remain equal to fixtures.
- **Dependencies:**
  - Shared harness scripts: `../../../common/config.sh`, `../../../common/log.sh`.
  - Failure injector library: `open_RDWR_failure.so`.
  - Inputs/expected outputs: `data/newusers.list`, `data/newusers.err`.
  - Comparison utility: `../../../common/compare_file.pl`.
  - System binary under test: `newusers`.
- **Integration role:** Part of `shadow` failure test suite validating transactional safety and diagnostics under write-path errors.
- **Risks:**
  - Brittle stderr assertion (exact diff can break on wording/localization changes).
  - Assumes specific exit code `1`; upstream behavior change could fail test despite acceptable semantics.
  - Relies on `LD_PRELOAD`; environment/security settings can disable or alter behavior.
- **Study notes:**
  - Review `open_RDWR_failure.so` implementation to confirm failure timing and scope.
  - Check `common/config.sh` to understand isolation strategy around real `/etc/*` files.
  - Validate whether `newusers` exit-code contract is documented or implicit in test suite conventions.

