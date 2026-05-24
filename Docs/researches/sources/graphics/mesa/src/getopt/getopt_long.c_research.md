# Research: sources/graphics/mesa/src/getopt/getopt_long.c

Source group: `group-021384-c9da82fe97b1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/getopt/.editorconfig`
- **Purpose**: Local formatting rule for C headers/sources in this directory.
- **Important configuration**: `indent_style = tab` for `*.c` and `*.h`.
- **Dependencies**: Editor/tooling support for EditorConfig.
- **Integration role**: Keeps vendored `getopt` code style consistent (likely matching upstream BSD style).
- **Risks**: Mixed global/project style settings may still produce whitespace churn if tools ignore EditorConfig.
- **Study notes**: Small but useful signal that this subtree is treated as a self-contained imported component.

### `sources/graphics/mesa/src/getopt/getopt.h`
- **Purpose**: Public interface for BSD/GNU-style option parsing (`getopt`, `getopt_long`, `getopt_long_only`, `getsubopt`).
- **Important symbols/configuration**:
  - `struct option` with fields `name`, `has_arg`, `flag`, `val`.
  - Long-option argument mode macros: `no_argument`, `required_argument`, `optional_argument`.
  - External parser state globals: `optarg`, `opterr`, `optind`, `optopt`, `optreset`, `suboptarg`.
  - `_GETOPT_DEFINED_` guard avoids duplicate base `getopt` declarations.
  - `extern "C"` block for C++ consumers.
- **Dependencies**: Consumer includes `<getopt.h>`; ABI depends on global variables and function signatures.
- **Integration role**: Defines the compatibility contract that other Mesa tools/components can link against when system `getopt_long` is unavailable or inconsistent.
- **Risks**:
  - Global mutable state makes parser non-reentrant and not thread-safe.
  - Potential symbol clashes with libc `getopt` implementations depending on include/link order.
- **Study notes**: Header advertises both GNU long-option behavior and BSD extensions (`optreset`, `getsubopt`), so callers may rely on non-POSIX semantics.

### `sources/graphics/mesa/src/getopt/getopt_long.c`
- **Purpose**: Implementation of BSD-derived `getopt` plus GNU-like long-option parsing.
- **Important symbols/configuration**:
  - Global state definitions: `opterr`, `optind`, `optopt`, `optreset`, `optarg`.
  - Internal flags: `FLAG_PERMUTE`, `FLAG_ALLARGS`, `FLAG_LONGONLY`.
  - Core helpers:
    - `getopt_internal(...)`: main state machine.
    - `parse_long_options(...)`: long-option matching, abbreviation, `--opt=arg` handling.
    - `permute_args(...)` + `gcd(...)`: argv block rotation for GNU-style permutation.
  - Error behavior controlled by `PRINT_ERROR` and leading `:` in `options`.
  - `POSIXLY_CORRECT` and leading `+`/`-` in `options` alter parsing mode.
- **Dependencies**: Standard C headers (`errno.h`, `stdio.h`, `stdlib.h`, `string.h`) and local/public `<getopt.h>`.
- **Integration role**:
  - Supplies portable parser behavior via static library for Mesa build targets.
  - Exposes `getopt`, `getopt_long`, `getopt_long_only` entry points with shared logic.
- **Risks**:
  - Non-thread-safe due to shared globals and static scan pointers (`place`, `nonopt_*`).
  - In-place `argv` permutation casts away const and mutates argument order, which may surprise callers.
  - Behavioral edge cases differ subtly from GNU libc (some differences noted in comments).
- **Study notes**:
  - Read `getopt_internal` first; wrappers are thin.
  - Pay attention to state reset rules (`optreset`, `optind == 0` workaround).
  - Error message strings are fixed and emitted to `stderr`; localization/customization is absent.

### `sources/graphics/mesa/src/getopt/meson.build`
- **Purpose**: Build wiring for this compatibility component.
- **Important symbols/configuration**:
  - `libgetopt = static_library('getopt', 'getopt_long.c')`
  - `idep_getopt = declare_dependency(link_with: libgetopt, include_directories: include_directories('.', is_system: true))`
- **Dependencies**: Meson build system; consumers link against `idep_getopt`.
- **Integration role**: Packages the implementation as an internal static lib and exposes include path/dependency handle for other Mesa subprojects.
- **Risks**:
  - `is_system: true` suppresses warnings from this include dir, which can hide issues in vendored code.
  - Static linking may duplicate symbols if another `getopt` object is also linked.
- **Study notes**: This is a classic vendored-compat pattern: isolated source + declared dependency for controlled reuse.

