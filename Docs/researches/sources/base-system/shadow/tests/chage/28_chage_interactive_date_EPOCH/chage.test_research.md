# Research: sources/base-system/shadow/tests/chage/28_chage_interactive_date_EPOCH/chage.test

Source group: `group-004629-eee06f5f07cd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/chage/28_chage_interactive_date_EPOCH/chage.test`
**Purpose**
Validates an interactive `chage` flow where `myuser1` sets date fields (including Unix epoch date) and checks resulting account database files against expected fixtures.

**Important symbols/configuration**
- `set -e`: aborts on first failing command.
- Sources shared harness: `../../common/config.sh`, `../../common/log.sh`.
- Harness lifecycle calls: `save_config`, `change_config`, `restore_config`.
- Exit trap: `trap 'log_status "$0" "FAILURE"; restore_config' 0` for cleanup/failure logging.
- Executes `./run.exp` interactive driver.
- Verifies `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` with `../../common/compare_file.pl`.

**Dependencies**
- Shell test harness from `tests/common`.
- `expect` script `run.exp`.
- System `chage` binary at runtime.
- Fixture files under `config/etc/*` and `data/shadow`.

**Integration role**
Acts as the orchestrator for this test case: prepares state, runs interactive input, then performs strict file-level assertions to detect regressions in `chage` behavior.

**Risks**
- File-content comparison is strict; benign formatting/order differences can fail test.
- Assumes test environment can safely modify `/etc/*` through harness indirection.
- If trap handling changes, cleanup may be skipped or failure may be mis-logged.

**Study notes**
Focus on `change_config` behavior in shared harness to understand how test users/groups are injected and how `/etc/*` paths are redirected or staged.

---

## `sources/base-system/shadow/tests/chage/28_chage_interactive_date_EPOCH/config.txt`
**Purpose**
Provides minimal account/group fixture input for this case.

**Important symbols/configuration**
- Single line: `group foo, GID 1000`.

**Dependencies**
- Parsed by common test setup logic (likely in `config.sh` helpers).

**Integration role**
Supplies baseline group state so the interactive `chage` run and post-check comparisons occur against deterministic account metadata.

**Risks**
- Hardcoded `GID 1000` may collide with environment assumptions if harness isolation is weak.

**Study notes**
Confirm grammar/semantics of `config.txt` entries across neighboring tests to map supported fixture directives.

---

## `sources/base-system/shadow/tests/chage/28_chage_interactive_date_EPOCH/run.exp`
**Purpose**
Automates the `chage myuser1` interactive prompts and inputs epoch-style dates (`1970-01-01`) for last-change and account-expiration fields.

**Important symbols/configuration**
- `#!/usr/bin/expect`, `set timeout 5`.
- `spawn /usr/bin/chage myuser1`.
- Prompt/response sequence:
  - Min age → `13`
  - Max age → `14`
  - Last password change → `1970-01-01`
  - Warning days → `9`
  - Inactive days → `35`
  - Account expiration → `1970-01-01`
- Uses `expect -re` patterns with escaped bracket workarounds.
- Final `expect { eof { } default { ... exit 1 } }`, then prints `PASS`.

**Dependencies**
- `expect` runtime.
- Exact interactive prompt text from `chage` (including defaults like `2005-07-27`, `-1`, `99999`).

**Integration role**
Implements deterministic user input for the shell test; its success is prerequisite for downstream file comparisons in `chage.test`.

**Risks**
- Highly brittle to prompt text changes, localization, spacing, or default value differences.
- `timeout 5` can cause flaky failures on slow systems.
- Regex comments indicate known escaping fragility.

**Study notes**
If failures appear, first check locale and `chage` prompt format/version drift before suspecting logic regressions.

