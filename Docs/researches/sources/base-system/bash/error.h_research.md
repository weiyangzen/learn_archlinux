# Research: sources/base-system/bash/error.h

## Purpose
External interface for Bash error and diagnostic routines in `error.c`.

## Important Symbols / Config
- Include guard: `_ERROR_H_`.
- Declares high-level APIs for normal/fatal/parser/system/internal reporting and targeted helper errors.
- Uses `__attribute__((format(printf,...)))` on variadic functions for compile-time format checking.
- `INTERNAL_DEBUG(x)` macro compiles to `internal_debug x` only under `DEBUG`; otherwise no-op.

## Dependencies
- Includes `stdc.h`.
- Consumers rely on shared error code constants (e.g., `CMDERR_*`) and runtime globals from other headers.

## Integration Role
Defines the canonical reporting surface used by parser, executor, builtins, and low-level utilities.

## Risks
- Incorrect format strings still possible at runtime if casted/dynamically assembled despite attributes.
- Debug macro behavior can hide diagnostics in non-DEBUG builds, affecting observability.

## Study Notes
- Prefer these wrappers instead of raw `fprintf(stderr,...)` in shell code to preserve consistent prefixing and exit behavior.
- For new error categories, extend both declarations and corresponding implementation table/handlers in `error.c`.
