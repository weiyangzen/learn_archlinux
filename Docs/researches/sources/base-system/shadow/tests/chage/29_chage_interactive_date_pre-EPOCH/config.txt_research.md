# Research: sources/base-system/shadow/tests/chage/29_chage_interactive_date_pre-EPOCH/config.txt

Source group: `group-004632-998138313623`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/chage/29_chage_interactive_date_pre-EPOCH/chage.test`
- **Purpose**: End-to-end shell harness for a `chage` interactive test case where a pre-epoch date is entered; verifies account files remain in expected state.
- **Important symbols / configuration**:
  - `set -e`: fail fast on command errors.
  - `log_start`, `log_status`: lifecycle logging hooks from shared test utilities.
  - `save_config` / `change_config` / `restore_config`: fixture setup/teardown from shared test framework.
  - `trap '...FAILURE...restore_config' 0`: ensures cleanup and failure log on early exit.
- **Dependencies**:
  - Shared scripts: `../../common/config.sh`, `../../common/log.sh`.
  - Expect driver: `./run.exp`.
  - Verification tool: `../../common/compare_file.pl`.
  - System files under test: `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.
- **Integration role**: Acts as the orchestrator in the Shadow test suite’s `chage` cases; runs interaction script, then asserts exact file-level postconditions.
- **Risks / fragility**:
  - Strict file equality checks can be brittle if environment mutates account files concurrently.
  - Reliance on trap-at-exit behavior and external shared helpers means failures in common framework can mask case-specific issues.
- **Study notes**:
  - Success path explicitly restores config and clears trap (`trap '' 0`), indicating intended idempotent teardown.
  - Test description string mentions “creates a shadow entry if there were none,” but this case’s interactive flow focuses on invalid date handling.

### `sources/base-system/shadow/tests/chage/29_chage_interactive_date_pre-EPOCH/config.txt`
- **Purpose**: Minimal fixture declaration for this test scenario.
- **Important symbols / configuration**:
  - `group foo, GID 1000`: defines a group entity expected in test setup.
- **Dependencies**:
  - Consumed indirectly by common config tooling sourced in `chage.test`.
- **Integration role**: Supplies deterministic base state for account database files before interactive `chage` run.
- **Risks / fragility**:
  - Sparse fixture may rely heavily on defaults from shared framework; implicit assumptions are not visible in this file.
- **Study notes**:
  - Only group data is declared here; user/account entries likely come from broader test harness defaults.

### `sources/base-system/shadow/tests/chage/29_chage_interactive_date_pre-EPOCH/run.exp`
- **Purpose**: Drives an interactive `chage` session and asserts error behavior when entering `1900-01-01` as last password change date.
- **Important symbols / configuration**:
  - `set timeout 5`: short interaction timeout.
  - `spawn /usr/bin/chage myuser1`: target command/user.
  - Regex `expect -re` prompts for min/max age and last change date.
  - Sends: `"13"`, `"14"`, `"1900-01-01"`.
  - Expects exact error line: `chage: error changing fields\r\n`.
  - Final `expect { eof { } default { ...exit 1 } }`: ensures clean termination.
- **Dependencies**:
  - `expect` runtime and `/usr/bin/chage`.
  - Prompt text formatting from the installed `chage` binary/version.
- **Integration role**: Behavioral core of the test; `chage.test` wraps it with environment setup and filesystem assertions.
- **Risks / fragility**:
  - Prompt regexes are tightly coupled to exact wording/default values (`0`, `99999`, `2005-07-27`), making locale/version changes likely breakpoints.
  - Known regex escaping limitation is documented in comments (“opening bracket” handling), indicating maintenance pain.
- **Study notes**:
  - Test intent is negative-path validation: invalid pre-epoch date should trigger an error and terminate without unintended file mutations.

