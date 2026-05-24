# Research: sources/base-system/shadow/tests/cktools/grpck/25_grpck_unknown_user_group_no_changes/grpck.test

Source group: `group-004905-96dada9d84b8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/cktools/grpck/25_grpck_unknown_user_group_no_changes/config.txt`

**Purpose**
- Declares the test fixture intent: one valid user (`foo`) and a group entry containing a typoed member reference (`foo2` implied by other files as “unknown user in group”).

**Important symbols / configuration**
- `user foo`
- `group foo with typo in group` (human-readable scenario marker, not executable logic).

**Dependencies**
- Consumed by shared test harness helpers (`change_config` flow in `grpck.test`) that materialize `config/etc/*` into `/etc/*` for test runtime.

**Integration role**
- Provides scenario metadata/inputs for case `25_*`: unknown group member should be detected, prompts should appear, and choosing “no” should keep system files unchanged.

**Risks**
- Wording is informal; if harness parsing is strict, text like “with typo in group” could be brittle unless only used as descriptive metadata.

**Study notes**
- Pair this with `config/etc/group` and `config/etc/gshadow` (not shown) to confirm exact malformed token (`foo2`) and fixture realism.

---

### `sources/base-system/shadow/tests/cktools/grpck/25_grpck_unknown_user_group_no_changes/grpck.exp`

**Purpose**
- Automates an interactive `grpck` session to verify behavior when group/gshadow contain unknown member `foo2`, with user choosing not to delete entries.

**Important symbols / configuration**
- `set timeout 2`: short interaction timeout.
- `expect_after default { ... FAIL ... }`: fail-fast on unexpected output.
- Prompt bootstrap:
  - Spawns `/bin/sh`, sets `PS1` based on root check, expects `# `.
- Assertions:
  - Expects `group foo: no user foo2`
  - Expects prompt `delete member 'foo2'? `, sends `no`
  - Repeats for `shadow group foo: no user foo2`
  - Expects `grpck: no changes`
  - Expects exit code `2`.

**Dependencies**
- `expect` interpreter/runtime.
- `grpck` binary in PATH.
- Shell environment where prompt handling matches expected patterns.

**Integration role**
- Core behavioral check for this case: detection works, operator declines remediation twice, no write occurs, and return code reflects non-clean state.

**Risks**
- Fragile exact-string matching (localization/output wording changes break test).
- Prompt expectation hardcoded to root (`expect "# "`), so non-root execution would fail despite PS1 logic.
- Very short timeout may cause flaky failures on slow CI.

**Study notes**
- Exit code `2` is semantically important here; compare with neighboring tests for `grpck` exit-code contract across “fixed”, “unchanged with issues”, and “clean” cases.

---

### `sources/base-system/shadow/tests/cktools/grpck/25_grpck_unknown_user_group_no_changes/grpck.test`

**Purpose**
- End-to-end shell harness: stages fixture into system files, runs `grpck.exp`, and verifies that no account database files were modified.

**Important symbols / configuration**
- `set -e`: abort on command failure.
- Loads shared libs:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle:
  - `save_config`
  - `trap '... restore_config' 0` for failure-safe cleanup
  - `change_config`
  - run `./grpck.exp`
- Post-checks with `compare_file.pl` for:
  - `/etc/passwd`
  - `/etc/group`
  - `/etc/shadow`
  - `/etc/gshadow`
- Success path:
  - `log_status ... SUCCESS`
  - `restore_config`
  - `trap '' 0` (clear trap).

**Dependencies**
- Shared test framework scripts and Perl comparator.
- Privileged access to replace/read `/etc/*` via config helpers.
- `grpck.exp` + `expect`.

**Integration role**
- Validates the “no changes” guarantee at file-content level, not only CLI output.
- Connects scenario fixture, interactive tool behavior, and persistence invariants in one regression test.

**Risks**
- Host-coupled: direct `/etc/*` operations can be dangerous outside isolated test environments.
- If cleanup helpers fail, system account files may remain altered.
- Description string in `log_start` appears generic/misaligned with this specific scenario.

**Study notes**
- This test pattern (stage config → run expect script → compare `/etc/*`) is reusable across `cktools/grpck` cases; reviewing shared `config.sh` clarifies isolation/safety guarantees.

