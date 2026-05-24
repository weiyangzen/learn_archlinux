# Research: sources/base-system/shadow/tests/chage/25_chage_interactive/chage.test

Source group: `group-004620-f8acf3c26c40`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/chage/25_chage_interactive/chage.test`

**Purpose**
- Shell test driver for an interactive `chage` scenario; validates that running `chage` for `myuser1` results in expected account database state, including creating/adjusting `/etc/shadow` content.

**Important symbols / configuration**
- `set -e`: fail fast on command errors.
- Imports:
  - `../../common/config.sh`
  - `../../common/log.sh`
- Lifecycle calls:
  - `save_config`, `change_config`, `restore_config`
  - `log_start`, `log_status`
- Safety trap:
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0` for cleanup on exit/failure.
- Verification steps:
  - `./run.exp` drives interactive `chage`.
  - `../../common/compare_file.pl` compares expected vs actual `passwd/group/shadow/gshadow`.

**Dependencies**
- POSIX `sh`, Expect script `run.exp`, Perl comparator `compare_file.pl`.
- Common test framework scripts (`config.sh`, `log.sh`).
- Local expected fixtures under `config/etc/*` and `data/shadow`.

**Integration role**
- End-to-end test wrapper in shadow’s `chage` test suite.
- Asserts no unintended changes to `passwd/group/gshadow` while checking intended `shadow` result.

**Risks**
- Assumes fixed system file locations and deterministic file ordering/content.
- Relies on `run.exp` prompt matching; upstream prompt text changes will break test.
- `set -e` + external tools means limited diagnostic detail unless logs capture enough context.

**Study notes**
- Good example of fixture save/restore + final-state file diff testing.
- Trap reset (`trap '' 0`) after success avoids duplicate failure logging on normal exit.

---

### `sources/base-system/shadow/tests/chage/25_chage_interactive/config.txt`

**Purpose**
- Minimal account/group fixture definition for this specific test environment.

**Important symbols / configuration**
- `group foo, GID 1000`: declares one group entry used by test setup tooling.

**Dependencies**
- Parsed by shared test config machinery (via `change_config`/related framework code).

**Integration role**
- Supplies baseline identity data so interactive `chage` run occurs in controlled state.

**Risks**
- Very sparse fixture: if test implicitly depends on additional users/groups, failures may be indirect and hard to trace.
- Hard-coded GID (`1000`) may conflict in environments if isolation is incomplete.

**Study notes**
- Indicates this case focuses on password-aging metadata behavior, not complex account topology.

---

### `sources/base-system/shadow/tests/chage/25_chage_interactive/run.exp`

**Purpose**
- Automates interactive `/usr/bin/chage myuser1` session and submits explicit responses to each prompt.

**Important symbols / configuration**
- `#!/usr/bin/expect`
- `set timeout 5`: short interaction timeout.
- Prompt-response sequence sets:
  - minimum age `13`
  - maximum age `14`
  - last change `2005-07-26`
  - warning `9`
  - inactive `35`
  - account expiration `2012-07-27`
- Regex-based prompt matching via `expect -re ...`.
- Final `expect { eof { } default { ... exit 1 } }` guards clean termination.
- Emits `PASS`/`FAIL`.

**Dependencies**
- Expect runtime and `/usr/bin/chage` binary.
- Exact prompt wording/default values from current `chage` build/locale.

**Integration role**
- Core action executor for the shell test; creates the state later verified by file comparisons.

**Risks**
- Brittle regexes: comments already note escaping issues with `[`; prompt formatting changes can fail the test.
- Hard-coded default example dates/numbers in regex (e.g., `2005-07-27`, `99999`, `-1`) may vary by environment/build.
- `timeout 5` may be too strict on slower CI systems.

**Study notes**
- This is a high-fidelity CLI interaction test rather than direct file editing; useful for validating user-facing prompt flow and side effects together.

