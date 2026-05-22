# Research: sources/base-system/bash/CWRU/misc/errlist.c

## Purpose
Diagnostic helper program to print error-number to message mappings using `strerror(3)`.

## Important symbols/config
- `main(c, v)`: K&R-style declaration.
- Iteration control:
- If no args: loops `1..sys_nerr-1` and prints all known messages.
- If args provided: parses each with `atoi` and prints selected messages.
- Output format: `"%d --> %s\n"`.
- Stub symbols: `programming_error` and `fatal_error` empty definitions, likely to satisfy external linkage when using shared support libs.

## Dependencies
- Standard headers: `<stdio.h>`, `<errno.h>`.
- Externals: `strerror()`, `sys_nerr` (non-portable/legacy libc symbol), `atoi`, `exit`.

## Integration role
Likely used during platform bring-up or libc validation to inspect available errno messages in environments targeted by bash portability work.

## Risks
- Relies on `sys_nerr`, which is obsolete/non-standard on modern systems.
- K&R function style may trigger warnings or fail under strict modern compilers.
- `atoi` lacks input validation; non-numeric args map to `0`.

## Study notes
- Primarily a historical troubleshooting tool, not production runtime code.
- Empty error-handler functions indicate coupling with GNU/bash support objects during ad hoc linking.
