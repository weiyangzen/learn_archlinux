# Research: sources/base-system/coreutils/tests/paste/multi-byte.sh

Source group: `group-001209-33a03edae9b4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/coreutils/tests/paste/multi-byte.sh`

- **Purpose**
  - Validates `paste -d` behavior with multi-byte delimiters across UTF-8 and (optionally) GB18030.
  - Covers both parallel mode (default) and serial mode (`-s`), delimiter cycling, empty delimiter via `\0`, invalid byte sequences, and escaped delimiter parsing.

- **Important symbols / configuration**
  - Sources harness: `. "${srcdir=.}/tests/init.sh"` and prepends `./src` to `PATH`.
  - Locale gates:
    - Requires `LOCALE_FR_UTF8`; otherwise `skip_`.
    - Later switches to `LC_ALL=zh_CN.gb18030` and runtime-checks `locale charmap`.
  - Delimiter fixtures:
    - UTF-8: `delim_cent`, `delim_euro`, `delim_emoji`.
    - GB18030 candidate: `delim_gb18030`.
    - Invalid-path test uses `bad_unicode` and first byte extraction via `cut -b1`.
  - Test helpers/macros: `print_ver_`, `compare`, `framework_failure_`, `skip_`, `Exit`.

- **Dependencies**
  - Coreutils test harness functions from `tests/init.sh`.
  - Tools: `paste`, `printf`, `env`, `locale`, `sed`, `cut`.
  - Host locale data for UTF-8 and optional GB18030 coverage.

- **Integration role**
  - Extends `paste` regression coverage specifically for encoding-sensitive delimiter parsing/iteration, including legacy escape semantics (`\\<char>` behavior) and non-UTF byte pass-through.

- **Risks / edge cases**
  - Locale-dependent behavior can reduce coverage on systems missing required locales.
  - Invalid-sequence assertion checks first byte behavior; subtle multibyte parser changes could alter this expectation.
  - GB18030 block is conditional, so regressions there may slip through on CI without that locale.
  - Assumes harness-provided `bad_unicode` semantics remain stable.

- **Study notes**
  - This file is a strong map of delimiter semantics:
    - `-d` list cycles by delimiter element.
    - `\0` means empty delimiter entry, not “no delimiters at all.”
    - Invalid bytes are expected to pass through as delimiters, not be rejected.


## `sources/base-system/coreutils/tests/paste/paste.pl`

- **Purpose**
  - Table-driven regression tests for `paste`, focused on newline/NUL termination, delimiter escaping, and historical memory/corruption bugs around trailing backslash in `-d`.

- **Important symbols / configuration**
  - Forces deterministic diagnostics: `LANGUAGE=LANG=LC_ALL='C'`.
  - Key constants:
    - `$prog = 'paste'`
    - `$msg` expected prefix for trailing-backslash delimiter error.
  - `@Tests` cases include:
    - Missing final newline (`no-nl-*`) and NUL mode equivalents (`zno-nl-*`, `-z`).
    - Delimiter with space (`-d" "`) in line and NUL modes.
    - Backslash-termination error cases (`delim-bs1`, `delim-bs2`) with expected `EXIT => 1` and `ERR`.
    - Escape semantics (`\0 \n \t \\ \b \f \r \v` and unknown `\q` -> `q`).
  - Executes via `run_tests(...)`, with `DEBUG`/`VERBOSE` controlling temp retention and logging.

- **Dependencies**
  - Perl runtime (`use strict`).
  - External `paste` binary under test.
  - Test harness providing `run_tests` and fixture plumbing (not defined in this file).

- **Integration role**
  - Acts as a compact compatibility/regression suite guarding parsing and output-contract behavior, including historically vulnerable input patterns.

- **Risks / edge cases**
  - Heavily coupled to exact error text (`$msg`), so wording changes can fail tests without functional regression.
  - Harness coupling is implicit; missing/changed harness API (`run_tests`) breaks execution.
  - Escape behavior expectations (especially unknown escapes) codify GNU behavior that may diverge from other implementations.

- **Study notes**
  - This file captures high-value historical bug knowledge (buffer overrun / argv scribble scenarios) in executable form.
  - Useful reference for intended `-d` escape contract in both normal and `-z` modes.

