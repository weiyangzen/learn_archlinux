# Research: sources/base-system/shadow/tests/chsh/05_chsh_myuser_restricted_shell/config.txt

Source group: `group-004793-73e08ecda9ef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/chsh/05_chsh_myuser_restricted_shell/chsh.test`

**Purpose**
- End-to-end test wrapper for `chsh` behavior when `myuser` is restricted from changing shell.
- Verifies both command behavior and system account database integrity post-run.

**Important symbols/configuration**
- `set -e`: aborts on first failing command.
- Sources shared test utilities:
  - `../../common/config.sh` (environment/config save/restore helpers).
  - `../../common/log.sh` (logging helpers).
- Lifecycle controls:
  - `save_config`, `change_config`, `restore_config`.
  - `trap 'log_status ... "FAILURE"; restore_config' 0` ensures cleanup on any exit before success path resets trap.
- Executes as restricted user:
  - `su myuser -c "./run.exp /bin/sh"`.

**Dependencies**
- POSIX shell, `su`, and expect runner `run.exp`.
- Shared test infra scripts in `tests/common/`.
- `compare_file.pl` for exact file comparisons.
- Test fixture files under `config/etc/{passwd,group,shadow,gshadow}`.

**Integration role**
- Acts as the orchestrator in this case: prepares test config, triggers interactive `chsh` flow via Expect, then asserts no unintended edits to account files.

**Risks / fragility**
- Depends on exact behavior/message flow from `run.exp`; any output or localization change can fail test.
- `chmod a+w tmp` broad permission change may hide permission-related regressions.
- Uses `trap ... 0` semantics that can be shell-implementation-sensitive outside expected environment.

**Study notes**
- The key assertion is negative: user action should be denied and *all* auth DB files remain byte-identical to fixtures.
- Success path explicitly clears trap after logging success to avoid false failure logging.

---

## FILE: `sources/base-system/shadow/tests/chsh/05_chsh_myuser_restricted_shell/config.txt`

**Purpose**
- Placeholder config file for this test directory.

**Important symbols/configuration**
- File is empty (no explicit per-test override data in this artifact).

**Dependencies**
- None visible from content alone.

**Integration role**
- Likely part of test harness conventions where each case may provide config metadata; here, no additional settings are defined.

**Risks / fragility**
- Empty file can be ambiguous to readers (intentional no-op vs. missing setup), but no direct runtime logic here.

**Study notes**
- Treat as structural/organizational artifact unless referenced elsewhere by harness code.

---

## FILE: `sources/base-system/shadow/tests/chsh/05_chsh_myuser_restricted_shell/run.exp`

**Purpose**
- Automates interactive `chsh` invocation and asserts denial message for `myuser`.

**Important symbols/configuration**
- `#!/usr/bin/expect`, `set timeout 5`.
- Argument handling:
  - Requires at least one arg (`shell`) but does not use `shell` afterward except assignment.
  - Optional second arg passed as target user to `chsh`.
- Spawn logic:
  - `spawn /usr/bin/chsh [user?]`.
- Hard assertion:
  - Expects exact line: `"You may not change the shell for 'myuser'.\r\n"`.
- EOF block:
  - If unexpected buffered output remains, writes it to `tmp/out` and fails.
  - Otherwise prints `PASS`.

**Dependencies**
- Expect/Tcl runtime.
- `/usr/bin/chsh`.
- Writable `tmp/` directory for diagnostics (`tmp/out`).

**Integration role**
- Provides deterministic interactive validation used by `chsh.test` under `su myuser`.

**Risks / fragility**
- String match is exact and locale-sensitive; minor wording/newline changes break test.
- `timeout 5` can cause flaky failures on slow systems.
- Declared `shell` arg appears unused, which may confuse maintainers or indicate leftover interface coupling.

**Study notes**
- This script verifies denial message and clean termination, not filesystem state; file-state guarantees come from `chsh.test` comparisons.

