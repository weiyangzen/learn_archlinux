# Folder Research: sources/base-system/attr/test

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 6
- Recursive files: 7
- Direct child folders: 1

## Direct Child Folders

- `sources/base-system/attr/test/root`

## Direct File Signals

### `sources/base-system/attr/test/.gitignore`

- Status: `OK`
- Keeps generated test workspace directories out of version control for the `attr` test suite.
- - Ignore rule: `*.dir/`

### `sources/base-system/attr/test/Makemodule.am`

- Status: `OK`
- Defines Automake test wiring for the `attr` project’s filesystem-independent test suite in `test/`.
- - `TESTS` includes:

### `sources/base-system/attr/test/README`

- Status: `OK`
- Human-oriented guidance for running the `attr` test suites and historical context for ext2/xfs-related xattr tests.
- - Recommended commands:

### `sources/base-system/attr/test/attr.test`

- Status: `OK`
- Defines a large scripted functional test matrix for `setfattr`/`getfattr` behavior, including normal flows, errors, recursion semantics, encoding formats, and edge cases.
- - Custom test-script grammar consumed by `test/run`:

### `sources/base-system/attr/test/run`

- Status: `OK`
- Implements a custom Perl test harness that parses `.test` scripts, executes commands, compares output, and reports pass/fail summaries.
- - Shebang/options: `#!/usr/bin/perl -w -U` and CLI options `-l` (run through line limit) and `-v` (verbose diff output).

### `sources/base-system/attr/test/sort-getfattr-output`

- Status: `OK`
- Normalizes `getfattr` multi-block output ordering so tests are stable when filesystem traversal or command output order differs.
- - Perl script logic:


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
