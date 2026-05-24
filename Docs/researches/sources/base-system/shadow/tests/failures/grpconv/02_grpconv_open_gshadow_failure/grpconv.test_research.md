# Research: sources/base-system/shadow/tests/failures/grpconv/02_grpconv_open_gshadow_failure/grpconv.test

Source group: `group-005350-9c948a379506`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/grpconv/02_grpconv_open_gshadow_failure/config.txt`

- **Purpose**: Test fixture input for account/group database state; defines a single group entry used when preparing test config.
- **Important symbols/configuration**:  
  - `group foo, GID 1000` sets expected group data baseline.
- **Dependencies**: Consumed by shared test setup helpers (`save_config`/`change_config`) via the test harness conventions.
- **Integration role**: Provides deterministic minimal `/etc/group` content so failure behavior in `grpconv` is isolated to gshadow-open failure, not parsing complexity.
- **Risks**: Very sparse fixture; if harness assumptions change (extra mandatory users/groups), this may stop being sufficient.
- **Study notes**: Confirm how `change_config` maps this declarative line into real `/etc/group` entries.

---

### FILE: `sources/base-system/shadow/tests/failures/grpconv/02_grpconv_open_gshadow_failure/grpconv.test`

- **Purpose**: Negative test verifying `grpconv` reports failure and exits nonzero when `/etc/gshadow` cannot be opened for read/write.
- **Important symbols/configuration**:
  - `set -e`: fail-fast shell behavior.
  - Sources `../../../common/config.sh` and `../../../common/log.sh` for environment setup and logging.
  - `trap 'log_status ... "FAILURE"; restore_config' 0`: guarantees cleanup + failure log unless explicitly cleared.
  - `rm -f /etc/gshadow`: creates missing-target condition.
  - `LD_PRELOAD=.../open_RDWR_failure.so FAILURE_PATH=/etc/gshadow grpconv`: fault injection for open(RDWR) on target path.
  - Captures `status` from failing command and asserts `status == 1`.
  - Validates stderr via `diff -au data/grpconv.err tmp/grpconv.err`.
  - Verifies no unintended mutations to `/etc/passwd`, `/etc/group`, `/etc/shadow`; asserts `/etc/gshadow` still absent.
- **Dependencies**:
  - Runtime tools: `grpconv`, `diff`, shell utils.
  - Project helpers: `common/config.sh`, `common/log.sh`, `common/compare_file.pl`, injected library `open_RDWR_failure.so`.
  - Golden output file: `data/grpconv.err`.
- **Integration role**: Part of failure-suite coverage for shadow utilities, specifically error-path correctness and filesystem-state safety under gshadow open failure.
- **Risks**:
  - Global `/etc/*` manipulation implies privileged/environment-sensitive execution; brittle outside isolated test env.
  - Exact stderr diff is locale/version sensitive; small wording changes can fail test.
  - Relies on dynamic linker behavior (`LD_PRELOAD`) and path match semantics in fault injector.
- **Study notes**:
  - Review `open_RDWR_failure.so` implementation to confirm trigger conditions.
  - Check whether exit code `1` is contractually stable for `grpconv` across versions.
  - Inspect `data/grpconv.err` to understand exact expected diagnostic wording.

