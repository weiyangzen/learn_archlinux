# Research: sources/base-system/shadow/tests/newusers/59_no_gshadow_file/newusers.test

Source group: `group-006819-9099796ccda5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/newusers/59_no_gshadow_file/config.txt`

- **Purpose**: Test fixture description for scenario `59_no_gshadow_file`; states initial account condition and destructive setup expectation.
- **Important symbols/configuration**:
  - `User foo exists, with password fooPass`
  - `/etc/shadow will be destroyed`
- **Dependencies**: Consumed by the test harness/config loader in `tests/newusers` flow (exact parser behavior is outside this snippet).
- **Integration role**: Defines preconditions used before running `newusers.test`, aligning environment with expected input/output golden files.
- **Risks**:
  - Ambiguous wording (“will be destroyed”) could be misread without harness context.
  - If fixture parsing changes, free-form text may not validate strictly.
- **Study notes**:
  - Verify where `config.txt` is parsed (likely via `change_config`/shared test helpers).
  - Confirm whether “destroyed” means truncated, regenerated, or replaced from fixture data.

### `sources/base-system/shadow/tests/newusers/59_no_gshadow_file/newusers.test`

- **Purpose**: Regression test ensuring `newusers` can update an existing user password even when `/etc/gshadow` is absent.
- **Important symbols/configuration**:
  - `set -e`: fail-fast on command errors.
  - Shared helpers: `. ../../common/config.sh`, `. ../../common/log.sh`.
  - Lifecycle calls: `save_config`, `change_config`, `restore_config`.
  - Failure trap: `trap 'log_status "$0" "FAILURE"; restore_config' 0`.
  - Scenario trigger: `rm -f /etc/gshadow`; then `newusers data/newusers.list`.
  - Assertions:
    - `compare_file.pl data/passwd /etc/passwd`
    - `compare_file.pl data/group /etc/group`
    - `compare_file.pl data/shadow /etc/shadow`
    - `test ! -f /etc/gshadow`
- **Dependencies**:
  - External command: `newusers`.
  - Test assets: `data/newusers.list`, `data/passwd`, `data/group`, `data/shadow`.
  - Common tooling: `compare_file.pl`, logging/config shell libraries.
- **Integration role**: Part of shadow’s `newusers` test matrix; validates behavior for missing optional security DB file (`gshadow`) while core account DBs remain correct.
- **Risks**:
  - Operates directly on `/etc/*` paths; unsafe outside isolated test environment/chroot/container.
  - Exact-file comparisons are brittle to formatting/order differences.
  - If `newusers` behavior around absent `gshadow` changes intentionally, this test will fail as a strict guard.
- **Study notes**:
  - Inspect `data/*` fixtures to understand exact expected password hash/state transitions.
  - Review `common/config.sh` for how system files are sandboxed/backed up to avoid host corruption.
  - Confirm trap semantics: explicit `restore_config` + `trap '' 0` prevents double-restore on success.

