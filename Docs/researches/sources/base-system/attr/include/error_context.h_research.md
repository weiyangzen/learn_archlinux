# Research: sources/base-system/attr/include/error_context.h

## Purpose
Defines a callback-driven error reporting abstraction so libattr tools can inject custom formatting, quoting, and memory handling for diagnostic output.

## Important Symbols / Config
- `struct error_context` callbacks:
  - `error(ctx, fmt, ...)` message emitter.
  - `quote(ctx, name)` quoting hook.
  - `quote_free(ctx, name)` deallocator for quoted output.
- Optional helper macros (enabled by defining `ERROR_CONTEXT_MACROS`):
  - `error(ctx, args...)`
  - `quote(ctx, name)`
  - `quote_free(ctx, name)`
  - Each macro null-checks callback presence before invocation.

## Dependencies
- None beyond C/C++ linkage guard patterns.
- Uses variadic function pointer style for error callback.

## Integration Role
Shared interface between low-level attr operations and higher-level CLI/policy layers. It decouples core logic from output policy (i18n formatting, shell-safe quoting, resource cleanup strategy).

## Risks
- Macro names (`error`, `quote`) may collide with other translation unit symbols if `ERROR_CONTEXT_MACROS` is enabled globally.
- Variadic callback contract has no compile-time format checking unless downstream adds attributes/wrappers.
- Lifetime correctness depends on matching `quote` and `quote_free` implementations.

## Study Notes
- Useful seam for testing: callers can inject deterministic error collectors instead of printing directly.
- The design keeps context optional; operations can run with null context and suppress reporting side effects.
