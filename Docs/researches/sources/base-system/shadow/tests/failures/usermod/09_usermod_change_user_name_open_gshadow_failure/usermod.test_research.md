# Research: sources/base-system/shadow/tests/failures/usermod/09_usermod_change_user_name_open_gshadow_failure/usermod.test

Source group: `group-005616-9aaddb2bef3b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/usermod/09_usermod_change_user_name_open_gshadow_failure/config.txt`

- **Purpose:** Defines initial group fixture data for this failure test case.
- **Important symbols/configuration:** `group foo, GID 1000` creates a known group entry (`foo`) with deterministic GID.
- **Dependencies:** Consumed by the test harness/config helpers (`save_config`/`change_config`) to materialize `/etc/group` state for test execution.
- **Integration role:** Supplies baseline identity data so `usermod -l bar foo` runs against a controlled account/group environment.
- **Risks:** Minimal file content means correctness depends heavily on shared fixture-generation logic in common scripts; if parsing rules change, this compact declaration could silently misconfigure state.
- **Study notes:** Verify how this shorthand maps into full `/etc/{passwd,group,shadow,gshadow}` fixtures in `common/config.sh` to understand exact preconditions.

## FILE: `sources/base-system/shadow/tests/failures/usermod/09_usermod_change_user_name_open_gshadow_failure/usermod.test`

- **Purpose:** Negative test ensuring `usermod` reports failure and avoids side effects when `/etc/gshadow` cannot be opened for read-write.
- **Important symbols/configuration:**
  - `set -e` for fail-fast script behavior.
  - `LD_PRELOAD=.../open_RDWR_failure.so` with `FAILURE_PATH=/etc/gshadow` injects open(2) failure for targeted path.
  - Expected exit code: `10` (`test "$status" = "10"`).
  - Expected stderr text diffed against golden file: `data/usermod.err`.
  - State invariants verified via `compare_file.pl` for `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.
- **Dependencies:**
  - Shared harness: `../../../common/config.sh`, `../../../common/log.sh`.
  - Fault-injection shared object: `../../../common/open_RDWR_failure.so`.
  - Comparator utility: `../../../common/compare_file.pl`.
  - Fixture/golden files under local `config/` and `data/`.
- **Integration role:** Part of shadow’s failure-regression suite; validates transactional/error-path behavior for user rename operations under gshadow I/O failure conditions.
- **Risks:**
  - Exit code `10` is hard-coded; upstream semantic changes in `usermod` error mapping could break test even if behavior is otherwise acceptable.
  - Stderr diff is strict and can be brittle across wording/localization changes.
  - Relies on dynamic linker preload behavior; environment/toolchain differences could affect determinism.
  - Trap defaults to failure logging unless explicitly cleared, so premature exits are correctly marked but can obscure root cause without reading `tmp/usermod.err`.
- **Study notes:**
  - This test is strong on **no-partial-update guarantees** by checking all four account databases unchanged.
  - Review neighboring failure tests to map shared exit-code conventions and decide whether message matching should be normalized or pattern-based.

