# Research: sources/base-system/acl/test/run

## Purpose
Custom Perl test harness that parses `.test` scripts, executes command blocks, compares expected output lines (literal or regex), reports pass/fail, and isolates each test in a temporary directory.

## Important Symbols / Config
- CLI options: `-l` (run up to line), `-v` (verbose), `-t` (parsed but unused in shown logic).
- Environment setup:
  - `TESTDIR` for fixture lookup.
  - `PATH` prepended with test dir and parent build dir.
  - `TUSER`/`TGROUP` exported from runtime uid/gid lookups.
- Grammar markers in test files:
  - `$` command line.
  - `>` expected output.
  - `<` stdin feed.
  - `~ ` prefix enables regex match for expected line.
- Builtins handled without exec: `umask`, `cd`, `su`, `sg`, `require_root`, `export`, `unset`.
- Execution model: parent feeds stdin/collects stdout+stderr via pipes; child `exec`s command or `/bin/sh -c` if shell metacharacters detected.

## Dependencies
- Perl modules: `Cwd`, `FileHandle`, `File::Basename`, `File::Path`, `Getopt::Std`, `POSIX`.
- System account/group data (`/etc/group`) for `su` supplemental groups.

## Integration Role
Primary orchestrator of ACL test scripts, enabling deterministic and compact scenario notation used by all `.test` files.

## Risks
- Combines stdout/stderr streams, which can mask channel-specific behavior.
- Privilege/group switching can fail in restricted environments.
- Shell-detection heuristic for metacharacters may misclassify edge command strings.

## Study Notes
- Creates per-test temp directory named `<testfile>.dir`, then cleans it after execution.
