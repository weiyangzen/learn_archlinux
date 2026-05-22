# Research: sources/base-system/bash/lib/intl/arg-nonnull.h
- Purpose: Portable macro for annotating non-null function arguments.
- Important symbols/config: `_GL_ARG_NONNULL(params)` expands to GCC/Clang `__attribute__((__nonnull__))` when supported.
- Dependencies: Compiler feature detection via `__GNUC__` / `__clang__`.
- Integration role: Shared annotation utility for diagnostics/static analysis in intl and related gnulib code.
- Risks: On non-supporting compilers it becomes a no-op, reducing diagnostic quality.
- Study notes: Purely declarative; behavior impact is compile-time warning quality, not runtime.
