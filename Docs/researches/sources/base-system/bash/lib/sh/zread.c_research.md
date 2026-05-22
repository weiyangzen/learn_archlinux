# File Research: sources/base-system/bash/lib/sh/zread.c

## Purpose
Robust read layer adding EINTR handling, shell signal/trap integration, pushback buffer, and buffered character reads.

## Important Symbols/Config
- Core APIs: `zread`, `zreadretry`, `zreadintr`, `zreadc`, `zreadcintr`, `zreadn`
- Pushback: `zungetc`, static `zpushbuf` (`ZPUSHSIZE=16`)
- Buffer maintenance: `zreset`, `zsyncfd`

## Dependencies
- System `read`/`lseek` and signal/errno handling
- Shell hooks: `check_signals`, `check_signals_and_traps`, `read_builtin_timeout`, builtin state globals

## Integration Role
Centralized fd read behavior for shell builtins/parsing paths that must cooperate with traps/signals.

## Risks
- Shared static buffers make these routines non-reentrant and stateful across calls.
- Mixing `zreadc` and `zreadcintr` in one flow is explicitly discouraged.

## Study Notes
If read-related behavior looks odd, inspect pushback state and `zsyncfd` interactions first.
