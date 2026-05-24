# Research: sources/base-system/shadow/tests/failures/gpasswd/02_gpasswd_gshadow_open_failure/gpasswd.test

Source group: `group-005226-47f3c4b6e4db`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/gpasswd/02_gpasswd_gshadow_open_failure/config.txt`

**Purpose**
- Defines minimal fixture data for this test case: a single group entry `foo` with GID `1000`.

**Important symbols/configuration**
- `group foo, GID 1000`: test target group used by `gpasswd -M root foo`.

**Dependencies**
- Consumed by the test harness setup (`save_config` / `change_config`) sourced in `gpasswd.test`.
- Implicitly depends on harness logic that materializes `config/etc/*` files.

**Integration role**
- Provides deterministic pre-test state so the failure path (gshadow open failure) is isolated from group existence/lookup failures.

**Risks**
- If fixture generation from this config changes, test may fail for unrelated reasons (e.g., `foo` missing).
- Very minimal data means edge interactions with other groups/users are not covered.

**Study notes**
- Treat this as declarative input to shared test scaffolding, not standalone system config.
- Correlate with expected unchanged file comparisons at end of `gpasswd.test`.


### FILE: `sources/base-system/shadow/tests/failures/gpasswd/02_gpasswd_gshadow_open_failure/gpasswd.test`

**Purpose**
- Verifies `gpasswd` behavior when `/etc/gshadow` cannot be opened for read/write:
  - exits with status `1`
  - prints expected error text
  - does not modify passwd/group/shadow/gshadow files

**Important symbols/configuration**
- `set -e`: fail-fast shell behavior.
- `log_start`, `log_status`: lifecycle logging from shared test libs.
- `save_config` / `change_config` / `restore_config`: environment snapshot/setup/teardown.
- `trap '... restore_config' 0`: ensures restoration on exit, marks failure unless success path resets trap.
- Fault injection:
  - `LD_PRELOAD=../../../common/open_RDWR_failure.so`
  - `FAILURE_PATH=/etc/gshadow`
- Command under test: `gpasswd -M root foo`
- Expected status check: `test "$status" = "1"`
- Error output golden-file check: `diff -au data/gpasswd.err tmp/gpasswd.err`
- Postcondition integrity checks: `compare_file.pl` against `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.

**Dependencies**
- Shared harness scripts: `../../../common/config.sh`, `../../../common/log.sh`.
- Preload fault library: `../../../common/open_RDWR_failure.so`.
- Comparator utility: `../../../common/compare_file.pl`.
- Expected stderr fixture: `data/gpasswd.err`.
- System files under test path: `/etc/*`.

**Integration role**
- Part of failure-regression suite for Shadow’s `gpasswd`.
- Confirms transactional safety: a gshadow open failure should not partially mutate account databases.

**Risks**
- Tight coupling to exact stderr text (`diff` on full file) can cause brittle failures across localization/message wording changes.
- Reliance on `LD_PRELOAD` behavior may vary in restricted environments or static builds.
- Uses real `/etc/*` paths via harness indirection; unsafe if harness isolation breaks.
- `set -e` plus compound `&& ... || { ... }` logic is subtle; maintenance mistakes can alter failure capture semantics.

**Study notes**
- This test is primarily about failure-path atomicity and user-visible diagnostics.
- The trap pattern (`FAILURE` default, then explicit `SUCCESS`) is intentional and common in shell test suites.
- To extend coverage, adjacent variants could target open failures on `/etc/group` or write/rename failures after open.

