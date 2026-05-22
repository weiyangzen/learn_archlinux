# Research: sources/base-system/bash/lib/readline/ansi_stdlib.h

## Purpose
Fallback minimal `stdlib.h` declaration header for environments lacking standard headers or needing compatibility declarations.

## Important Symbols / Config
- Header guard: `_STDLIB_H_`.
- Defines generic pointer macro `PTR_T` if missing.
- Declares classic libc functions without prototypes details modern systems would provide:
  - conversion: `atoi`, `atof`, `strtod`
  - allocation: `malloc`, `realloc`, `free`
  - misc: `abort`, `exit`, `getenv`, `qsort`

## Dependencies
- Used conditionally by sources when `HAVE_STDLIB_H` is false.
- Interacts with old/embedded toolchains and legacy C compilation modes.

## Integration Role
Keeps Readline/Bash sources portable to very old systems by supplying minimum external declarations.

## Risks
- Old-style declarations may mismatch modern prototypes on exotic ABIs if used incorrectly.
- Should not shadow real system headers on modern builds.

## Study Notes
- Copyright header identifies Bash ownership context.
- Typical portability shim; modern platforms should route through native `<stdlib.h>` path instead.
