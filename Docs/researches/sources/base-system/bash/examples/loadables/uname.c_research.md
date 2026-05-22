# Research: sources/base-system/bash/examples/loadables/uname.c

## Purpose
Implements a loadable `uname` builtin that prints selected system identity fields.

## Important symbols/config
- `uname_builtin(WORD_LIST *list)`: parses `-a -m -n -p -r -s -v`.
- Bitmask flags: `FLAG_SYSNAME`, `FLAG_NODENAME`, `FLAG_RELEASE`, `FLAG_VERSION`, `FLAG_MACHINE`, `FLAG_ALL`.
- `uprint(flag, info)`: prints field and manages space/newline formatting.
- Defaults to `-s` behavior when no options are provided.

## Dependencies
- Bash internals: getopt + builtin helpers.
- POSIX/libc: `uname(2)` via `<sys/utsname.h>` when available.
- Fallback struct definition exists for ancient systems, but no syscall fallback path.

## Integration role
Supplies system metadata directly from shell process, useful for lightweight platform checks.

## Risks
- Hard-fails on platforms lacking `uname(2)` implementation.
- Output field semantics vary across operating systems.

## Study notes
- Treats `-p` as alias of machine field (`-m`) in this implementation.
