# Research: sources/base-system/bash/include/ansi_stdlib.h

## Purpose
Provides a minimal fallback-style `stdlib` declaration surface for Bash, exposing only the C library functions Bash expects when modern headers/prototypes may be unavailable or inconsistent.

## Important Symbols / Config
- Include guard: `_STDLIB_H_`.
- Pointer alias fallback: `PTR_T` defaults to `void *`.
- Declared APIs: `atoi`, `atof`, `strtod`, `malloc`, `realloc`, `free`, `abort`, `exit`, `getenv`, `qsort`.

## Dependencies
- No includes; intentionally self-contained.
- Relies on old-style K&R-compatible declarations.

## Integration Role
Acts as a portability shim for compilation environments where system `stdlib.h` is missing/incomplete or where Bash wants explicit, limited declarations.

## Risks
- Old-style prototypes reduce type-check strictness.
- Potential conflict if mixed with modern strict prototypes in unusual build orders.

## Study Notes
- This header reflects Bash’s long portability history more than modern C best practices.
- `PTR_T` convention appears across other compatibility headers.
