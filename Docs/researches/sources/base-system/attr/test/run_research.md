# Research: sources/base-system/attr/test/run

## Purpose
Implements a custom Perl test harness that parses `.test` scripts, executes commands, compares output, and reports pass/fail summaries.

## Important Symbols / Config
- Shebang/options: `#!/usr/bin/perl -w -U` and CLI options `-l` (run through line limit) and `-v` (verbose diff output).
- Environment setup:
  - `TESTDIR` from script directory.
  - `PATH` prepended with test dir and parent build dir.
  - `TUSER`/`TGROUP` exported from current effective IDs.
- Temp workspace lifecycle:
  - Creates `<testfile>.dir`, `chdir`s into it, removes it at end.
- Core functions:
  - `process_test`: compares expected vs actual output (`==`, `!=`, `=~`, `!~` markers).
  - `exec_test`: executes builtins or external commands; merges stdout/stderr.
  - `su` and `sg`: user/group switching for privilege-sensitive tests.
- Builtin pseudo-commands handled without `exec`: `umask`, `cd`, `su`, `sg`, `require_root`, `export`, `unset`.
- Parsing features:
  - `%VAR` and `%{VAR}` environment substitution.
  - `~ ` prefix in expected lines to enable regex matching.
  - Command token splitting on unescaped whitespace; shell fallback if metacharacters detected.

## Dependencies
- Perl modules: `Cwd`, `FileHandle`, `File::Basename`, `File::Path`, `Getopt::Std`, `POSIX`.
- System files/APIs for identity/group switching (`/etc/group`, passwd/group DB).
- External tools referenced by `.test` scripts and compiled binaries in parent dir.

## Integration Role
This is the execution engine behind Automake’s `TEST_LOG_COMPILER`, turning declarative `.test` files into deterministic, comparable test runs.

## Risks
- Privilege switching and direct manipulation of effective IDs/groups can behave differently across systems.
- Stdout/stderr are merged; tests cannot distinguish stream origin.
- Shell fallback for metacharacters introduces quoting/escaping sensitivity and potential behavior variance.
- `no warnings qw(taint)` plus `-U` (unsafe operations) reduces hardening in favor of flexibility.

## Study Notes
The harness is intentionally lightweight but featureful; understanding its custom grammar is essential before editing `.test` files or interpreting failures.
