# Research: sources/base-system/sudo/plugins/sudoers/regress/editor/check_editor.c

Source group: `group-008369-79c2a963e7b1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/sudo/plugins/sudoers/regress/editor/check_editor.c`

**Purpose**
- Regression test driver for `sudoers` editor resolution/parsing logic (`find_editor`), focused on shell-quoted env editor definitions and historical bug cases.
- Validates that env input (`VISUAL`/`EDITOR`/`SUDO_EDITOR`) yields expected:
  - resolved executable path,
  - captured raw env editor string,
  - constructed argv shape/content.

**Important symbols and configuration**
- `struct test_data` + `test_data[]`: table-driven test cases (hard-coded capacities: `files[4]`, `edit_argv[10]`).
- Cases explicitly reference regressions/issues:
  - Bug `#942` (escaped `$1` handling),
  - GitHub `#99` (trailing backslash in `EDITOR`),
  - GitHub `#179` (sed expression escaping).
- `find_path(...)` is a **local stub**:
  - absolute input -> duplicate as-is,
  - otherwise prefixes `/usr/bin/`.
  - returns `FOUND`/`NOT_FOUND_ERROR`.
- `main()`:
  - clears editor env vars,
  - sets per-test var,
  - calls `find_editor(...)`,
  - compares `editor_path`, `env_editor`, `edit_argc`, `edit_argv`,
  - prints aggregate pass rate, exits with error count.
- `#define SUDO_ERROR_WRAP 0`: disables sudo error-wrapping behavior for this test build context.

**Dependencies**
- Internal sudo headers/code:
  - `<sudoers.h>` (declares `find_editor`, constants, warning helpers),
  - `<def_data.c>` (compiled-in defaults/config data used by sudoers internals).
- libc/runtime:
  - `putenv`, `strdup`, `asprintf`, `strcmp`, `strchr`, `free`, `getopt`.
- Test depends on deterministic path behavior via the stubbed `find_path`.

**Integration role**
- Part of sudoers regression suite under `regress/editor`.
- Isolates editor parsing/argv construction from host PATH and filesystem lookup by replacing path search with a controlled stub.
- Acts as a guard against command parsing regressions in visudo/sudoedit editor invocation flow.

**Risks / edge observations**
- Hard-coded array limits in `test_data` can silently constrain future cases.
- `putenv("NAME=")` mutates process environment globally; acceptable in single-process test but fragile for parallel/shared execution.
- `strcmp(editor_path, ...)` assumes non-NULL `editor_path` (would crash on unexpected `NULL` from `find_editor`).
- Argv validation stops at first mismatch per case (`break`), reducing diagnostic depth.
- Memory cleanup logic assumes `find_editor` alloc/free contract: frees only generated command args, not file args.

**Study notes**
- Good reference for expected tokenization semantics when env editor contains shell quoting and escaped characters.
- Demonstrates intended argv form includes `"--"` separator before file list.
- Useful starting point when auditing editor command injection/escaping behavior in sudoers.

