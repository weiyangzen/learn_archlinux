# Research: sources/base-system/shadow/tests/cktools/grpck/21_grpck_invalid_group_name/config.txt

Source group: `group-004895-dbb4590040b0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/cktools/grpck/21_grpck_invalid_group_name/config.txt`

**Purpose**
- Defines test fixture input for account DB state: one user (`foo`) and one malformed group entry (`foo with typo in group`), intended to trigger invalid group-name parsing behavior in `grpck`.

**Important symbols / configuration**
- `user foo`
- `group foo with typo in group`  
  - This appears designed so resulting `/etc/group` content includes a space-separated/bad tokenized group name that `grpck` should reject (observed in expect script as `f o o`).

**Dependencies**
- Consumed indirectly by shared test harness (`change_config` from `../../../common/config.sh`) that materializes fixture files under `/etc/*` for test execution.

**Integration role**
- Data-only input driving negative-path validation in test case `21_grpck_invalid_group_name`.

**Risks**
- Fixture syntax is non-obvious without common harness parser rules; brittle if parser behavior changes.
- Error text expectations downstream depend on exact malformed rendering.

**Study notes**
- To fully understand fixture semantics, inspect parser/templating logic in `tests/common/config.sh` and the generated `config/etc/group` during runtime.

---

### `sources/base-system/shadow/tests/cktools/grpck/21_grpck_invalid_group_name/grpck.exp`

**Purpose**
- Automates interactive `grpck` invocation and asserts expected failure behavior for invalid group name.

**Important symbols / configuration**
- `set timeout 2`: tight execution window.
- `expect_after default { ... FAIL ... exit 1 }`: global failure handler.
- Root prompt setup in spawned shell; expects `# ` prompt (root required).
- Assertions:
  - `expect "invalid group name 'f o o'"`
  - `expect "grpck: no changes"`
  - Exit code check via `echo $?` expecting `2`.
- Prints `OK` and exits `0` on success.

**Dependencies**
- `/usr/bin/expect`
- `/bin/sh`
- System `grpck` binary in PATH
- Requires root context (or environment where prompt/privilege logic matches).

**Integration role**
- Core behavioral check for this case: validates diagnostics and non-modifying behavior when group data is invalid.

**Risks**
- Fragile string matching (locale/output wording changes can fail test).
- Prompt expectation (`# `) is strict; nonstandard shells/prompts may break.
- Timeout may be too short on slow CI hosts.

**Study notes**
- If failures occur, first verify locale, `grpck` version output text, and effective shell prompt behavior.
- Exit code `2` is treated here as semantic “detected issues, no fix applied”.

---

### `sources/base-system/shadow/tests/cktools/grpck/21_grpck_invalid_group_name/grpck.test`

**Purpose**
- End-to-end test driver orchestrating setup, execution, post-checks, logging, and cleanup for the invalid-group-name scenario.

**Important symbols / configuration**
- `set -e`: fail fast on command errors.
- Sources shared libs:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle:
  - `save_config`
  - `trap '... restore_config' 0` for guaranteed rollback on exit/failure
  - `change_config`
  - run `./grpck.exp`
  - verify `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` unchanged via `compare_file.pl`
  - mark success and restore config; clear trap.

**Dependencies**
- Common test utilities (`config.sh`, `log.sh`, `compare_file.pl`)
- Fixture-generated files under `config/etc/*`
- Root/system-level write access to account DB files (via common harness behavior).

**Integration role**
- Wraps the expect-level assertion with stronger invariant: `grpck` must not mutate any auth/account databases in this error case.

**Risks**
- Operates against real `/etc/*` paths in test environment; misconfigured harness could be destructive.
- Description string in `log_start` seems generic/mismatched to this specific case, reducing trace clarity.
- Relies on trap + restore for safety; interruption outside trap handling could leave altered state.

**Study notes**
- This test’s key contract is “detect error + no changes.”  
- For broader understanding, compare neighboring `grpck` tests to map expected exit-code conventions and mutation policies across failure modes.

