# Research: sources/base-system/shadow/tests/cktools/pwck/19_pwck_invalid_user_ID_-1/config.txt

Source group: `group-004987-3e53e7f55849`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config.txt` — `19_pwck_invalid_user_ID_-1/config.txt`

**Purpose**
Defines test fixture principals for this case: a `user foo` and a malformed group declaration (`group foo with typo in group`) to set up invalid account database state.

**Important symbols / configuration**
- `user foo`: signals creation/use of a passwd entry for `foo` (paired with the test’s invalid UID `-1` scenario).
- `group foo with typo in group`: intentionally malformed token sequence; likely drives invalid or non-matching group metadata during fixture generation.

**Dependencies**
- Consumed by the shared cktools test harness (`change_config` flow in `pwck.test`).
- Implicit dependency on parser logic in common test infrastructure (not shown here).

**Integration role**
- Input fixture source for `/etc/*` test files before running interactive `pwck`.
- Provides baseline inconsistency that `pwck` should detect and repair/remove.

**Risks**
- Ambiguity: this file alone does not show how `user`/`group` lines map to concrete `/etc/passwd` and `/etc/group` contents.
- Typo-driven behavior may be brittle if parser rules change.

**Study notes**
- To fully understand effect, inspect fixture builder in `../../../common/config.sh` and generated files under `config/etc/*` / `data/*`.


## `pwck.exp` — `19_pwck_invalid_user_ID_-1/pwck.exp`

**Purpose**
Automates an interactive `pwck` session via `expect` to verify diagnostics and corrective prompts for an invalid passwd entry (`UID -1`) and related shadow mismatch.

**Important symbols / configuration**
- `set timeout 2`: fast-fail timing; keeps test strict.
- `expect_after default { ... FAIL ... }`: any unexpected output/path fails test immediately.
- Command flow:
  1. Start root shell prompt.
  2. Run `pwck`.
  3. Expect `"invalid password file entry"`.
  4. Confirm deletion of passwd line: `foo:x:-1:1000::/home:/bin/sh`.
  5. Expect shadow mismatch warning.
  6. Confirm deletion of shadow line: `foo:!:12977:0:99999:7:::`.  
  7. Expect `"pwck: the files have been updated"`.
  8. Check exit code `2`.

**Dependencies**
- `expect` interpreter/runtime.
- `pwck` binary and root privileges.
- Prompt model assumes `# ` prompt after setup.

**Integration role**
- Behavioral assertion layer for this case; validates user-facing prompts/messages and exit status semantics, not just final file state.

**Risks**
- Message-text coupling: exact-string `expect` checks can break with localization or minor upstream wording changes.
- Tight timeout (`2s`) can cause flaky failures on slow systems.
- Assumes root prompt format and shell behavior.

**Study notes**
- Exit code expectation `2` likely encodes “errors found and corrected”; confirm against `pwck` docs/source for portability assumptions.


## `pwck.test` — `19_pwck_invalid_user_ID_-1/pwck.test`

**Purpose**
Top-level shell test runner: prepares environment, executes `pwck.exp`, and verifies resulting `/etc/passwd`, `/etc/group`, `/etc/shadow`, and `/etc/gshadow` against expected fixtures.

**Important symbols / configuration**
- `set -e`: aborts on command failure.
- Sources:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle:
  - `save_config`
  - `trap ... restore_config` on exit/failure
  - `change_config` to apply test fixtures
  - run `./pwck.exp`
  - compare files using `../../../common/compare_file.pl`
  - `log_status ... SUCCESS`, `restore_config`, clear trap

**Dependencies**
- Shared test harness functions (`save_config`, `change_config`, `restore_config`, logging).
- Perl comparator script `compare_file.pl`.
- Fixture files: `data/passwd`, `data/shadow`, `config/etc/group`, `config/etc/gshadow`.

**Integration role**
- Orchestrates fixture mutation + interactive validation + postconditions.
- Ensures repository test suite can assert both runtime behavior and persisted file updates for this defect class.

**Risks**
- Uses real `/etc/*` paths; relies on sandbox/chroot isolation by harness. Unsafe outside controlled environment.
- Log message text says `"grpck checks the validity of UIDs"` although this is a `pwck` test (minor inconsistency, potential maintenance confusion).
- Any mismatch in helper scripts can mask true `pwck` behavior.

**Study notes**
- Review common harness scripts to confirm isolation guarantees and fixture application mechanics.
- This case is a good reference for “invalid passwd entry + orphan shadow entry cleanup” expected workflow.

