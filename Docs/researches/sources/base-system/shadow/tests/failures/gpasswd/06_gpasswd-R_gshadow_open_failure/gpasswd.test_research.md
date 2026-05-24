# Research: sources/base-system/shadow/tests/failures/gpasswd/06_gpasswd-R_gshadow_open_failure/gpasswd.test

Source group: `group-005238-ca074f984ec2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/gpasswd/06_gpasswd-R_gshadow_open_failure/config.txt`

**Purpose**
- Defines minimal test fixture data for this failure scenario: a single group entry `foo` with `GID 1000`.

**Important symbols / configuration**
- `group foo, GID 1000`: likely consumed by shared test setup (`change_config`) to generate `/etc/group` and related account files under the test environment.

**Dependencies**
- Indirect dependency on the shadow test harness parsers that read this config format.
- Coupled to the test script expecting `gpasswd -R foo` to target an existing group named `foo`.

**Integration role**
- Serves as the declarative input state for the specific failure test case; keeps fixture concise and focused on I/O failure behavior rather than group lookup errors.

**Risks**
- If harness parsing rules change, this compact format may break silently or produce different generated files.
- If `foo` is not correctly materialized in generated `/etc/group`, test could fail for wrong reason (group-not-found instead of gshadow-open failure).

**Study notes**
- Useful pattern: minimal fixture to isolate one failure path.
- To understand exact mapping, inspect shared config loader in `tests/common/config.sh` and related fixture generation logic.

---

### FILE: `sources/base-system/shadow/tests/failures/gpasswd/06_gpasswd-R_gshadow_open_failure/gpasswd.test`

**Purpose**
- Verifies `gpasswd` correctly reports and exits with failure when `/etc/gshadow` cannot be opened during `gpasswd -R foo`.

**Important symbols / configuration**
- `set -e`: strict shell execution; explicit error-path handling is done with `&& exit 1 || { status=$?; }`.
- `LD_PRELOAD=../../../common/open_RDWR_failure.so` + `FAILURE_PATH=/etc/gshadow`: fault injection mechanism forcing open/RW failure only for target path.
- `save_config`, `change_config`, `restore_config`: shared harness lifecycle for sandboxing system account files.
- Exit status assertion: `test "$status" = "1"`.
- Output assertion: `diff -au data/gpasswd.err tmp/gpasswd.err` against golden stderr.
- Post-condition checks: `compare_file.pl` ensures `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` remain unchanged.

**Dependencies**
- Shared scripts: `../../../common/config.sh`, `../../../common/log.sh`.
- Fault injector shared object: `../../../common/open_RDWR_failure.so`.
- Comparator utility: `../../../common/compare_file.pl`.
- Expected output file: `data/gpasswd.err`.
- Runtime binary: `gpasswd`.

**Integration role**
- Part of shadow’s negative/failure test suite; validates robustness and error reporting under filesystem access failure.
- Guards against regressions where `gpasswd` might partially modify account databases or emit wrong diagnostics.

**Risks**
- Environment-sensitive: requires functional `LD_PRELOAD`; hardened/limited environments could invalidate injection.
- Assertion rigidity: exact stderr diff can fail on benign message wording/localization changes.
- Exit-code coupling: assumes status `1`; upstream change to error-code taxonomy would break test.
- Path specificity: only `/etc/gshadow` open failure is covered; related failures (permissions, locks, temp files) are out of scope.

**Study notes**
- Good example of deterministic fault-injection testing in shell.
- The `trap` pattern (`FAILURE` by default, switched to `SUCCESS` at end) is useful for robust cleanup.
- For broader confidence, complementary tests could vary failure syscall phase and locale-independent message matching.

