# Research: sources/base-system/shadow/tests/chsh/13_chsh_warning_non_executable/config.txt

Source group: `group-004817-babc9143faf5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/chsh/13_chsh_warning_non_executable/chsh.test`

### Purpose
Regression-style shell test for `chsh` behavior when requested shell exists but is **not executable** (`/tmp/bash` with `a-x`). It verifies `chsh` emits the expected warning/error text and does not mutate account databases.

### Important symbols / configuration
- `set -e`: abort on first failing command.
- `cd $(dirname $0)`: run relative to test directory.
- Sourced helpers:
  - `../../common/config.sh`
  - `../../common/log.sh`
- Logging hooks:
  - `log_start`, `log_status`
- Environment lifecycle:
  - `save_config`, `change_config`, `restore_config`
  - `trap '...restore_config; rm -f /tmp/bash' 0` for cleanup/failure handling.
- Core action:
  - `chsh -s /tmp/bash bin 2>tmp/chsh.err`
- Assertions:
  - `diff -au data/chsh.err tmp/chsh.err` (stderr must match expected file)
  - `compare_file.pl` checks `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` remain unchanged.

### Dependencies
- Runtime tools: `sh`, `cp`, `chmod`, `chsh`, `diff`, `cat`, `rm`.
- Test harness scripts in `tests/common/`.
- Expected fixtures: `data/chsh.err`, `data/passwd`, `config/etc/{group,shadow,gshadow}`.
- Writable `/tmp`, and test environment where touching account DB files is controlled/sandboxed.

### Integration role
Scenario `13_chsh_warning_non_executable` in the `shadow` `chsh` test suite; validates non-executable-shell handling and “no side effects” on auth/account files.

### Risks / fragility
- Output compare is exact; locale/version text drift can break test.
- Assumes `/bin/bash` exists.
- Uses fixed path `/tmp/bash` (possible collision in parallel runs).
- Interacts with account files; unsafe outside isolated test setup.
- Trap reports `"FAILURE"` by default unless cleared at end (intentional pattern but easy to misread).

### Study notes
- Good example of negative-path test: assert error output + assert state immutability.
- The test title string says “usage message”; behavior appears to validate warning/error output for invalid shell executability.

---

## FILE: `sources/base-system/shadow/tests/chsh/13_chsh_warning_non_executable/config.txt`

### Purpose
No per-test config overrides provided.

### Important symbols / configuration
- File is empty.

### Dependencies
- None directly.

### Integration role
Acts as optional config hook placeholder for this test case; currently unused.

### Risks
- None functional; emptiness may hide missed intended overrides.

### Study notes
- In this suite layout, presence of empty `config.txt` suggests consistent directory template across test cases.

