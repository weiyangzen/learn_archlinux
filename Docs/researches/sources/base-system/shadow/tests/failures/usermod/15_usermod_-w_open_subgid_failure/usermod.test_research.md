# Research: sources/base-system/shadow/tests/failures/usermod/15_usermod_-w_open_subgid_failure/usermod.test

Source group: `group-005640-35b12bb65aa9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/usermod/15_usermod_-w_open_subgid_failure/config.txt`

- **Purpose**: Fixture seed for the test case; defines a minimal group state (`foo`, GID `1000`) used when test config is staged.
- **Important symbols/config**:
  - `group foo, GID 1000`: expected baseline identity data for consistency checks.
- **Dependencies**:
  - Consumed indirectly by the shared test harness (`save_config` / `change_config`) and expected-file comparisons.
- **Integration role**:
  - Provides deterministic preconditions so the failure-path test can isolate `/etc/subgid` open failure behavior rather than unrelated account DB drift.
- **Risks**:
  - Sparse fixture can hide interactions with richer real-world group memberships.
  - If harness parsing rules change, this compact line format could silently stop being applied.
- **Study notes**:
  - Correlate this with sibling failure tests to see whether they vary only fault injection or also identity topology.

### FILE: `sources/base-system/shadow/tests/failures/usermod/15_usermod_-w_open_subgid_failure/usermod.test`

- **Purpose**: Negative test validating that `usermod -w` reports and exits correctly when `/etc/subgid` cannot be opened for read/write.
- **Important symbols/config**:
  - `LD_PRELOAD=.../open_RDWR_failure.so` + `FAILURE_PATH=/etc/subgid`: fault injection hook forcing open failure on target path.
  - Expected exit code: `18` (`test "$status" = "18"`).
  - Expected stderr golden file: `data/usermod.err` (checked via `diff -au`).
  - Cleanup safety: `trap '... restore_config' 0` until explicit success path clears it.
- **Dependencies**:
  - Shared harness scripts: `../../../common/config.sh`, `../../../common/log.sh`.
  - Fault library: `../../../common/open_RDWR_failure.so`.
  - Validation helper: `../../../common/compare_file.pl`.
  - System tools: `usermod`, `diff`, shell builtins.
- **Integration role**:
  - Part of `shadow` failure-suite regression coverage for subordinate ID management (`/etc/subgid`, `/etc/subuid`) under I/O fault conditions.
  - Ensures transactional integrity: no mutation to passwd/group/shadow/gshadow/subgid/subuid files on failure.
- **Risks**:
  - Exit-code assertion (`18`) is implementation-specific; upstream code changes could break test without semantic regression.
  - Depends on `LD_PRELOAD` behavior and dynamic linking; may be fragile under hardened/static/minimal environments.
  - Exact stderr diff can be brittle across localization/message wording changes.
- **Study notes**:
  - Compare with analogous `-v`/`subuid` failure tests to map error-code conventions.
  - Check where code `18` is defined in `usermod` source to confirm semantic contract and portability expectations.

