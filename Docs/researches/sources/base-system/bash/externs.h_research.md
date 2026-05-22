# Research: sources/base-system/bash/externs.h

## Purpose
`externs.h` is a broad declaration hub for Bash functions/macros that do not have dedicated per-module headers. It centralizes cross-module function prototypes and compatibility declarations.

## Important Symbols and Config
- Exposes `evalexp` and `EXP_EXPANDED` from arithmetic engine.
- Exposes command-print/xtrace interfaces (`print_*`, `xtrace_*`) used by execution and debugging paths.
- Declares shell lifecycle/parser/eval hooks (`exit_shell`, `reader_loop`, `parse_string_to_command`, etc.).
- Declares many lib/sh utility APIs and associated flag macros:
  - case-mod flags (`CASE_*`)
  - numeric formatting flags (`FL_*`)
  - path canon flags (`PATH_*`)
  - temp-file flags (`MT_*`)
  - regex flags (`SHMAT_*`)
- Defines generic utility containers/types used across modules:
  - `STRINGLIST` and mapping callback type.

## Dependencies
- Must be included after configuration (`config.h`) as documented.
- Relies on many compile-time probes (`HAVE_*`, `NEED_*`, feature toggles like `HANDLE_MULTIBYTE`, `SELECT_COMMAND`, `COND_COMMAND`).
- Depends on core types (`COMMAND`, `WORD_LIST`, `SHELL_VAR`, `GENERIC_LIST`, `WAIT`, etc.) being visible from other headers.

## Integration Role
- Acts as cross-cutting ABI glue for internal C units and Bash portability layer.
- Enables centralized conditional declarations for platforms lacking specific libc/syscall symbols.

## Risks and Sharp Edges
- Very wide surface area increases risk of stale prototypes or macro/prototype divergence across feature sets.
- Conditional declaration guards can silently change signature visibility by platform/config.
- Because this file is broadly included, declaration mistakes can have large compile-time blast radius.

## Study Notes
- For refactors, treat this file as compatibility-sensitive: adjust declarations alongside source and config checks.
- Prefer migrating clusters into focused headers when ownership becomes clear to reduce transitive coupling.
